
import logging
import os
import sys
import traceback
from datetime import datetime

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

import config
import database


# ==========================================
# KONFIGURACJA
# ==========================================

OWNER_ID = 964552443910303815
DEBUG_FILE = "jarvis_debug.log"


# ==========================================
# LOGOWANIE DO PLIKU
# ==========================================

def debug_log(message):
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(DEBUG_FILE, "a", encoding="utf-8") as file:
            file.write(f"[{timestamp}] {message}\n")
            file.flush()

    except Exception:
        pass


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


# ==========================================
# INTENTS
# ==========================================

intents = discord.Intents.none()
intents.guilds = True
intents.members = True
intents.message_content = True


# ==========================================
# J.A.R.V.I.S. BOT
# ==========================================

class JarvisBot(commands.Bot):

    def __init__(self):
        super().__init__(
            command_prefix=config.PREFIX,
            intents=intents,

            allowed_installs=app_commands.AppInstallationType(
                guild=True,
                user=True
            ),

            allowed_contexts=app_commands.AppCommandContext(
                guild=True,
                dm_channel=True,
                private_channel=True
            ),

            help_command=None
        )

    # ==========================================
    # ŁADOWANIE ROZSZERZEŃ
    # ==========================================

    async def setup_hook(self):

        debug_log("=" * 50)
        debug_log("URUCHAMIANIE J.A.R.V.I.S.")
        debug_log("=" * 50)

        # BAZA DANYCH

        try:
            database.create_tables()
            debug_log("[OK] Baza danych została przygotowana.")

        except Exception:
            debug_log("[ERROR] Błąd bazy danych:")
            debug_log(traceback.format_exc())

        # LISTA COGÓW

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

        # ŁADOWANIE

        debug_log("===== ŁADOWANIE COGÓW =====")

        for extension in extensions:

            try:
                debug_log(f"[START] Ładowanie: {extension}")

                await self.load_extension(extension)

                cog_name = extension.split(".")[-1].capitalize()
                cog = self.get_cog(cog_name)

                if cog:
                    commands_list = cog.get_app_commands()

                    debug_log(
                        f"[OK] {extension} | "
                        f"Cog: {cog_name} | "
                        f"Komendy: {len(commands_list)}"
                    )

                    for command in commands_list:
                        debug_log(f"    /{command.name}")

                else:
                    debug_log(
                        f"[UWAGA] {extension} załadowany, "
                        f"ale Cog {cog_name} nie został znaleziony."
                    )

            except Exception:
                failed_extensions.append(extension)

                debug_log(f"[ERROR] Nie udało się załadować: {extension}")
                debug_log(traceback.format_exc())

        # ==========================================
        # DIAGNOSTYKA COGÓW
        # ==========================================

        debug_log("===== ZAŁADOWANE COGI =====")

        for cog_name, cog in self.cogs.items():

            commands_list = cog.get_app_commands()

            debug_log(
                f"COG: {cog_name} | "
                f"Komendy: {len(commands_list)}"
            )

            for command in commands_list:
                debug_log(f"    /{command.name}")

        # ==========================================
        # DIAGNOSTYKA DRZEWA KOMEND
        # ==========================================

        debug_log("===== DRZEWO KOMEND =====")

        tree_commands = self.tree.get_commands()

        debug_log(f"Liczba komend: {len(tree_commands)}")

        for command in tree_commands:

            debug_log(f"/{command.name}")

            if isinstance(command, app_commands.Group):

                for subcommand in command.commands:
                    debug_log(
                        f"    /{command.name} {subcommand.name}"
                    )

        # ==========================================
        # SYNCHRONIZACJA
        # ==========================================

        debug_log("===== SYNCHRONIZACJA KOMEND =====")

        try:
            synced = await self.tree.sync()

            debug_log(
                f"[OK] Zsynchronizowano {len(synced)} komend."
            )

            for command in synced:
                debug_log(f"[SYNC] /{command.name}")

        except Exception:
            debug_log("[ERROR] Błąd synchronizacji:")
            debug_log(traceback.format_exc())

        # ==========================================
        # PODSUMOWANIE
        # ==========================================

        debug_log("===== PODSUMOWANIE =====")

        if failed_extensions:

            debug_log("Nie załadowano następujących rozszerzeń:")

            for extension in failed_extensions:
                debug_log(f"[ERROR] {extension}")

        else:
            debug_log("[OK] Wszystkie rozszerzenia załadowane.")

        debug_log("KONIEC INICJALIZACJI")
        debug_log("=" * 50)

    # ==========================================
    # GOTOWOŚĆ BOTA
    # ==========================================

    async def on_ready(self):

        debug_log("=" * 50)
        debug_log(f"[JARVIS] Zalogowano jako: {self.user}")
        debug_log(f"[JARVIS] ID: {self.user.id}")
        debug_log(f"[JARVIS] Właściciel ID: {OWNER_ID}")
        debug_log("[JARVIS] Bot jest gotowy.")
        debug_log("=" * 50)


# ==========================================
# START
# ==========================================

if not TOKEN:

    debug_log("[ERROR] Brak DISCORD_TOKEN!")

    raise RuntimeError(
        "Nie znaleziono DISCORD_TOKEN w zmiennych środowiskowych!"
    )


debug_log("[JARVIS] Uruchamianie...")

bot = JarvisBot()

try:
    bot.run(TOKEN)

except Exception:
    debug_log("[FATAL] Bot zakończył działanie z błędem:")
    debug_log(traceback.format_exc())
    raise
