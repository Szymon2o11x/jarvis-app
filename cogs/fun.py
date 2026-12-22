
import discord
from discord.ext import commands
from discord import app_commands

import random

from utils.embeds import create_embed


class Fun(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    
    # =====================================
    # JARVIS CAŁUJE 🥚
    # =====================================

    @app_commands.command(
        name="jarvis",
        description="Jarvis wycałuje jajka 💀"
    )
    @app_commands.describe(
        osoba="Kogo JARVIS ma wycałować?"
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def jarvis_kiss(
        self,
        interaction: discord.Interaction,
        osoba: discord.User = None
    ):
        target = osoba or interaction.user

        embed = discord.Embed(
            title="🤖 J.A.R.V.I.S.",
            description=(
                f"💋 JARVIS całuje jajka "
                f"{target.mention}! 🥚😭"
            ),
            color=discord.Color.pink()
        )

        await interaction.response.send_message(embed=embed)

    
    # =====================================
    # WHO'S THE DADDY 👑
    # =====================================

    @app_commands.command(
        name="who-is-the-daddy",
        description="Sprawdź, kto jest prawdziwym daddy. 👑"
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def who_is_the_daddy(self, interaction: discord.Interaction):

        embed = discord.Embed(
            title="👑 WHO'S THE DADDY?",
            description=(
                f"**{interaction.user.mention} is the daddy!**\n\n"
                "😎 Aura +1000\n"
                "👑 Status: THE DADDY"
            ),
            color=discord.Color.gold()
        )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # WHO'S THE MOMMY 💅
    # =====================================

    @app_commands.command(
        name="who-is-the-mommy",
        description="Sprawdź, kto jest prawdziwym mommy. 💅"
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def who_is_the_mommy(self, interaction: discord.Interaction):

        MOMMY_ID = 311531658618732544
        mommy = await self.bot.fetch_user(MOMMY_ID)

        embed = discord.Embed(
            title="👑 WHO'S THE MOMMY?",
            description=(
                f"**{mommy.mention} is the mommy!**\n\n"
                "💅 Aura +1000\n"
                "👑 Status: THE MOMMY"
            ),
            color=discord.Color.pink()
        )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # RZUT MONETĄ
    # =====================================

    @app_commands.command(name="coinflip", description="Rzuć monetą.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    async def coinflip(self, interaction: discord.Interaction):
        result = random.choice(["🪙 Orzeł!", "🪙 Reszka!"])
        await interaction.response.send_message(result)
        

async def setup(bot):
    await bot.add_cog(Fun(bot))

    # =====================================
    # KOSTKA
    # =====================================

    @app_commands.command(name="dice", description="Rzuć kostką.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(sides="Liczba ścian kostki.")
    async def dice(self, interaction: discord.Interaction, sides: app_commands.Range[int, 2, 100] = 6):
        result = random.randint(1, sides)
        await interaction.response.send_message(
            f"🎲 Wypadło **{result}** (kostka {sides}-ścienna)."
        )

    # =====================================
    # MAGICZNA KULA
    # =====================================

    @app_commands.command(name="8ball", description="Zadaj magicznej kuli pytanie.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(question="Twoje pytanie.")
    async def eightball(self, interaction: discord.Interaction, question: str):

        answers = [
            "Zdecydowanie tak! ✅",
            "Nie ma wątpliwości. 💯",
            "Wygląda dobrze. 😎",
            "Możliwe. 🤔",
            "Zapytaj później. ⏳",
            "Raczej nie. ❌",
            "Nie licz na to. 😬",
            "Zdecydowanie nie! 🚫"
        ]

        embed = create_embed(
            "🔮 Magiczna kula",
            f"**Pytanie:** {question}\n\n"
            f"**Odpowiedź:** {random.choice(answers)}"
        )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # WYBIERANIE
    # =====================================

    @app_commands.command(name="choose", description="J.A.R.V.I.S. wybierze za Ciebie.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(options="Opcje oddzielone przecinkami.")
    async def choose(self, interaction: discord.Interaction, options: str):

        choices = [
            option.strip()
            for option in options.split(",")
            if option.strip()
        ]

        if len(choices) < 2:
            await interaction.response.send_message(
                "❌ Podaj przynajmniej dwie opcje."
            )
            return

        await interaction.response.send_message(
            f"🎯 Wybrałem: **{random.choice(choices)}**"
        )

    # =====================================
    # PRZYTULANIE
    # =====================================

    @app_commands.command(name="hug", description="Przytul użytkownika.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user="Osoba, którą chcesz przytulić.")
    async def hug(self, interaction: discord.Interaction, user: discord.User):

        if user.id == interaction.user.id:
            message = "🤗 Przytulasz samego siebie!"
        else:
            message = f"🤗 **{interaction.user.mention}** przytula **{user.mention}**!"

        await interaction.response.send_message(message)

    # =====================================
    # DOPASOWANIE
    # =====================================

    @app_commands.command(name="ship", description="Sprawdź dopasowanie dwóch osób.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user1="Pierwsza osoba.", user2="Druga osoba.")
    async def ship(self, interaction: discord.Interaction, user1: discord.User, user2: discord.User):

        percentage = random.randint(0, 100)

        if percentage >= 80:
            result = "Idealna para! ❤️"
        elif percentage >= 50:
            result = "Jest potencjał! 💕"
        elif percentage >= 25:
            result = "Może coś z tego będzie. 💗"
        else:
            result = "Raczej tylko przyjaźń. 💔"

        embed = create_embed(
            "💘 Miłosny kalkulator",
            f"{user1.mention} ❤️ {user2.mention}\n\n"
            f"**Dopasowanie: {percentage}%**\n{result}"
        )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # AVATAR
    # =====================================

    @app_commands.command(name="avatar", description="Wyświetla avatar użytkownika.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user="Użytkownik.")
    async def avatar(self, interaction: discord.Interaction, user: discord.User = None):

        target = user or interaction.user

        embed = create_embed(f"🖼️ Avatar — {target.display_name}")
        embed.set_image(url=target.display_avatar.url)

        await interaction.response.send_message(embed=embed)

    # =====================================
    # INFORMACJE O UŻYTKOWNIKU
    # =====================================

    @app_commands.command(name="userinfo", description="Informacje o użytkowniku.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user="Użytkownik.")
    async def userinfo(self, interaction: discord.Interaction, user: discord.User = None):

        target = user or interaction.user

        embed = create_embed(f"👤 Informacje o {target.display_name}")
        embed.set_thumbnail(url=target.display_avatar.url)

        embed.add_field(name="🆔 ID", value=str(target.id), inline=False)

        embed.add_field(
            name="📅 Utworzenie konta",
            value=discord.utils.format_dt(target.created_at, style="D"),
            inline=True
        )

        member = interaction.guild.get_member(target.id) if interaction.guild else None

        if member is not None:

            joined = discord.utils.format_dt(member.joined_at, style="D") if member.joined_at else "Nieznane"

            roles = [
                role for role in member.roles
                if role.id != interaction.guild.id
            ]

            roles.sort(key=lambda role: role.position, reverse=True)

            highest_role = roles[0].mention if roles else "@everyone"

            embed.add_field(name="📥 Dołączenie do serwera", value=joined, inline=True)
            embed.add_field(name="🎭 Najwyższa rola", value=highest_role, inline=False)

        else:
            embed.add_field(name="📥 Dołączenie do serwera", value="Brak danych serwera.", inline=True)
            embed.add_field(name="🎭 Najwyższa rola", value="Brak danych serwera.", inline=False)

        embed.add_field(name="🤖 Bot", value="Tak" if target.bot else "Nie", inline=True)

        await interaction.response.send_message(embed=embed)

    # =====================================
    # WHO IS THE DADDY?
    # =====================================

    @app_commands.command(
        name="who-is-the-daddy",
        description="Sprawdź, kto jest prawdziwym daddy. 👑"
    )
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    async def who_is_the_daddy(self, interaction: discord.Interaction):

        embed = create_embed(
            "👑 WHO'S THE DADDY?",
            f"**{interaction.user.mention} is the daddy!**\n\n"
            "😎 Aura +1000\n"
            "👑 Status: THE DADDY"
        )

        await interaction.response.send_message(embed=embed)
    # =====================================
    # WHO IS THE MOMMY?
    # =====================================

    @app_commands.command(
        name="who-is-the-mommy",
        description="Sprawdź, kto jest prawdziwą mommy. 👑"
    )
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    async def who_is_the_mommy(self, interaction: discord.Interaction):

        MOMMY_ID = 311531658618732544

        mommy = await self.bot.fetch_user(MOMMY_ID)

        embed = create_embed(
            "👑 WHO'S THE MOMMY?",
            f"**{mommy.mention} is the mommy!**\n\n"
            "💅 Aura +1000\n"
            "👑 Status: THE MOMMY"
        )

        await interaction.response.send_message(embed=embed)


async def setup(bot):
    await bot.add_cog(Fun(bot))
