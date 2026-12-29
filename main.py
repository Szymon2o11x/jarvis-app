
import logging
import os
import sys

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

import config
import database

OWNER_ID = 964552443910303815

# ==========================================
# LOGOWANIE
# ==========================================

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stdout,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

discord.utils.setup_logging(level=logging.INFO)

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

print("[JARVIS] Uruchamianie...", flush=True)

# ==========================================
# INTENCJE
# ==========================================

intents = discord.Intents.none()
intents.guilds = True
intents.members = True
intents.message_content = True

# ==========================================
# USTAWIENIA APLIKACJI
# ==========================================

DEFAULT_INSTALLS = app_commands.AppInstallationType(
    guild=True,
    user=True
)

DEFAULT_CONTEXTS = app_commands.AppCommandContext(
    guild=True,
    dm_channel=True,
    private_channel=True
)

# ==========================================
# GŁÓWNA KLASA BOTA
# ==========================================

class JarvisBot(commands.Bot):

    def __init__(self):
        super().__init__(
            command_prefix=config.PREFIX,
            intents=intents,
            allowed_installs=DEFAULT_INSTALLS,
            allowed_contexts=DEFAULT_CONTEXTS,
            help_command=None
        )

    # ======================================
    # ŁADOWANIE MODUŁÓW
    # ======================================

    async def setup_hook(self):

        database.create_tables()

        print("=" * 45)
        print("ŁADOWANIE J.A.R.V.I.S.")
        print("=" * 45)

        extensions = [
            "cogs.core",
            "cogs.economy",
            "cogs.moderation",
            "cogs.fun",
            "cogs.utility",
            "cogs.ai",
            "cogs.actions"
        ]

        failed_extensions = []

        for extension in extensions:
            try:
                await self.load_extension(extension)
                print(
                    f"[OK] Załadowano: {extension}",
                    flush=True
                )

            except Exception:
                failed_extensions.append(extension)
                logging.exception(
                    "Nie udało się załadować %s",
                    extension
                )

        # ======================================
        # DIAGNOSTYKA KOMEND
        # ======================================

        print("\n[JARVIS] ZAREJESTROWANE KOMENDY:")

        for command in self.tree.get_commands():
            print(f"\n/{command.name}")

            if isinstance(command, app_commands.Command):
                print(
                    f"  Konteksty: {command.allowed_contexts}"
                )
                print(
                    f"  Instalacje: {command.allowed_installs}"
                )

                for parameter in command.parameters:
                    print(
                        f"  Argument: {parameter.name} | "
                        f"Wymagany: {parameter.required}"
                    )

        # ======================================
        # SYNCHRONIZACJA KOMEND
        # ======================================

        print("\n[JARVIS] Synchronizowanie komend...")

        try:
            synced = await self.tree.sync()

            print(
                f"[OK] Zsynchronizowano {len(synced)} komend.",
                flush=True
            )

            for command in synced:
                print(f"[SYNC] /{command.name}")

        except discord.HTTPException:
            logging.exception(
                "Discord odrzucił synchronizację komend."
            )

        except Exception:
            logging.exception(
                "Nieoczekiwany błąd synchronizacji."
            )

        if failed_extensions:
            print(
                "[UWAGA] Nie załadowano: "
                + ", ".join(failed_extensions),
                flush=True
            )

        print("\n[JARVIS] Konfiguracja zakończona.")

    # ======================================
    # GOTOWOŚĆ
    # ======================================

    async def on_ready(self):

        print("=" * 45)
        print(f"[JARVIS] Zalogowano jako: {self.user}")
        print(f"[JARVIS] ID: {self.user.id}")
        print(f"[JARVIS] Właściciel ID: {OWNER_ID}")
        print("[JARVIS] Bot jest gotowy.")
        print("=" * 45, flush=True)


# ==========================================
# SPRAWDZENIE TOKENU
# ==========================================

if not TOKEN:
    raise RuntimeError(
        "Nie znaleziono DISCORD_TOKEN!"
    )


# ==========================================
# START
# ==========================================

bot = JarvisBot()
bot.run(TOKEN)
