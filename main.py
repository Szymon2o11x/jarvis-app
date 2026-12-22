```python
import discord
from discord.ext import commands
from discord import app_commands

import os
import logging
import sys

import config
import database

from dotenv import load_dotenv


# ==========================================
# USTAWIENIA DOSTĘPU
# ==========================================

OWNER_ID = 964552443910303815

ALLOWED_USERS = {
    OWNER_ID,
    1209114509072142359
}


# ==========================================
# LOGOWANIE
# ==========================================

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stdout,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

discord.utils.setup_logging(level=logging.INFO)

print("[JARVIS] Uruchamianie...", flush=True)


# ==========================================
# ZABEZPIECZENIE KOMEND SLASH
# ==========================================

class PrivateCommandTree(app_commands.CommandTree):

    async def interaction_check(
        self,
        interaction: discord.Interaction
    ) -> bool:

        if interaction.user.id not in ALLOWED_USERS:

            await interaction.response.send_message(
                "🔒 Nie masz uprawnień do korzystania z J.A.R.V.I.S.",
                ephemeral=True
            )

            return False

        return True


# ==========================================
# TOKEN
# ==========================================

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")


# ==========================================
# INTENCJE
# ==========================================

intents = discord.Intents.none()

intents.guilds = True
intents.members = True
intents.message_content = True


# ==========================================
# GŁÓWNA KLASA BOTA
# ==========================================

class JarvisBot(commands.Bot):

    def __init__(self):

        super().__init__(
            command_prefix=config.PREFIX,
            intents=intents,

            tree_cls=PrivateCommandTree,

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

    # ======================================
    # ŁADOWANIE MODUŁÓW
    # ======================================

    async def setup_hook(self):

        database.create_tables()

        print("----------------------------------")
        print("ŁADOWANIE J.A.R.V.I.S.")
        print("----------------------------------")

        extensions = [
            "cogs.core",
            "cogs.economy",
            "cogs.moderation",
            "cogs.fun",
            "cogs.utility",
            "cogs.ai",
            "cogs.actions"
        ]

        for extension in extensions:

            try:
                await self.load_extension(extension)
                print(f"[OK] Załadowano: {extension}")

            except Exception as error:

                print(f"[BŁĄD] {extension}: {error}")
                raise

        # ======================================
        # DIAGNOSTYKA KOMEND
        # ======================================

        print("\n[JARVIS] ZAREJESTROWANE KOMENDY:")

        for command in self.tree.get_commands():

            print(f"\n/{command.name}")

            if isinstance(command, app_commands.Command):

                for parameter in command.parameters:

                    print(
                        f"  Argument: {parameter.name} | "
                        f"Wymagany: {parameter.required}"
                    )

        # ======================================
        # SYNCHRONIZACJA DISCORD
        # ======================================

        print("\n[JARVIS] Synchronizowanie komend...")

        synced = await self.tree.sync()

        print("\n[JARVIS] ZSYNCHRONIZOWANE KOMENDY:")

        for command in synced:
            print(f"[SYNC] /{command.name}")

        print("----------------------------------
