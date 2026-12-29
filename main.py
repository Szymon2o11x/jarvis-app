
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


# ==========================================
# KONFIGURACJA
# ==========================================

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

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

        database.create_tables()

        print("\n" + "=" * 50)
        print("ŁADOWANIE J.A.R.V.I.S.")
        print("=" * 50, flush=True)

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

        # ŁADOWANIE COGÓW

        for extension in extensions:
            try:
                await self.load_extension(extension)

                cog_name = extension.split(".")[-1].capitalize()
                cog = self.get_cog(cog_name)

                if cog:
                    commands_list = cog.get_app_commands()

                    print(
                        f"[OK] {extension} | "
                        f"Cog: {cog_name} | "
                        f"Komendy: {len(commands_list)}",
                        flush=True
                    )
                else:
                    print(
                        f"[UWAGA] {extension} załadowany, "
                        f"ale Cog nie został znaleziony!",
                        flush=True
                    )

            except Exception:
                failed_extensions.append(extension)

                logging.exception(
                    "[BŁĄD ŁADOWANIA] %s",
                    extension
                )

        # ==========================================
        # DIAGNOSTYKA ZAŁADOWANYCH COGÓW
        # ==========================================

        print("\n" + "=" * 50)
        print("DIAGNOSTYKA ZAŁADOWANYCH COGÓW")
        print("=" * 50)

        for cog_name, cog in self.cogs.items():

            commands_list = cog.get_app_commands()

            print(
                f"\n[COG] {cog_name} | "
                f"Komendy: {len(commands_list)}",
                flush=True
            )

            for command in commands_list:
                print(f"    /{command.name}", flush=True)

        # ==========================================
        # DIAGNOSTYKA DRZEWA KOMEND
        # ==========================================

        print("\n" + "=" * 50)
        print("KOMENDY ZAREJESTROWANE W DRZEWIE")
        print("=" * 50)

        tree_commands = self.tree.get_commands()

        print(
            f"\nŁączna liczba komend: {len(tree_commands)}",
            flush=True
        )

        for command in tree_commands:

            print(f"\n/{command.name}", flush=True)

            if isinstance(command, app_commands.Group):

                for subcommand in command.commands:
                    print(
                        f"    /{command.name} {subcommand.name}",
                        flush=True
                    )

        # ==========================================
        # SYNCHRONIZACJA
        # ==========================================

        print("\n" + "=" * 50)
        print("SYNCHRONIZOWANIE KOMEND")
        print("=" * 50)

        try:
            synced = await self.tree.sync()

            print(
                f"\n[OK] Zsynchronizowano {len(synced)} komend.",
                flush=True
            )

            for command in synced:
                print(f"[SYNC] /{command.name}", flush=True)

        except Exception:
            logging.exception("Błąd synchronizacji komend")

        # ==========================================
        # PODSUMOWANIE BŁĘDÓW
        # ==========================================

        if failed_extensions:

            print("\n[UWAGA] Nie załadowano rozszerzeń:")

            for extension in failed_extensions:
                print(f"    [ERROR] {extension}", flush=True)

        else:
            print("\n[OK] Wszystkie rozszerzenia załadowane.")

        print("\n" + "=" * 50)
        print("KONIEC INICJALIZACJI")
        print("=" * 50, flush=True)

    # ==========================================
    # GOTOWOŚĆ BOTA
    # ==========================================

    async def on_ready(self):

        print("\n" + "=" * 50)
        print(f"[JARVIS] Zalogowano jako: {self.user}")
        print(f"[JARVIS] ID: {self.user.id}")
        print(f"[JARVIS] Właściciel ID: {OWNER_ID}")
        print("[JARVIS] Bot jest gotowy.")
        print("=" * 50, flush=True)


# ==========================================
# START
# ==========================================

if not TOKEN:
    raise RuntimeError(
        "Nie znaleziono DISCORD_TOKEN w zmiennych środowiskowych!"
    )


print("[JARVIS] Uruchamianie...", flush=True)

bot = JarvisBot()

bot.run(TOKEN)
