
import discord
from discord.ext import commands
from discord import app_commands

import database
from utils.embeds import create_embed


class Utility(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    async def cog_load(self):
        with database.connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS welcome_settings (
                    guild_id INTEGER PRIMARY KEY,
                    welcome_channel_id INTEGER,
                    goodbye_channel_id INTEGER
                )
            """)

    def get_settings(self, guild_id):
        with database.connect() as conn:
            return conn.execute(
                "SELECT * FROM welcome_settings WHERE guild_id = ?",
                (guild_id,)
            ).fetchone()

    def save_channel(self, guild_id, column, channel_id):
        if column not in ("welcome_channel_id", "goodbye_channel_id"):
            raise ValueError("Nieprawidłowa kolumna.")

        with database.connect() as conn:
            conn.execute("""
                INSERT INTO welcome_settings (guild_id)
                VALUES (?)
                ON CONFLICT(guild_id) DO NOTHING
            """, (guild_id,))

            conn.execute(
                f"UPDATE welcome_settings SET {column} = ? WHERE guild_id = ?",
                (channel_id, guild_id)
            )

    # =====================================
    # INFORMACJE O SERWERZE
    # =====================================

    @app_commands.command(
        name="serverinfo",
        description="Wyświetla informacje o serwerze."
    )
    @app_commands.allowed_contexts(
        guilds=True,
        dms=True,
        private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def serverinfo(self, interaction: discord.Interaction):

        guild = interaction.guild

        if guild is None:
            await interaction.response.send_message(
                "📊 Informacje o serwerze są dostępne tylko na serwerze Discord.",
                ephemeral=False
            )
            return

        embed = create_embed(
            f"📊 Informacje o serwerze: {guild.name}",
            f"**🆔 ID:** `{guild.id}`\n"
            f"**👑 Właściciel:** <@{guild.owner_id}>\n"
            f"**👥 Liczba członków:** {guild.member_count}\n"
            f"**💬 Liczba kanałów:** {len(guild.channels)}\n"
            f"**🎭 Liczba ról:** {len(guild.roles)}\n"
            f"**📅 Utworzono:** {discord.utils.format_dt(guild.created_at, style='D')}"
        )

        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)

        await interaction.response.send_message(embed=embed)

    # =====================================
    # INFORMACJE O ROLI
    # =====================================

    @app_commands.command(
        name="roleinfo",
        description="Wyświetla informacje o wybranej roli."
    )
    @app_commands.allowed_contexts(
        guilds=True,
        dms=True,
        private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(role_name="Nazwa roli.")
    async def roleinfo(
        self,
        interaction: discord.Interaction,
        role_name: str
    ):

        if interaction.guild is None:
            await interaction.response.send_message(
                "🎭 Informacje o rolach są dostępne tylko na serwerze Discord.",
                ephemeral=False
            )
            return

        role = discord.utils.find(
            lambda r: r.name.lower() == role_name.lower(),
            interaction.guild.roles
        )

        if role is None:
            await interaction.response.send_message(
                f"❌ Nie znaleziono roli **{role_name}**.",
                ephemeral=False
            )
            return

        permissions = [
            permission.replace("_", " ").title()
            for permission, enabled in role.permissions
            if enabled
        ]

        permissions_text = ", ".join(permissions[:15]) if permissions else "Brak"

        embed = create_embed(
            f"🎭 Informacje o roli: {role.name}",
            f"**🆔 ID:** `{role.id}`\n"
            f"**🎨 Kolor:** `{role.color}`\n"
            f"**👥 Członkowie:** {len(role.members)}\n"
            f"**📍 Pozycja:** {role.position}\n"
            f"**📢 Wzmiankowanie:** {'Tak' if role.mentionable else 'Nie'}\n"
            f"**🔒 Oddzielona:** {'Tak' if role.hoist else 'Nie'}\n\n"
            f"**🔑 Uprawnienia:**\n{permissions_text}"
        )

        await interaction.response.send_message(embed=embed)

    # =====================================
    # ANKIETA
    # =====================================

    @app_commands.command(
        name="poll",
        description="Tworzy ankietę TAK/NIE."
    )
    @app_commands.allowed_contexts(
        guilds=True,
        dms=True,
        private_channels=True
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.describe(question="Treść pytania.")
    async def poll(self, interaction: discord.Interaction, question: str):

        if len(question) > 1000:
            await interaction.response.send_message(
                "❌ Pytanie jest za długie. Maksymalnie 1000 znaków.",
                ephemeral=False
            )
            return

        embed = create_embed(
            "📊 Ankieta",
            f"**{question}**\n\n"
            "👍 — Tak\n"
            "👎 — Nie\n\n"
            f"**Autor:** {interaction.user.mention}"
        )

        await interaction.response.send_message(embed=embed)
        message = await interaction.original_response()

        await message.add_reaction("👍")
        await message.add_reaction("👎")

    # =====================================
    # USTAWIENIA POWITAŃ
    # =====================================

    @app_commands.command(
        name="ustaw-powitania",
        description="Ustawia kanał powitań."
    )
    @app_commands.guild_only()
    @app_commands.default_permissions(manage_guild=True)
    async def ustaw_powitania(
        self,
        interaction: discord.Interaction,
        kanal: discord.TextChannel
    ):

        self.save_channel(
            interaction.guild.id,
            "welcome_channel_id",
            kanal.id
        )

        await interaction.response.send_message(
            f"✅ Kanał powitań ustawiony na {kanal.mention}.",
            ephemeral=True
        )

    @app_commands.command(
        name="ustaw-pozegnania",
        description="Ustawia kanał pożegnań."
    )
    @app_commands.guild_only()
    @app_commands.default_permissions(manage_guild=True)
    async def ustaw_pozegnania(
        self,
        interaction: discord.Interaction,
        kanal: discord.TextChannel
    ):

        self.save_channel(
            interaction.guild.id,
            "goodbye_channel_id",
            kanal.id
        )

        await interaction.response.send_message(
            f"✅ Kanał pożegnań ustawiony na {kanal.mention}.",
            ephemeral=True
        )

    @app_commands.command(
        name="powitania-status",
        description="Pokazuje konfigurację powitań i pożegnań."
    )
    @app_commands.guild_only()
    @app_commands.default_permissions(manage_guild=True)
    async def powitania_status(self, interaction: discord.Interaction):

        settings = self.get_settings(interaction.guild.id)

        if settings is None:
            welcome = "Nie ustawiono"
            goodbye = "Nie ustawiono"
        else:
            welcome_id = settings["welcome_channel_id"]
            goodbye_id = settings["goodbye_channel_id"]

            welcome = f"<#{welcome_id}>" if welcome_id else "Nie ustawiono"
            goodbye = f"<#{goodbye_id}>" if goodbye_id else "Nie ustawiono"

        embed = create_embed(
            "⚙️ Konfiguracja powitań",
            f"**👋 Kanał powitań:** {welcome}\n"
            f"**🚪 Kanał pożegnań:** {goodbye}"
        )

        await interaction.response.send_message(embed=embed, ephemeral=True)

    # =====================================
    # POWITANIE NOWEGO CZŁONKA
    # =====================================

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):

        settings = self.get_settings(member.guild.id)

        if settings is None or not settings["welcome_channel_id"]:
            return

        channel = member.guild.get_channel(settings["welcome_channel_id"])

        if channel is None:
            return

        embed = create_embed(
            "👋 Witamy na serwerze!",
            f"Witaj {member.mention}!\n\n"
            f"Miło Cię widzieć na **{member.guild.name}**!\n"
            f"Jesteś naszym członkiem numer **{member.guild.member_count}**.\n\n"
            "Życzymy miłej zabawy! 🎉"
        )

        embed.set_thumbnail(url=member.display_avatar.url)

        await channel.send(embed=embed)

    # =====================================
    # POŻEGNANIE CZŁONKA
    # =====================================

    @commands.Cog.listener()
    async def on_member_remove(self, member: discord.Member):

        settings = self.get_settings(member.guild.id)

        if settings is None or not settings["goodbye_channel_id"]:
            return

        channel = member.guild.get_channel(settings["goodbye_channel_id"])

        if channel is None:
            return

        embed = create_embed(
            "🚪 Członek opuścił serwer",
            f"**{discord.utils.escape_markdown(member.display_name)}** opuścił serwer.\n"
            "Do zobaczenia! 👋"
        )

        embed.set_thumbnail(url=member.display_avatar.url)

        await channel.send(embed=embed)

    # =====================================
    # WYSYŁANIE WIADOMOŚCI
    # =====================================

    @app_commands.command(
        name="say",
        description="Wyślij wiadomość jako J.A.R.V.I.S."
    )
    @app_commands.describe(
        wiadomosc="Treść wiadomości do wysłania."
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
    async def say(self, interaction: discord.Interaction, wiadomosc: str):

        if len(wiadomosc) > 2000:
            await interaction.response.send_message(
                "❌ Wiadomość jest za długa. Maksymalnie 2000 znaków.",
                ephemeral=False
            )
            return

        if (
            interaction.guild is not None
            and not interaction.permissions.manage_messages
        ):
            await interaction.response.send_message(
                "❌ Nie masz uprawnień do używania tej komendy.",
                ephemeral=True
            )
            return

        await interaction.response.send_message(
            wiadomosc,
            ephemeral=False,
            allowed_mentions=discord.AllowedMentions.none()
        )


async def setup(bot):
    await bot.add_cog(Utility(bot))
