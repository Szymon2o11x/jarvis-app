
import discord
from discord.ext import commands
from dotenv import load_dotenv

import os
import asyncio
import logging
import sys

import config
import database


# =====================================
# LOGOWANIE
# =====================================

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stdout,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

discord.utils.setup_logging(level=logging.INFO)

print("[JARVIS] Uruchamianie...", flush=True)


# =====================================
# KONFIGURACJA
# =====================================

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.none()
intents.guilds = True
intents.members = True
intents.message_content = True


# =====================================
# J.A.R.V.I.S. BOT
# =====================================

class JarvisBot(commands.Bot):

    def __init__(self):
        super().__init__(
            command_prefix=config.PREFIX,
            intents=intents,

            allowed_installs=discord.app_commands.AppInstallationType(
                guild=True,
                user=True
            ),

            allowed_contexts=discord.app_commands.AppCommandContext(
                guild=True,
                dm_channel=True,
                private_channel=True
            ),

            help_command=None
        )

        self.console_task = None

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

        synced = await self.tree.sync()

        print("----------------------------------")
        print(f"Zsynchronizowano: {len(synced)} komend")
        print("----------------------------------")

    async def close(self):

        if (
            self.console_task
            and not self.console_task.done()
            and self.console_task != asyncio.current_task()
        ):
            self.console_task.cancel()

        await super().close()


bot = JarvisBot()


# =====================================
# KONSOLA J.A.R.V.I.S.
# =====================================

async def console_loop():

    print("\n====================================")
    print("       KONSOLA J.A.R.V.I.S.")
    print("====================================")
    print("ID_KANAŁU | wiadomość")
    print("------------------------------------")
    print("help     - pomoc")
    print("status   - status bota")
    print("ping     - opóźnienie")
    print("servers  - liczba serwerów")
    print("exit     - zamknij bota")
    print("====================================")

    while not bot.is_closed():

        try:
            line = await asyncio.to_thread(
                input,
                "J.A.R.V.I.S. > "
            )

        except EOFError:
            print("[INFO] Brak wejścia konsoli. Wyłączam konsolę.")
            break

        except asyncio.CancelledError:
            break

        except Exception as error:
            print(f"[BŁĄD KONSOLI] {error}")
            break

        line = line.strip()

        if not line:
            continue

        if line.lower() == "exit":
            print("Zamykanie J.A.R.V.I.S., sir.")
            await bot.close()
            break

        elif line.lower() == "help":
            print("help | status | ping | servers | exit")
            print("Wysyłanie: ID_KANAŁU | wiadomość")
            continue

        elif line.lower() == "status":
            print("J.A.R.V.I.S. jest online, sir.")
            continue

        elif line.lower() == "ping":
            print(f"Opóźnienie: {round(bot.latency * 1000)} ms")
            continue

        elif line.lower() == "servers":
            print(f"Serwery: {len(bot.guilds)}")
            continue

        if "|" not in line:
            print("[BŁĄD] Nieprawidłowy format.")
            continue

        channel_id, message = line.split("|", 1)

        try:
            channel_id = int(channel_id.strip())
        except ValueError:
            print("[BŁĄD] Nieprawidłowe ID kanału.")
            continue

        message = message.strip()

        if not message:
            print("[BŁĄD] Wiadomość jest pusta.")
            continue

        if len(message) > 2000:
            print("[BŁĄD] Wiadomość przekracza limit Discorda.")
            continue

        try:
            channel = await bot.fetch_channel(channel_id)

            if not isinstance(channel, discord.abc.Messageable):
                print("[BŁĄD] Nie można wysyłać na ten kanał.")
                continue

            await channel.send(message)

            print("[OK] Wiadomość wysłana, sir.")

        except discord.NotFound:
            print("[BŁĄD] Nie znaleziono kanału.")

        except discord.Forbidden:
            print("[BŁĄD] Brak dostępu do kanału.")

        except discord.HTTPException as error:
            print(f"[BŁĄD Discord] {error}")


# =====================================
# ZDARZENIA
# =====================================

@bot.event
async def on_ready():

    print("----------------------------------")
    print(f"Zalogowano jako: {bot.user}")
    print(f"Nazwa: {config.BOT_NAME}")
    print(f"ID: {bot.user.id}")
    print("J.A.R.V.I.S. jest online!")
    print("----------------------------------")

    # Konsola działa tylko w lokalnym terminalu
    if sys.stdin.isatty():

        if bot.console_task is None or bot.console_task.done():
            bot.console_task = asyncio.create_task(console_loop())


# =====================================
# URUCHAMIANIE
# =====================================

if not TOKEN:
    raise RuntimeError(
        "Nie znaleziono DISCORD_TOKEN!"
    )

bot.run(TOKEN)
