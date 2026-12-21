
import discord
from discord.ext import commands
from discord import app_commands

import random
import time

import config
import database

from utils.embeds import create_embed, success_embed, error_embed
from utils.formatting import format_money, format_time


class Economy(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    def get_guild_id(self, interaction):
        return interaction.guild_id if interaction.guild_id is not None else 0

    # =====================================
    # BALANCE
    # =====================================

    @app_commands.command(name="balance", description="Sprawdza stan portfela i banku.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user="Użytkownik, którego saldo chcesz sprawdzić.")
    async def balance(self, interaction: discord.Interaction, user: discord.User = None):

        guild_id = self.get_guild_id(interaction)
        target = user or interaction.user

        database.register_user(guild_id, target.id)
        data = database.get_user(guild_id, target.id)

        embed = create_embed(f"💰 Portfel — {target.display_name}", color=config.COLOR)
        embed.set_thumbnail(url=target.display_avatar.url)
        embed.add_field(name="👛 Portfel", value=format_money(data["wallet"]), inline=True)
        embed.add_field(name="🏦 Bank", value=format_money(data["bank"]), inline=True)
        embed.add_field(name="💎 Łącznie", value=format_money(data["wallet"] + data["bank"]), inline=False)

        if interaction.guild is None:
            embed.set_footer(text="Prywatna ekonomia J.A.R.V.I.S.")

        await interaction.response.send_message(embed=embed)

    # =====================================
    # WORK
    # =====================================

    @app_commands.command(name="work", description="Pracuj i zarabiaj pieniądze.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    async def work(self, interaction: discord.Interaction):

        guild_id = self.get_guild_id(interaction)
        user_id = interaction.user.id

        database.register_user(guild_id, user_id)
        cooldown = database.get_cooldown(guild_id, user_id, "work")
        now = time.time()

        if cooldown and cooldown > now:
            await interaction.response.send_message(
                f"⏳ Musisz odpocząć jeszcze **{format_time(int(cooldown - now))}**."
            )
            return

        reward = random.randint(config.WORK_MIN, config.WORK_MAX)
        database.update_wallet(guild_id, user_id, reward)
        database.set_cooldown(guild_id, user_id, "work", now + config.WORK_COOLDOWN)

        await interaction.response.send_message(
            embed=success_embed("Praca zakończona!", f"Zarobiłeś **{format_money(reward)}**.")
        )

    # =====================================
    # DAILY
    # =====================================

    @app_commands.command(name="daily", description="Odbierz codzienną nagrodę.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    async def daily(self, interaction: discord.Interaction):

        guild_id = self.get_guild_id(interaction)
        user_id = interaction.user.id

        database.register_user(guild_id, user_id)
        cooldown = database.get_cooldown(guild_id, user_id, "daily")
        now = time.time()

        if cooldown and cooldown > now:
            await interaction.response.send_message(
                f"⏳ Następną nagrodę odbierzesz za **{format_time(int(cooldown - now))}**."
            )
            return

        reward = config.DAILY_REWARD
        database.update_wallet(guild_id, user_id, reward)
        database.set_cooldown(guild_id, user_id, "daily", now + config.DAILY_COOLDOWN)

        await interaction.response.send_message(
            embed=success_embed("Codzienna nagroda!", f"Otrzymujesz **{format_money(reward)}**.")
        )

    # =====================================
    # DEPOSIT
    # =====================================

    @app_commands.command(name="deposit", description="Wpłać pieniądze do banku.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(amount="Kwota do wpłacenia.")
    async def deposit(self, interaction: discord.Interaction, amount: app_commands.Range[int, 1, 1000000000]):

        guild_id = self.get_guild_id(interaction)
        database.register_user(guild_id, interaction.user.id)

        result = database.deposit_money(guild_id, interaction.user.id, amount)

        if not result:
            await interaction.response.send_message(
                embed=error_embed("Brak pieniędzy", "Nie masz wystarczającej ilości pieniędzy w portfelu.")
            )
            return

        await interaction.response.send_message(
            embed=success_embed("Wpłata zakończona", f"Wpłacono **{format_money(amount)}** do banku.")
        )

    # =====================================
    # WITHDRAW
    # =====================================

    @app_commands.command(name="withdraw", description="Wypłać pieniądze z banku.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(amount="Kwota do wypłacenia.")
    async def withdraw(self, interaction: discord.Interaction, amount: app_commands.Range[int, 1, 1000000000]):

        guild_id = self.get_guild_id(interaction)
        database.register_user(guild_id, interaction.user.id)

        result = database.withdraw_money(guild_id, interaction.user.id, amount)

        if not result:
            await interaction.response.send_message(
                embed=error_embed("Brak pieniędzy", "Nie masz wystarczającej ilości pieniędzy w banku.")
            )
            return

        await interaction.response.send_message(
            embed=success_embed("Wypłata zakończona", f"Wypłacono **{format_money(amount)}** z banku.")
        )

    # =====================================
    # LEADERBOARD
    # =====================================

    @app_commands.command(name="leaderboard", description="Wyświetla ranking najbogatszych.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    async def leaderboard(self, interaction: discord.Interaction):

        guild_id = self.get_guild_id(interaction)
        rows = database.get_leaderboard(guild_id, 10)

        title = "🏆 Ranking prywatnej ekonomii" if interaction.guild is None else "🏆 Ranking najbogatszych"
        description = "Najbogatsi użytkownicy prywatnej ekonomii:" if interaction.guild is None else "Najbogatsi użytkownicy serwera:"

        embed = create_embed(title, description)

        if not rows:
            embed.description = "Brak użytkowników w rankingu."
        else:
            medals = ["🥇", "🥈", "🥉"]

            for index, row in enumerate(rows):
                medal = medals[index] if index < 3 else f"`#{index + 1}`"
                total = row["wallet"] + row["bank"]

                embed.add_field(
                    name=f"{medal} <@{row['user_id']}>",
                    value=f"**{format_money(total)}**",
                    inline=False
                )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # DODAJ PRZEDMIOT
    # =====================================

    @app_commands.command(name="dodaj-przedmiot", description="Dodaje nowy przedmiot do sklepu.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(
        nazwa="Nazwa nowego przedmiotu.",
        cena="Cena przedmiotu.",
        opis="Opis przedmiotu."
    )
    async def dodaj_przedmiot(
        self,
        interaction: discord.Interaction,
        nazwa: str,
        cena: app_commands.Range[int, 1, 1000000000],
        opis: str
    ):

        if interaction.guild is None:
            if not await self.bot.is_owner(interaction.user):
                await interaction.response.send_message(
                    "❌ Tylko właściciel J.A.R.V.I.S. może dodawać przedmioty w DM.",
                    ephemeral=True
                )
                return
        else:
            if not interaction.user.guild_permissions.administrator:
                await interaction.response.send_message(
                    "❌ Musisz mieć uprawnienia administratora.",
                    ephemeral=True
                )
                return

        nazwa = nazwa.strip()
        opis = opis.strip()

        if not nazwa or len(nazwa) > 50 or not opis or len(opis) > 200:
            await interaction.response.send_message(
                "❌ Nazwa musi mieć 1–50 znaków, a opis 1–200 znaków.",
                ephemeral=True
            )
            return

        try:
            database.add_shop_item(
                self.get_guild_id(interaction),
                nazwa,
                cena,
                opis
            )
        except Exception as error:
            print(f"[SKLEP ERROR] {error}")
            await interaction.response.send_message(
                "❌ Nie udało się dodać przedmiotu. Sprawdź konsolę.",
                ephemeral=True
            )
            return

        await interaction.response.send_message(
            embed=success_embed(
                "Dodano przedmiot!",
                f"📦 **{nazwa}**\n"
                f"💰 Cena: **{format_money(cena)}**\n"
                f"📝 Opis: {opis}"
            )
        )

    # =====================================
    # SHOP
    # =====================================

    @app_commands.command(name="sklep", description="Wyświetla sklep ekonomii.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    async def sklep(self, interaction: discord.Interaction):

        guild_id = self.get_guild_id(interaction)
        items = database.get_shop(guild_id)

        title = "🛒 Sklep prywatnej ekonomii" if interaction.guild is None else "🛒 Sklep J.A.R.V.I.S."
        embed = create_embed(title, "Dostępne przedmioty:")

        if not items:
            embed.description = "Sklep jest obecnie pusty."
        else:
            for item in items:
                embed.add_field(
                    name=f"📦 {item['item']}",
                    value=f"**Cena:** {format_money(item['price'])}\n{item['description'] or 'Brak opisu.'}",
                    inline=False
                )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # BUY
    # =====================================

    @app_commands.command(name="kup", description="Kup przedmiot ze sklepu.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(item="Nazwa przedmiotu.")
    async def kup(self, interaction: discord.Interaction, item: str):

        guild_id = self.get_guild_id(interaction)
        database.register_user(guild_id, interaction.user.id)

        result = database.buy_shop_item(guild_id, interaction.user.id, item)

        if result == "not_found":
            await interaction.response.send_message(
                embed=error_embed("Nie znaleziono przedmiotu", "Taki przedmiot nie istnieje w sklepie.")
            )
            return

        if result == "no_money":
            await interaction.response.send_message(
                embed=error_embed("Brak pieniędzy", "Nie masz wystarczającej ilości pieniędzy.")
            )
            return

        await interaction.response.send_message(
            embed=success_embed("Zakup zakończony!", f"Kupiono przedmiot **{item}**.")
        )

    # =====================================
    # INVENTORY
    # =====================================

    @app_commands.command(name="ekwipunek", description="Wyświetla Twój ekwipunek.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(user="Użytkownik, którego ekwipunek chcesz sprawdzić.")
    async def ekwipunek(self, interaction: discord.Interaction, user: discord.User = None):

        guild_id = self.get_guild_id(interaction)
        target = user or interaction.user

        database.register_user(guild_id, target.id)
        items = database.get_inventory(guild_id, target.id)

        embed = create_embed(f"🎒 Ekwipunek — {target.display_name}")

        if not items:
            embed.description = "Ekwipunek jest pusty."
        else:
            for item in items:
                embed.add_field(
                    name=f"📦 {item['item']}",
                    value=f"Ilość: **{item['amount']}**",
                    inline=True
                )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # SELL
    # =====================================

    @app_commands.command(name="sprzedaj", description="Sprzedaj przedmiot z ekwipunku.")
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(item="Nazwa przedmiotu.", amount="Liczba sztuk do sprzedania.")
    async def sprzedaj(
        self,
        interaction: discord.Interaction,
        item: str,
        amount: app_commands.Range[int, 1, 1000000] = 1
    ):

        guild_id = self.get_guild_id(interaction)
        database.register_user(guild_id, interaction.user.id)

        result = database.sell_shop_item(guild_id, interaction.user.id, item, amount)

        if result == "not_found":
            await interaction.response.send_message(
                embed=error_embed("Nie znaleziono przedmiotu", "Taki przedmiot nie istnieje w sklepie.")
            )
            return

        if result == "no_item":
            await interaction.response.send_message(
                embed=error_embed("Brak przedmiotu", "Nie masz takiej liczby przedmiotów w ekwipunku.")
            )
            return

        await interaction.response.send_message(
            embed=success_embed(
                "Sprzedaż zakończona!",
                f"Sprzedano **{amount} × {item}** za **{format_money(result)}**."
            )
        )


async def setup(bot):
    await bot.add_cog(Economy(bot))
