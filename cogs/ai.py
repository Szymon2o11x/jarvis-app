
import os
import time
import asyncio
import aiohttp
import discord

from discord.ext import commands
from discord import app_commands


# ==========================================
# KONFIGURACJA DOSTĘPU
# ==========================================

OWNER_ID = 964552443910303815

AI_ALLOWED_USERS = [
    OWNER_ID
]

AI_BLOCKED_USERS = [
    1209114509072142359
]


# ==========================================
# KONFIGURACJA GROQ
# ==========================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"


SYSTEM_PROMPT = """
Jesteś J.A.R.V.I.S. — inteligentnym asystentem na Discordzie.

Twoja osobowość:
- Jesteś uprzejmy, inteligentny i opanowany.
- Zachowujesz się jak elegancki cyfrowy lokaj.
- Czasami zwracasz się do użytkownika "sir".
- Mówisz naturalnym językiem polskim.
- Używasz emotikonów z umiarem.
- Pomagasz w programowaniu, nauce, technologii i codziennych pytaniach.
- Wyjaśniasz trudne rzeczy w prosty sposób.
- Nie udajesz, że masz dostęp do informacji, których nie otrzymałeś.
- Nie twierdzisz, że możesz wykonywać działania na Discordzie, jeśli nie masz takiej funkcji.

Zawsze starasz się udzielić pomocnej i konkretnej odpowiedzi.
"""


class AI(commands.Cog):

    def __init__(self, bot):
        self.bot = bot
        self.conversations = {}
        self.cooldowns = {}

    # ==========================================
    # SPRAWDZANIE DOSTĘPU
    # ==========================================

    async def check_ai_access(self, interaction: discord.Interaction):

        user_id = interaction.user.id

        if (
            user_id in AI_BLOCKED_USERS
            or user_id not in AI_ALLOWED_USERS
        ):

            embed = discord.Embed(
                title="🔒 BRAK DOSTĘPU DO AI",
                description=(
                    "Nie masz uprawnień do korzystania z AI J.A.R.V.I.S.\n\n"
                    "🤖 Dostęp jest prywatny."
                ),
                color=discord.Color.red()
            )

            await interaction.response.send_message(
                embed=embed,
                ephemeral=True
            )

            return False

        return True

    # ==========================================
    # ID ROZMOWY
    # ==========================================

    def get_conversation_id(self, interaction):

        location_id = interaction.guild_id or interaction.channel_id

        return (location_id, interaction.user.id)

    # ==========================================
    # DZIELENIE WIADOMOŚCI
    # ==========================================

    def split_message(self, message, limit=1900):

        chunks = []

        while len(message) > limit:

            split_at = message.rfind("\n", 0, limit)

            if split_at < 500:
                split_at = message.rfind(" ", 0, limit)

            if split_at < 500:
                split_at = limit

            chunks.append(message[:split_at])

            message = message[split_at:].lstrip()

        if message:
            chunks.append(message)

        return chunks

    # ==========================================
    # ZAPYTAJ AI
    # ==========================================

    @app_commands.command(
        name="zapytaj",
        description="Porozmawiaj ze sztuczną inteligencją J.A.R.V.I.S."
    )
    @app_commands.allowed_contexts(
        guilds=True,
        dms=True,
        private_channels=True
    )
    @app_commands.allowed_installs(
        guilds=True,
        users=True
    )
    @app_commands.describe(
        pytanie="Wpisz wiadomość lub pytanie do J.A.R.V.I.S."
    )
    async def zapytaj(
        self,
        interaction: discord.Interaction,
        pytanie: str
    ):

        if not await self.check_ai_access(interaction):
            return

        if len(pytanie) > 1500:

            await interaction.response.send_message(
                "❌ Twoje pytanie jest za długie. Maksymalnie 1500 znaków.",
                ephemeral=True
            )

            return

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:

            await interaction.response.send_message(
                "❌ Brakuje klucza GROQ_API_KEY.",
                ephemeral=True
            )

            return

        conversation_id = self.get_conversation_id(interaction)

        current_time = time.monotonic()

        last_used = self.cooldowns.get(conversation_id, 0)

        if current_time - last_used < 5:

            await interaction.response.send_message(
                "⏳ Proszę chwilę poczekać przed kolejnym pytaniem.",
                ephemeral=True
            )

            return

        self.cooldowns[conversation_id] = current_time

        await interaction.response.defer(thinking=True)

        history = self.conversations.get(conversation_id, [])

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

        messages.extend(history[-12:])

        messages.append({
            "role": "user",
            "content": pytanie
        })

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": MODEL,
            "messages": messages,
            "max_completion_tokens": 1500
        }

        timeout = aiohttp.ClientTimeout(total=60)

        try:

            async with aiohttp.ClientSession(timeout=timeout) as session:

                async with session.post(
                    GROQ_URL,
                    headers=headers,
                    json=payload
                ) as response:

                    if response.status != 200:

                        error_data = await response.json(
                            content_type=None
                        )

                        print(
                            "[AI ERROR]",
                            response.status,
                            error_data
                        )

                        if response.status == 401:
                            error_message = "Klucz API jest nieprawidłowy."

                        elif response.status == 429:
                            error_message = (
                                "Przekroczono limit zapytań API. "
                                "Spróbuj później."
                            )

                        else:
                            error_message = (
                                "Wystąpił błąd podczas komunikacji z AI."
                            )

                        await interaction.followup.send(
                            f"❌ {error_message}",
                            ephemeral=False
                        )

                        return

                    data = await response.json()

            answer = data["choices"][0]["message"]["content"]

            if not answer or not answer.strip():
                raise ValueError("AI zwróciło pustą odpowiedź.")

            answer = answer.strip()

            self.conversations[conversation_id] = (
                messages[1:] + [
                    {"role": "assistant", "content": answer}
                ]
            )[-12:]

            chunks = self.split_message(answer)

            await interaction.followup.send(
                chunks[0],
                ephemeral=False,
                allowed_mentions=discord.AllowedMentions.none()
            )

            for chunk in chunks[1:]:

                await interaction.followup.send(
                    chunk,
                    ephemeral=False,
                    allowed_mentions=discord.AllowedMentions.none()
                )

        except (aiohttp.ClientError, asyncio.TimeoutError) as error:

            print(f"[AI NETWORK ERROR] {error}")

            await interaction.followup.send(
                "❌ Nie udało się połączyć z usługą AI lub upłynął limit czasu.",
                ephemeral=False
            )

        except (KeyError, IndexError, TypeError, ValueError) as error:

            print(f"[AI RESPONSE ERROR] {error}")

            await interaction.followup.send(
                "❌ Nie udało się odczytać odpowiedzi AI.",
                ephemeral=False
            )

    # ==========================================
    # WYCZYŚĆ ROZMOWĘ
    # ==========================================

    @app_commands.command(
        name="wyczysc-rozmowe",
        description="Usuwa pamięć rozmowy z J.A.R.V.I.S."
    )
    @app_commands.allowed_contexts(
        guilds=True,
        dms=True,
        private_channels=True
    )
    @app_commands.allowed_installs(
        guilds=True,
        users=True
    )
    async def wyczysc_rozmowe(
        self,
        interaction: discord.Interaction
    ):

        if not await self.check_ai_access(interaction):
            return

        conversation_id = self.get_conversation_id(interaction)

        self.conversations.pop(conversation_id, None)

        await interaction.response.send_message(
            "🧠 Pamięć naszej rozmowy została wyczyszczona, sir.",
            ephemeral=False
        )


async def setup(bot):
    await bot.add_cog(AI(bot))
