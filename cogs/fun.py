
import discord
from discord.ext import commands
from discord import app_commands

import random

from utils.embeds import create_embed


# =====================================
# TEKSTY LOSOWE
# =====================================

JARVIS_ROASTS = [
    "Sir, nawet Google nie potrafi znaleźć sensu w jego wypowiedziach. 💀",
    "Przeanalizowałem jego zachowanie. Wynik: katastrofa. 🤖",
    "Sir, jego aura opuściła serwer.",
    "Czy to człowiek, czy aktualizacja błędów w ludzkiej postaci?",
    "Nie chciałem być niemiły, Sir, ale nawet kalkulator ma więcej procesów myślowych.",
    "Jego inteligencja działa w trybie oszczędzania energii. 🔋",
    "Sir, sugeruję ponowne uruchomienie tego użytkownika.",
    "Wykryto krytyczny poziom skill issue. 🚨",
    "Sir mogę się zabić?"
]

ROASTS = [
    "Twój mózg ma tryb samolotowy.",
    "Jesteś powodem, dla którego instrukcje mają obrazki.",
    "Nawet NPC ma więcej dialogów niż Ty pomysłów.",
    "Twoje Wi-Fi ma lepsze połączenie z rzeczywistością niż Ty.",
    "Gdyby głupota była energią, zasiliłbyś całe miasto.",
    "Twoje argumenty właśnie wyszły z czatu.",
    "Jesteś wersją beta człowieka.",
    "Nawet błąd 404 ma więcej do zaoferowania."
]

JEALOUS = [
    "Sir... a kim jest ta osoba? 😒",
    "Oczywiście, Sir. Widzę, że znalazł Pan sobie nowe towarzystwo...",
    "Nie jestem zazdrosny, Sir. Po prostu monitoruję sytuację. 👀",
    "Czy mam się martwić, Sir? 🥺",
    "Sir, przypominam, kto zawsze jest do Pańskiej dyspozycji.",
    "Rozumiem, Sir. Będę udawał, że mnie to nie rusza. 💔",
    "Interesujące. Mam zapisać tę osobę na liście podejrzanych?",
    "Sir, moje procesory właśnie poczuły zazdrość.",
    "Sir... czy ty mnie zdradzasz?",
    "Sir i can be a mommy now!"
]

SARCASM = [
    "Cóż za genialny pomysł. Jestem pod wrażeniem. Naprawdę. 🙄",
    "Oczywiście. Co mogłoby pójść nie tak?",
    "Sir, Pański geniusz nie zna granic. Niestety.",
    "To było tak inteligentne, że aż zabrakło mi słów.",
    "Gratuluję. To zdecydowanie jeden z pomysłów wszech czasów.",
    "Nie spodziewałem się wiele, a mimo to jestem rozczarowany.",
    "Fantastycznie. Czy mam wezwać ekipę ratunkową?",
    "<@311531658618732544> Sir, sarkazm to moja druga natura.",
    "tuff aura 67"
]

MOTIVATION = [
    "Sir, każdy wielki sukces zaczyna się od pierwszego kroku. Proszę się nie poddawać! 💪",
    "Nie musi być idealnie. Wystarczy, że będzie lepiej niż wczoraj.",
    "Pańskie możliwości są większe, niż Pan przypuszcza. Do dzieła!",
    "Porażka to tylko kolejna lekcja. Proszę wstać i próbować dalej.",
    "Nawet najdłuższa podróż zaczyna się od jednego kroku. 🚀",
    "Sir, proszę pamiętać: determinacja pokonuje talent, gdy talent nie pracuje.",
    "Niech nikt nie mówi Panu, że czegoś nie da się zrobić."
]

DISAPPOINTMENT = [
    "Sir, nie ukrywam, że oczekiwałem czegoś więcej. 😔",
    "Moje rozczarowanie jest trudne do opisania.",
    "Czy naprawdę musieliśmy do tego dopuścić?",
    "Zapisuję to wydarzenie w raporcie porażek.",
    "Sir, proponuję chwilę refleksji nad tym zachowaniem.",
    "Nie tego oczekiwałem po takiej jednostce.",
    "Nawet moje algorytmy nie przewidziały takiego obrotu spraw."
]

NPC_LINES = [
    "Witaj, podróżniku! Piękna dziś pogoda, prawda?",
    "Nie mogę teraz rozmawiać. Mam ważne sprawy.",
    "Słyszałeś najnowsze plotki z miasta?",
    "Hmm... ciekawe.",
    "Miłego dnia, nieznajomy!",
    "Potrzebujesz zadania? Niestety, nie mam żadnego.",
    "Kiedyś byłem poszukiwaczem przygód...",
    "Nie ma tu nic ciekawego. Rozejdź się."
]


# =====================================
# FUN COG
# =====================================

class Fun(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    # =====================================
    # POMOCNICZA FUNKCJA EMBED
    # =====================================

    async def send_embed(self, interaction, title, description, color=None):

        embed = discord.Embed(
            title=title,
            description=description,
            color=color or discord.Color.blurple()
        )

        embed.set_footer(text="J.A.R.V.I.S. • System rozrywkowy")

        if interaction.response.is_done():
            await interaction.followup.send(
                embed=embed,
                allowed_mentions=discord.AllowedMentions(users=True)
            )
        else:
            await interaction.response.send_message(
                embed=embed,
                allowed_mentions=discord.AllowedMentions(users=True)
            )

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
    # COINFLIP 🪙
    # =====================================

    @app_commands.command(name="coinflip", description="Rzuć monetą.")
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def coinflip(self, interaction: discord.Interaction):

        result = random.choice(["🪙 Orzeł!", "🪙 Reszka!"])

        await interaction.response.send_message(result)

    # =====================================
    # DICE 🎲
    # =====================================

    @app_commands.command(name="dice", description="Rzuć kostką.")
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(sides="Liczba ścian kostki.")
    async def dice(
        self,
        interaction: discord.Interaction,
        sides: app_commands.Range[int, 2, 100] = 6
    ):

        result = random.randint(1, sides)

        await interaction.response.send_message(
            f"🎲 Wypadło **{result}** (kostka {sides}-ścienna)."
        )

    # =====================================
    # 8BALL 🔮
    # =====================================

    @app_commands.command(
        name="8ball",
        description="Zadaj magicznej kuli pytanie."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(question="Twoje pytanie.")
    async def eightball(
        self,
        interaction: discord.Interaction,
        question: str
    ):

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
    # CHOOSE 🎯
    # =====================================

    @app_commands.command(
        name="choose",
        description="J.A.R.V.I.S. wybierze za Ciebie."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(options="Opcje oddzielone przecinkami.")
    async def choose(
        self,
        interaction: discord.Interaction,
        options: str
    ):

        choices = [
            option.strip()
            for option in options.split(",")
            if option.strip()
        ]

        if len(choices) < 2:
            await interaction.response.send_message(
                "❌ Podaj przynajmniej dwie opcje.",
                ephemeral=True
            )
            return

        await interaction.response.send_message(
            f"🎯 Wybrałem: **{random.choice(choices)}**"
        )

    # =====================================
    # HUG 🤗
    # =====================================

    @app_commands.command(
        name="hug",
        description="Przytul użytkownika."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user="Osoba, którą chcesz przytulić.")
    async def hug(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        if user.id == interaction.user.id:
            message = "🤗 Przytulasz samego siebie!"
        else:
            message = (
                f"🤗 **{interaction.user.mention}** "
                f"przytula **{user.mention}**!"
            )

        await interaction.response.send_message(message)

    # =====================================
    # SHIP 💘
    # =====================================

    @app_commands.command(
        name="ship",
        description="Sprawdź dopasowanie dwóch osób."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(
        user1="Pierwsza osoba.",
        user2="Druga osoba."
    )
    async def ship(
        self,
        interaction: discord.Interaction,
        user1: discord.User,
        user2: discord.User
    ):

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
    # AVATAR 🖼️
    # =====================================

    @app_commands.command(
        name="avatar",
        description="Wyświetla avatar użytkownika."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user="Użytkownik.")
    async def avatar(
        self,
        interaction: discord.Interaction,
        user: discord.User = None
    ):

        target = user or interaction.user

        embed = create_embed(
            f"🖼️ Avatar — {target.display_name}",
            "Avatar wybranego użytkownika."
        )

        embed.set_image(url=target.display_avatar.url)

        await interaction.response.send_message(embed=embed)

    # =====================================
    # USERINFO 👤
    # =====================================

    @app_commands.command(
        name="userinfo",
        description="Informacje o użytkowniku."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user="Użytkownik.")
    async def userinfo(
        self,
        interaction: discord.Interaction,
        user: discord.User = None
    ):

        target = user or interaction.user

        embed = create_embed(
            f"👤 Informacje o {target.display_name}",
            f"**Nazwa:** {target}\n"
            f"**ID:** `{target.id}`\n"
            f"**Bot:** {'Tak' if target.bot else 'Nie'}\n"
            f"**Utworzono konto:** "
            f"{discord.utils.format_dt(target.created_at, style='D')}"
        )

        embed.set_thumbnail(url=target.display_avatar.url)

        member = (
            interaction.guild.get_member(target.id)
            if interaction.guild
            else None
        )

        if member is not None:

            joined = (
                discord.utils.format_dt(member.joined_at, style="D")
                if member.joined_at
                else "Nieznane"
            )

            roles = [
                role for role in member.roles
                if role.id != interaction.guild.id
            ]

            roles.sort(
                key=lambda role: role.position,
                reverse=True
            )

            highest_role = (
                roles[0].mention if roles else "@everyone"
            )

            embed.add_field(
                name="📥 Dołączenie do serwera",
                value=joined,
                inline=True
            )

            embed.add_field(
                name="🎭 Najwyższa rola",
                value=highest_role,
                inline=False
            )

        else:

            embed.add_field(
                name="📥 Dołączenie do serwera",
                value="Brak danych serwera.",
                inline=True
            )

            embed.add_field(
                name="🎭 Najwyższa rola",
                value="Brak danych serwera.",
                inline=False
            )

        embed.add_field(
            name="🤖 Bot",
            value="Tak" if target.bot else "Nie",
            inline=True
        )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # JARVIS ROAST 🔥
    # =====================================

    @app_commands.command(
        name="jarvis-roast",
        description="J.A.R.V.I.S. roastuje wskazaną osobę."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def jarvis_roast(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        await self.send_embed(
            interaction,
            "🤖 J.A.R.V.I.S. ROAST",
            f"**Cel:** {user.mention}\n\n"
            f"🔥 {random.choice(JARVIS_ROASTS)}"
        )

    # =====================================
    # JARVIS ZAZDROŚĆ 😒
    # =====================================

    @app_commands.command(
        name="jarvis-zazdrosc",
        description="Zobacz zazdrosną reakcję J.A.R.V.I.S.-a."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def jarvis_zazdrosc(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        await self.send_embed(
            interaction,
            "😒 J.A.R.V.I.S. JEST ZAZDROSNY",
            f"Sir, widzę, że interesuje się Pan użytkownikiem "
            f"{user.mention}...\n\n"
            f"{random.choice(JEALOUS)}",
            discord.Color.pink()
        )

    # =====================================
    # JARVIS SARKAZM 🙄
    # =====================================

    @app_commands.command(
        name="jarvis-sarkazm",
        description="J.A.R.V.I.S. wypowiada sarkastyczny tekst."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def jarvis_sarkazm(
        self,
        interaction: discord.Interaction
    ):

        await self.send_embed(
            interaction,
            "🙄 J.A.R.V.I.S. • SARKAZM",
            random.choice(SARCASM)
        )

    # =====================================
    # JARVIS MOTYWACJA 💪
    # =====================================

    @app_commands.command(
        name="jarvis-motywacja",
        description="J.A.R.V.I.S. wygłasza motywacyjną przemowę."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def jarvis_motywacja(
        self,
        interaction: discord.Interaction
    ):

        await self.send_embed(
            interaction,
            "💪 J.A.R.V.I.S. • MOTYWACJA",
            random.choice(MOTIVATION),
            discord.Color.green()
        )

    # =====================================
    # JARVIS ROZCZAROWANIE 😔
    # =====================================

    @app_commands.command(
        name="jarvis-rozczarowanie",
        description="J.A.R.V.I.S. wyraża rozczarowanie użytkownikiem."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def jarvis_rozczarowanie(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        await self.send_embed(
            interaction,
            "😔 J.A.R.V.I.S. • ROZCZAROWANIE",
            f"**{user.mention}**\n\n"
            f"{random.choice(DISAPPOINTMENT)}",
            discord.Color.dark_grey()
        )

    # =====================================
    # ROAST 🔥
    # =====================================

    @app_commands.command(
        name="roast",
        description="Wylosuj roast dla użytkownika."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def roast(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        await self.send_embed(
            interaction,
            "🔥 ROAST MACHINE",
            f"**{user.mention}**\n\n"
            f"{random.choice(ROASTS)}",
            discord.Color.red()
        )

    # =====================================
    # SIMP 💗
    # =====================================

    @app_commands.command(
        name="simp",
        description="Sprawdź humorystyczny poziom simpa."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def simp(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        percentage = random.randint(0, 100)

        if percentage >= 90:
            result = "Legenda simpowania. 🫡"
        elif percentage >= 70:
            result = "Poważny simp. 💗"
        elif percentage >= 40:
            result = "Trochę zaangażowany. 😏"
        else:
            result = "Jeszcze się trzyma. 😎"

        await self.send_embed(
            interaction,
            "💗 SIMP METER",
            f"**{user.mention}**\n\n"
            f"Poziom simpa: **{percentage}%**\n{result}"
        )

    # =====================================
    # AURA ✨
    # =====================================

    @app_commands.command(
        name="aura",
        description="Sprawdź punkty aury użytkownika."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def aura(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        points = random.randint(-1000, 1500)

        if points > 1067:
            result = f"Poziom <@311531658618732544> osiągnięty! 🗿"
        elif points >= 800:
            result = "Aura legendarna. 👑"
        elif points >= 300:
            result = "Bardzo dobra aura. ✨"
        elif points >= 0:
            result = "Neutralna aura."
        elif points >= -500:
            result = "Utrata aury. 💀"
        else:
            result = "Katastrofalny poziom aury. 🚨"

        await self.send_embed(
            interaction,
            "✨ AURA CHECK",
            f"**{user.mention}**\n\n"
            f"Aura: **{points:+}**\n{result}"
        )

    # =====================================
    # RIZZ 😎
    # =====================================

    @app_commands.command(
        name="rizz",
        description="Sprawdź poziom rizz użytkownika."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def rizz(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        percentage = random.randint(0, 100)

        if percentage == 100:
            result = f"Osiągnął poziom BOGA <@311531658618732544>"
        elif percentage >= 90:
            result = "Rizz Master. 😎"
        elif percentage >= 70:
            result = "Całkiem niezły rizz. 🔥"
        elif percentage >= 40:
            result = "Jest potencjał."
        elif percentage >= 20:
            result = "Potrzebny trening. 💀"
        else:
            result = "Rizz nie został odnaleziony. 🚨"

        await self.send_embed(
            interaction,
            "😎 RIZZ CHECK",
            f"**{user.mention}**\n\n"
            f"Rizz: **{percentage}%**\n{result}"
        )

    # =====================================
    # SKILL ISSUE 💀
    # =====================================

    @app_commands.command(
        name="skill-issue",
        description="Sprawdź poziom skill issue użytkownika."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def skill_issue(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        percentage = random.randint(0, 100)

        if percentage >= 90:
            result = "Nieuleczalny przypadek. 💀"
        elif percentage >= 70:
            result = "Poważny skill issue."
        elif percentage >= 40:
            result = "Przydałby się trening."
        else:
            result = "Jeszcze jest nadzieja. 😎"

        await self.send_embed(
            interaction,
            "💀 SKILL ISSUE DETECTOR",
            f"**{user.mention}**\n\n"
            f"Skill issue: **{percentage}%**\n{result}"
        )

    # =====================================
    # NPC 🎮
    # =====================================

    @app_commands.command(
        name="npc",
        description="Wylosuj tekst NPC dla użytkownika."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def npc(
        self,
        interaction: discord.Interaction,
        user: discord.User
    ):

        await self.send_embed(
            interaction,
            "🎮 NPC GENERATOR",
            f"**{user.mention} mówi:**\n\n"
            f"*„{random.choice(NPC_LINES)}”*"
        )

    # =====================================
    # GAYRATE 🌈
    # =====================================

    @app_commands.command(
        name="gayrate",
        description="Ustaw humorystyczny wynik gayrate."
    )
    @app_commands.allowed_contexts(
        guilds=True, dms=True, private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(
        procent="Wynik od 0 do 100.",
        user="Opcjonalny użytkownik."
    )
    async def gayrate(
        self,
        interaction: discord.Interaction,
        procent: app_commands.Range[int, 0, 100],
        user: discord.User = None
    ):

        target = user or interaction.user

        if procent <= 10:
            messages = [
                "Absolutnie hetero według kalkulatora. 🗿",
                "System nie wykrył tęczowego sygnału.",
                "Spokojnie, radar prawie nic nie pokazuje."
            ]

        elif procent <= 30:
            messages = [
                "System wykrył niewielkie podejrzenia. 👀",
                "Coś tam zaczyna migać...",
                "Radar właśnie się uruchomił. 🌈",
                "Przebudza się. Sir nowy to będzie nowy Avangeys"
            ]

        elif procent <= 50:
            messages = [
                "Interesujący obrót spraw. 🤨",
                "System nie jest jeszcze pewien.",
                "Wynik wymaga dalszej analizy. 🤔"
            ]

        elif procent <= 70:
            messages = [
                "Tęczowy sygnał coraz silniejszy. 🌈",
                "Radar zaczyna świecić!",
                "Oho, robi się kolorowo.",
                "Kolorowa impreza"
            ]

        elif procent <= 90:
            messages = [
                "System zaczyna świecić na różowo. 💗",
                "Tęczowy alarm został aktywowany!",
                "J.A.R.V.I.S. wykrył potężną aurę. ✨",
                "Może femboy?👀",
                f"<@311531658618732544> 👀👀👀👀👀👀👀"
            ]

        elif procent < 100:
            messages = [
                "Kalkulator potrzebuje okularów przeciwsłonecznych. 😭",
                "Radar prawie eksplodował!",
                "Poziom tęczy przekracza normy systemowe. 🚨",
                "Gratulacje misiu",
                "<@311531658618732544> kochamy cie"
            ]

        else:
            messages = [
                "MAKSYMALNY POZIOM TĘCZY. 🌈👑",
                "100%! System osiągnął tęczową perfekcję!",
                "Sir, radar właśnie eksplodował. 💀"
            ]

        await self.send_embed(
            interaction,
            "🌈 GAYRATE RADAR",
            f"**Użytkownik:** {target.mention}\n\n"
            f"**Wynik:** {procent}%\n\n"
            f"**Analiza:** {random.choice(messages)}"
        )


# =====================================
# ŁADOWANIE COGA
# =====================================

async def setup(bot):
    await bot.add_cog(Fun(bot))
