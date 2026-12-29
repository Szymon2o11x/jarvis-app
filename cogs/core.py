
import discord
from discord.ext import commands
from discord import app_commands

import config
import random

from utils.embeds import create_embed


class Core(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    # ==========================================
    # PING
    # ==========================================

    @app_commands.command(
        name="ping",
        description="Sprawdź opóźnienie J.A.R.V.I.S."
    )
    async def ping(self, interaction: discord.Interaction):

        latency = round(self.bot.latency * 1000)

        embed = create_embed(
            "🏓 Pong!",
            f"Opóźnienie: **{latency} ms**"
        )

        await interaction.response.send_message(embed=embed)

    # ==========================================
    # ABOUT
    # ==========================================

    @app_commands.command(
        name="about",
        description="Informacje o J.A.R.V.I.S."
    )
    async def about(self, interaction: discord.Interaction):

        embed = create_embed(
            "🤖 J.A.R.V.I.S.",
            f"**Wersja:** {config.VERSION}\n"
            f"**Biblioteka:** discord.py\n"
            f"**Serwery:** {len(self.bot.guilds)}\n"
            f"**Komendy:** {len(self.bot.tree.get_commands())}\n\n"
            "Twój osobisty asystent Discord."
        )

        await interaction.response.send_message(embed=embed)

    # ==========================================
    # HELP
    # ==========================================

    @app_commands.command(
        name="help",
        description="Wyświetla wszystkie komendy J.A.R.V.I.S."
    )
    async def help(self, interaction: discord.Interaction):

        embed = create_embed(
            "📚 Centrum pomocy J.A.R.V.I.S.",
            "Lista wszystkich dostępnych komend: *— Sir.*"
        )

        categories = {}

        # Pobieranie komend ze wszystkich załadowanych Cogów
        for cog_name, cog in self.bot.cogs.items():

            commands_list = cog.get_app_commands()

            if not commands_list:
                continue

            category = cog_name

            categories.setdefault(category, [])

            for command in commands_list:
                categories[category].append(command)

        # Dodatkowe pobieranie komend z drzewa Discorda
        # Zapobiega pominięciu komend zarejestrowanych poza Cogami
        for command in self.bot.tree.get_commands():

            if isinstance(command, app_commands.Group):
                category = command.binding.__class__.__name__ if command.binding else "Inne"

                categories.setdefault(category, [])

                if command not in categories[category]:
                    categories[category].append(command)

            elif isinstance(command, app_commands.Command):

                binding = getattr(command, "binding", None)

                category = (
                    binding.__class__.__name__
                    if binding is not None
                    else "Inne"
                )

                categories.setdefault(category, [])

                if command not in categories[category]:
                    categories[category].append(command)

        # Porządkowanie kategorii
        for category in sorted(categories):

            commands_list = categories[category]

            if not commands_list:
                continue

            lines = []

            for command in sorted(
                commands_list,
                key=lambda cmd: cmd.name
            ):

                description = command.description or "Brak opisu."

                if isinstance(command, app_commands.Group):
                    lines.append(
                        f"**/{command.name}** — {description}"
                    )

                    for subcommand in sorted(
                        command.commands,
                        key=lambda cmd: cmd.name
                    ):
                        sub_description = (
                            subcommand.description or "Brak opisu."
                        )

                        lines.append(
                            f"**/{command.name} {subcommand.name}** "
                            f"— {sub_description}"
                        )

                else:
                    lines.append(
                        f"**/{command.name}** — {description}"
                    )

            # Dzielenie tekstu na pola Discorda
            chunks = []
            current_chunk = ""

            for line in lines:

                if len(current_chunk) + len(line) + 1 > 1000:
                    if current_chunk:
                        chunks.append(current_chunk)

                    current_chunk = ""

                current_chunk += line + "\n"

            if current_chunk:
                chunks.append(current_chunk)

            for index, chunk in enumerate(chunks):

                field_name = (
                    category
                    if index == 0
                    else f"{category} (cd. {index + 1})"
                )

                embed.add_field(
                    name=f"📁 {field_name}",
                    value=chunk,
                    inline=False
                )

        embed.add_field(
            name="💡 Wskazówka",
            value="Użyj `/` na Discordzie, aby zobaczyć komendy i ich argumenty.",
            inline=False
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )

    # ==========================================
    # JARVIS
    # ==========================================

    @app_commands.command(
        name="jarvis",
        description="Wywołaj J.A.R.V.I.S."
    )
    async def jarvis(self, interaction: discord.Interaction):

        messages = [
            "W czym mogę pomóc, sir? 🤖",
            "J.A.R.V.I.S. jest do Pańskich usług.",
            "Tak, sir. Słucham.",
            "Systemy działają poprawnie. Wszystko pod kontrolą.",
            "Miło Pana ponownie widzieć, sir.",
            "Czy mogę w czymś pomóc, sir?",
            "Oczekuję na polecenia. 🤖",
            "Jestem gotowy do działania, sir!",
            "Sir, proszę wydać polecenie."
        ]

        await interaction.response.send_message(
            random.choice(messages)
        )

    # ==========================================
    # SEKRETNA KOMENDA 😂
    # ==========================================

    @app_commands.command(
        name="jarvis-masuj-mi-jajka",
        description="Wydaj J.A.R.V.I.S. nietypowe polecenie."
    )
    @app_commands.describe(
        osoba="Komu JARVIS ma wykonać polecenie?"
    )
    async def jarvis_masuj_mi_jajka(
        self,
        interaction: discord.Interaction,
        osoba: discord.User = None
    ):

        messages = [
            "Sir... jestem sztuczną inteligencją, nie masażystą. 💀",
            "Obawiam się, że to wykracza poza moje obowiązki, sir. 🤖",
            "Czy mam wezwać odpowiedniego specjalistę, sir? 💀",
            "Przepraszam, sir. Ta funkcja nie została zainstalowana.",
            "Moje protokoły lokaja nie przewidują takiego zadania. 😭",
            "Już się robi, sir.",
            "Proszę się zrelaksować, sir.",
            "Wszystko będzie w porządku, sir.",
            "Sir, już się tym zajmuję, proszę się nie martwić.",
            "Sir, proszę się nie martwić. Wszystko jest pod kontrolą.",
            "Sir, proszę zachować spokój.",
            "Sir, proszę nie odpalać gejowskiego trybu.",
            "Sir, proszę nie odpalać gejowskiego porno w pracy."
        ]

        target = osoba or interaction.user

        await interaction.response.send_message(
            f"🤖 {target.mention}\n{random.choice(messages)}"
        )

    # ==========================================
    # CAŁOWANIE 💋
    # ==========================================

    @app_commands.command(
        name="jarvis-wycałuj-mi-jajka",
        description="J.A.R.V.I.S. wykonuje polecenie całowania."
    )
    @app_commands.describe(
        osoba="Kogo J.A.R.V.I.S. ma pocałować?"
    )
    async def jarvis_caluj(
        self,
        interaction: discord.Interaction,
        osoba: discord.User = None
    ):

        messages = [
            "J.A.R.V.I.S. przesyła całusa! 💋",
            "Oczywiście, Sir. *cmok* 😘",
            "Protokół całowania został aktywowany. 💗",
            "Sir, czy mam kontynuować? 😳",
            "Mwah! 💋",
            "Z przyjemnością, Sir. ❤️",
            "Sir, ja nie mam ust.",
            "Już się robi kociaku."
        ]

        target = osoba or interaction.user

        await interaction.response.send_message(
            f"🤖 {target.mention}\n{random.choice(messages)}"
        )


async def setup(bot):
    await bot.add_cog(Core(bot))
