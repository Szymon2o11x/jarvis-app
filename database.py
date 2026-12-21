
import sqlite3
import os
from contextlib import contextmanager

import config


# ==========================================
# POŁĄCZENIE Z BAZĄ DANYCH
# ==========================================

@contextmanager
def connect():

    folder = os.path.dirname(config.DB_NAME)

    if folder:
        os.makedirs(folder, exist_ok=True)

    db = sqlite3.connect(config.DB_NAME)
    db.row_factory = sqlite3.Row

    try:
        yield db
        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# ==========================================
# TWORZENIE TABEL
# ==========================================

def create_tables():

    with connect() as db:

        # UŻYTKOWNICY
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                guild_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                wallet INTEGER NOT NULL DEFAULT 500,
                bank INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (guild_id, user_id)
            )
        """)

        # EKWIPUNEK
        db.execute("""
            CREATE TABLE IF NOT EXISTS inventory (
                guild_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                item TEXT NOT NULL,
                amount INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (guild_id, user_id, item)
            )
        """)

        # SKLEP
        db.execute("""
            CREATE TABLE IF NOT EXISTS shop (
                guild_id INTEGER NOT NULL,
                item TEXT NOT NULL,
                price INTEGER NOT NULL,
                description TEXT,
                PRIMARY KEY (guild_id, item)
            )
        """)

        # OSTRZEŻENIA
        db.execute("""
            CREATE TABLE IF NOT EXISTS warnings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                guild_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                moderator_id INTEGER NOT NULL,
                reason TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # COOLDOWNY
        db.execute("""
            CREATE TABLE IF NOT EXISTS cooldowns (
                guild_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                command TEXT NOT NULL,
                expires_at INTEGER NOT NULL,
                PRIMARY KEY (guild_id, user_id, command)
            )
        """)

        # USTAWIENIA SERWERÓW
        db.execute("""
            CREATE TABLE IF NOT EXISTS guild_settings (
                guild_id INTEGER PRIMARY KEY,
                log_channel_id INTEGER
            )
        """)


# ==========================================
# UŻYTKOWNICY
# ==========================================

def register_user(guild_id, user_id):

    with connect() as db:
        db.execute("""
            INSERT OR IGNORE INTO users
            (guild_id, user_id, wallet, bank)
            VALUES (?, ?, ?, 0)
        """, (
            guild_id,
            user_id,
            config.STARTING_CASH
        ))


def get_user(guild_id, user_id):

    register_user(guild_id, user_id)

    with connect() as db:
        return db.execute("""
            SELECT wallet, bank
            FROM users
            WHERE guild_id = ? AND user_id = ?
        """, (
            guild_id,
            user_id
        )).fetchone()


# ==========================================
# PORTFEL
# ==========================================

def update_wallet(guild_id, user_id, amount):

    register_user(guild_id, user_id)

    with connect() as db:
        db.execute("""
            UPDATE users
            SET wallet = wallet + ?
            WHERE guild_id = ? AND user_id = ?
        """, (
            amount,
            guild_id,
            user_id
        ))


# ==========================================
# BANK
# ==========================================

def update_bank(guild_id, user_id, amount):

    register_user(guild_id, user_id)

    with connect() as db:
        db.execute("""
            UPDATE users
            SET bank = bank + ?
            WHERE guild_id = ? AND user_id = ?
        """, (
            amount,
            guild_id,
            user_id
        ))


def deposit_money(guild_id, user_id, amount):

    register_user(guild_id, user_id)

    with connect() as db:
        cursor = db.execute("""
            UPDATE users
            SET wallet = wallet - ?,
                bank = bank + ?
            WHERE guild_id = ?
              AND user_id = ?
              AND wallet >= ?
        """, (
            amount,
            amount,
            guild_id,
            user_id,
            amount
        ))

        return cursor.rowcount > 0


def withdraw_money(guild_id, user_id, amount):

    register_user(guild_id, user_id)

    with connect() as db:
        cursor = db.execute("""
            UPDATE users
            SET bank = bank - ?,
                wallet = wallet + ?
            WHERE guild_id = ?
              AND user_id = ?
              AND bank >= ?
        """, (
            amount,
            amount,
            guild_id,
            user_id,
            amount
        ))

        return cursor.rowcount > 0


# ==========================================
# RANKING
# ==========================================

def get_leaderboard(guild_id, limit=10):

    with connect() as db:
        return db.execute("""
            SELECT user_id, wallet, bank
            FROM users
            WHERE guild_id = ?
            ORDER BY (wallet + bank) DESC
            LIMIT ?
        """, (
            guild_id,
            limit
        )).fetchall()


# ==========================================
# EKWIPUNEK
# ==========================================

def add_item(guild_id, user_id, item, amount=1):

    register_user(guild_id, user_id)

    with connect() as db:
        db.execute("""
            INSERT INTO inventory
            (guild_id, user_id, item, amount)
            VALUES (?, ?, ?, ?)

            ON CONFLICT(guild_id, user_id, item)
            DO UPDATE SET amount = amount + excluded.amount
        """, (
            guild_id,
            user_id,
            item,
            amount
        ))


def remove_item(guild_id, user_id, item, amount=1):

    with connect() as db:
        cursor = db.execute("""
            UPDATE inventory
            SET amount = amount - ?
            WHERE guild_id = ?
              AND user_id = ?
              AND item = ?
              AND amount >= ?
        """, (
            amount,
            guild_id,
            user_id,
            item,
            amount
        ))

        return cursor.rowcount > 0


def get_inventory(guild_id, user_id):

    register_user(guild_id, user_id)

    with connect() as db:
        return db.execute("""
            SELECT item, amount
            FROM inventory
            WHERE guild_id = ?
              AND user_id = ?
              AND amount > 0
            ORDER BY item ASC
        """, (
            guild_id,
            user_id
        )).fetchall()


# ==========================================
# SKLEP
# ==========================================

def add_shop_item(guild_id, item, price, description):

    with connect() as db:
        db.execute("""
            INSERT OR IGNORE INTO shop
            (guild_id, item, price, description)
            VALUES (?, ?, ?, ?)
        """, (
            guild_id,
            item,
            price,
            description
        ))


def get_shop(guild_id):

    with connect() as db:
        return db.execute("""
            SELECT item, price, description
            FROM shop
            WHERE guild_id = ?
            ORDER BY price ASC
        """, (guild_id,)).fetchall()


def buy_shop_item(guild_id, user_id, item):

    register_user(guild_id, user_id)

    with connect() as db:

        db.execute("BEGIN IMMEDIATE")

        product = db.execute("""
            SELECT item, price
            FROM shop
            WHERE guild_id = ?
              AND LOWER(item) = LOWER(?)
        """, (
            guild_id,
            item
        )).fetchone()

        if product is None:
            return "not_found"

        price = product["price"]
        item_name = product["item"]

        cursor = db.execute("""
            UPDATE users
            SET wallet = wallet - ?
            WHERE guild_id = ?
              AND user_id = ?
              AND wallet >= ?
        """, (
            price,
            guild_id,
            user_id,
            price
        ))

        if cursor.rowcount == 0:
            return "no_money"

        db.execute("""
            INSERT INTO inventory
            (guild_id, user_id, item, amount)
            VALUES (?, ?, ?, 1)

            ON CONFLICT(guild_id, user_id, item)
            DO UPDATE SET amount = amount + 1
        """, (
            guild_id,
            user_id,
            item_name
        ))

        return "success"


def sell_shop_item(guild_id, user_id, item):

    with connect() as db:

        db.execute("BEGIN IMMEDIATE")

        product = db.execute("""
            SELECT item, price
            FROM shop
            WHERE guild_id = ?
              AND LOWER(item) = LOWER(?)
        """, (
            guild_id,
            item
        )).fetchone()

        if product is None:
            return "not_found"

        item_name = product["item"]
        sell_price = product["price"] // 2

        cursor = db.execute("""
            UPDATE inventory
            SET amount = amount - 1
            WHERE guild_id = ?
              AND user_id = ?
              AND item = ?
              AND amount > 0
        """, (
            guild_id,
            user_id,
            item_name
        ))

        if cursor.rowcount == 0:
            return "no_item"

        db.execute("""
            UPDATE users
            SET wallet = wallet + ?
            WHERE guild_id = ? AND user_id = ?
        """, (
            sell_price,
            guild_id,
            user_id
        ))

        return sell_price


# ==========================================
# COOLDOWNY
# ==========================================

def set_cooldown(guild_id, user_id, command, expires_at):

    with connect() as db:
        db.execute("""
            INSERT INTO cooldowns
            (guild_id, user_id, command, expires_at)
            VALUES (?, ?, ?, ?)

            ON CONFLICT(guild_id, user_id, command)
            DO UPDATE SET expires_at = excluded.expires_at
        """, (
            guild_id,
            user_id,
            command,
            expires_at
        ))


def get_cooldown(guild_id, user_id, command):

    with connect() as db:
        result = db.execute("""
            SELECT expires_at
            FROM cooldowns
            WHERE guild_id = ?
              AND user_id = ?
              AND command = ?
        """, (
            guild_id,
            user_id,
            command
        )).fetchone()

        return result["expires_at"] if result else 0


# ==========================================
# USTAWIENIA LOGÓW
# ==========================================

def set_log_channel(guild_id, channel_id):

    with connect() as db:
        db.execute("""
            INSERT INTO guild_settings
            (guild_id, log_channel_id)
            VALUES (?, ?)

            ON CONFLICT(guild_id)
            DO UPDATE SET log_channel_id = excluded.log_channel_id
        """, (
            guild_id,
            channel_id
        ))


def get_log_channel(guild_id):

    with connect() as db:
        result = db.execute("""
            SELECT log_channel_id
            FROM guild_settings
            WHERE guild_id = ?
        """, (guild_id,)).fetchone()

        return result["log_channel_id"] if result else None


# ==========================================
# OSTRZEŻENIA
# ==========================================

def add_warning(guild_id, user_id, moderator_id, reason):

    with connect() as db:
        cursor = db.execute("""
            INSERT INTO warnings
            (guild_id, user_id, moderator_id, reason)
            VALUES (?, ?, ?, ?)
        """, (
            guild_id,
            user_id,
            moderator_id,
            reason
        ))

        return cursor.lastrowid


def get_warnings(guild_id, user_id):

    with connect() as db:
        return db.execute("""
            SELECT id, moderator_id, reason, created_at
            FROM warnings
            WHERE guild_id = ? AND user_id = ?
            ORDER BY id DESC
        """, (
            guild_id,
            user_id
        )).fetchall()


def delete_warning(guild_id, warning_id):

    with connect() as db:
        cursor = db.execute("""
            DELETE FROM warnings
            WHERE guild_id = ? AND id = ?
        """, (
            guild_id,
            warning_id
        ))

        return cursor.rowcount > 0
