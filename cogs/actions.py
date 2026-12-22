```python
import discord
import aiohttp
import random

from discord.ext import commands
from discord import app_commands


# ==========================================
# AKCJE J.A.R.V.I.S.
# ==========================================

ACTIONS = {
    # 🤝 Przyjacielskie
    "Highfive": ("highfive", "🤚", "przybija piątkę"),
    "Hug": ("hug", "🤗", "przytula"),
    "Pat": ("pat", "🥰", "głaszcze po głowie"),
    "Cuddle": ("cuddle", "🫂", "przytula się z"),
    "Wave": ("wave", "👋", "macha do"),
    "Handhold": ("handhold", "🤝", "trzyma za rękę"),
    "Poke": ("poke", "👉", "szturcha"),
    "Nuzzle": ("nuzzle", "🐱", "ociera się o"),
    "Boop": ("boop", "👉", "dotyka noska"),
    "Carry": ("carry", "💪", "nosi na rękach"),
    "Lean": ("lean", "🫂", "opiera się o"),
    "Shoulder": ("shoulder", "🫂", "opiera głowę na ramieniu"),

    # ❤️ Romantyczne
    "Kiss": ("kiss", "😘", "całuje"),
    "Blush": ("blush", "☺️", "rumieni się przy"),
    "Wink": ("wink", "😉", "puszcza oczko do"),
    "Smile": ("smile", "😊", "uśmiecha się do"),
    "Love": ("love", "❤️", "wyznaje miłość"),
    "Cheekkiss": ("cheekkiss", "💋", "całuje w policzek"),
    "Foreheadkiss": ("foreheadkiss", "🥺", "całuje w czoło"),
    "Proposal": ("proposal", "💍", "oświadcza się"),
    "Blowkiss": ("blowkiss", "😘", "przesyła buziaka"),

    # 💦 Seksualne
    "Fuck": ("fuck", "💦", "ma stosunek seksualny z"),
    "69": ("69", "💦", "uprawia seks w pozycji 69 z"),
    "Blowjob": ("blowjob", "💦", "wykonuje seks oralny na"),
    "Handjob": ("handjob", "💦", "wykonuje seks ręczny na"),
    "Cum": ("cum", "💦", "wytryskuje na"),
    "Anal": ("anal", "🍑", "ma stosunek analny z"),
    "Threesome": ("threesome", "💦", "uprawia seks w trójkącie z"),
    "Foursome": ("foursome", "💦", "uprawia seks w czwórkę z"),
    "Orgy": ("orgy", "💦", "uprawia seks grupowy z"),
    "Gangbang": ("gangbang", "💦", "uprawia seks grupowy z"),

    # 😂 Zabawne
    "Bonk": ("bonk", "🪄", "pacnięciem częstuje"),
    "Baka": ("baka", "😤", "nazywa głuptasem"),
    "Bite": ("bite", "😈", "gryzie"),
    "Dance": ("dance", "💃", "tańczy z"),
    "Feed": ("feed", "🍰", "karmi"),
    "Nom": ("nom", "🍪", "zjada coś z"),
    "Stare": ("stare", "👀", "wpatruje się w"),
    "Laugh": ("laugh", "😂", "śmieje się z"),
    "Pout": ("pout", "😗", "obraża się na"),
    "Shrug": ("shrug", "🤷", "wzrusza ramionami przy"),
    "Facepalm": ("facepalm", "🤦", "robi facepalma przez"),

    # 👊 Bojowe
    "Slap": ("slap", "👋", "daje policzek"),
    "Punch": ("punch", "👊", "uderza"),
    "Kick": ("kick", "🦶", "kopie"),
    "Fight": ("fight", "⚔️", "wdaje się w walkę z"),
    "Yeet": ("yeet", "🚀", "wyrzuca"),
    "Throw": ("throw", "💨", "rzuca"),
    "Choke": ("choke", "😵", "dusi"),

    # 😭 Emocje
    "Cry": ("cry", "😭", "płacze przy"),
    "Scream": ("scream", "😱", "krzyczy przy"),
    "Sad": ("sad", "😢", "smuci się przez"),
    "Angry": ("angry", "😡", "złości się na"),
    "Scared": ("scared", "😨", "boi się"),
    "Shy": ("shy", "👉👈", "wstydzi się przy"),
    "Happy": ("happy", "🥳", "cieszy się z"),
    "Sleep": ("sleep", "😴", "zasypia przy"),

    # 🐶 Specjalne
    "Petryk": ("petryk", "🐶", "gryzie ostatnią szarą komórkę"),
}


class Actions(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    # ==========================================
    # JARVIS - MASOWANIE 😂
    # ==========================================

    @app_commands.command(
        name="jarvis-masuj-mi-jajka",
        description="Wydaj J.A.R.V.I.S. nietypowe polecenie."
    )
    @app_commands.describe(
        osoba="Komu J.A.R.V.I.S. ma wykonać polecenie?"
    )
    async def jarvis_masuj_mi_jajka(
        self,
        interaction: discord.Interaction,
        osoba: discord.Member = None
    ):
        messages = [
            "Sir... jestem sztuczną inteligencją, nie masażystą. 💀",
            "Obawiam się, że to wykracza poza moje obowiązki, sir. 🤖",
            "Czy mam wezwać odpowiedniego specjalistę, sir? 💀",
            "Przepraszam, sir. Ta funkcja nie została zainstalowana.",
            "Moje protokoły lokaja nie przewidują takiego zadania. 😭",
            "Już sie robi Sir",
            "prosze się zrelaksować Sir",
            "Wszystko będzie w porządku, sir.",
            "Sir już się tym zajmuję, proszę się nie martwić.",
            "Sir, proszę się nie martwić. Wszystko jest pod kontrolą.",
            "Sir, proszę nie tryskać. To nie jest odpowiednie zachowanie.",
            "Sir, proszę zachować spokój. To nie jest odpowiednie zachowanie.",
            "Sir, proszę nie tryskać.",
            "Sir, proszę zachować spokój.",
            "Sir, proszę nie odpalać gejowskiego trybu.",
            "Sir, proszę nie odpalać gejowskiego porno.",
            "Sir, proszę nie odpalać gejowskiego porno w pracy.",
            "Sir, proszę nie odpalać gejowskiego porno w pracy na służbowym komputerze."
        ]

        target = osoba or interaction.user

        await interaction.response.send_message(
            f"🤖 {target.mention}\n{random.choice(messages)}"
        )

    # ==========================================
    # JARVIS - CAŁOWANIE 💋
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
        osoba: discord.Member = None
    ):
        messages = [
            "J.A.R.V.I.S. przesyła całusa! 💋",
            "Oczywiście, Sir. *cmok* 😘",
            "Protokół całowania został aktywowany. 💗",
            "Sir, czy mam kontynuować? 😳",
            "Mwah! 💋",
            "Z przyjemnością, Sir. ❤️",
            "Sir, ja nie mam ust."
        ]

        target = osoba or interaction.user

        await interaction.response.send_message(
            f"🤖 {target.mention}\n{random.choice(messages)}"
        )

    # ==========================================
    # AUTOUZUPEŁNIANIE
    # ==========================================

    async def action_autocomplete(
        self,
        interaction: discord.Interaction,
        current: str
    ):
        names = list(ACTIONS.keys()) + [
            "Enslave Him",
            "Enslave Them"
        ]

        return [
            app_commands.Choice(name=name, value=name)
            for name in names
            if current.lower() in name.lower()
        ][:25]

    # ==========================================
    # KOMENDA ACTION
    # ==========================================

    @app_commands.command(
        name="action",
        description="Wykonaj interakcję z użytkownikami."
    )
    @app_commands.guild_only()
    @app_commands.describe(
        do="Wybierz akcję.",
        user1="Pierwszy użytkownik.",
        user2="Drugi użytkownik (opcjonalnie).",
        user3="Trzeci użytkownik (opcjonalnie).",
        user4="Czwarty użytkownik (opcjonalnie).",
        user5="Piąty użytkownik (opcjonalnie)."
    )
    @app_commands.autocomplete(do=action_autocomplete)
    async def action(
        self,
        interaction: discord.Interaction,
        do: str,
        user1: discord.User,
        user2: discord.User = None,
        user3: discord.User = None,
        user4: discord.User = None,
        user5: discord.User = None
    ):

        action_name = next(
            (
                name for name in list(ACTIONS.keys()) + [
                    "Enslave Him",
                    "Enslave Them"
                ]
                if name.lower() == do.lower()
            ),
            None
        )

        if action_name is None:
            await interaction.response.send_message(
                "❌ Nie znaleziono takiej akcji.",
                ephemeral=True
            )
            return

        # Pobieranie wybranych użytkowników
        targets = [
            user for user in [user1, user2, user3, user4, user5]
            if user is not None
        ]

        # Usuwanie duplikatów
        unique_targets = []
        seen_ids = set()

        for user in targets:
            if user.id not in seen_ids:
                unique_targets.append(user)
                seen_ids.add(user.id)

        targets = unique_targets

        if action_name == "Enslave Him" and len(targets) != 1:
            await interaction.response.send_message(
                "❌ Enslave Him wymaga dokładnie jednej osoby.",
                ephemeral=True
            )
            return

        if action_name == "Enslave Them" and len(targets) < 2:
            await interaction.response.send_message(
                "❌ Enslave Them wymaga co najmniej dwóch osób.",
                ephemeral=True
            )
            return

        actor = interaction.user
        mentions = ", ".join(user.mention for user in targets)

        # ======================================
        # ENSLAVE HIM
        # ======================================

        if action_name == "Enslave Him":

            embed = discord.Embed(
                title="⛓️ Enslave Him",
                description=(
                    f"**{actor.mention}** przejmuje kontrolę nad "
                    f"**{targets[0].mention}**!\n\n"
                    "🔗 Rozpoczęto fikcyjną misję J.A.R.V.I.S."
                ),
                color=discord.Color.dark_red()
            )

            embed.set_footer(
                text="J.A.R.V.I.S. • System interakcji"
            )

            await interaction.response.send_message(
                embed=embed,
                allowed_mentions=discord.AllowedMentions(users=True)
            )
            return

        # ======================================
        # ENSLAVE THEM
        # ======================================

        if action_name == "Enslave Them":

            embed = discord.Embed(
                title="⛓️ Enslave Them",
                description=(
                    f"**{actor.mention}** przejmuje kontrolę nad grupą:\n"
                    f"{mentions}\n\n"
                    "🔗 Rozpoczęto fikcyjną misję J.A.R.V.I.S."
                ),
                color=discord.Color.dark_red()
            )

            embed.set_footer(
                text="J.A.R.V.I.S. • System interakcji"
            )

            await interaction.response.send_message(
                embed=embed,
                allowed_mentions=discord.AllowedMentions(users=True)
            )
            return

        # ======================================
        # POZOSTAŁE AKCJE
        # ======================================

        endpoint, emoji, description = ACTIONS[action_name]

        embed = discord.Embed(
            title=f"{emoji} {action_name}",
            description=(
                f"**{actor.mention}** {description} "
                f"**{mentions}**!"
            ),
            color=discord.Color.blurple()
        )

        await interaction.response.defer()

        try:
            api_url = f"https://nekos.best/api/v2/{endpoint}"
            timeout = aiohttp.ClientTimeout(total=15)

            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.get(api_url) as response:

                    if response.status == 200:
                        data = await response.json()
                        results = data.get("results", [])

                        if results:
                            gif_url = results[0].get("url")

                            if gif_url:
                                embed.set_image(url=gif_url)

        except (
            aiohttp.ClientError,
            TimeoutError,
            ValueError
        ) as error:
            print(f"[ACTIONS API ERROR] {error}")

        embed.set_footer(
            text="J.A.R.V.I.S. • System interakcji"
        )

        await interaction.followup.send(
            embed=embed,
            allowed_mentions=discord.AllowedMentions(users=True)
        )


async def setup(bot):
    await bot.add_cog(Actions(bot))
```
