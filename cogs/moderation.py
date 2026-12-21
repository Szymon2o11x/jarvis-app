
import discord
from discord.ext import commands
from discord import app_commands

from datetime import timedelta

import database
import config


class Moderation(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    # ==========================================
    # POMOCNICZE
    # ==========================================

    async def send_log(self, guild, title, description, color=None):

        channel_id = database.get_log_channel(guild.id)

        if not channel_id:
            return

        channel = guild.get_channel(channel_id)

        if channel is None:
            try:
                channel = await guild.fetch_channel(channel_id)
            except discord.HTTPException:
                return

        embed = discord.Embed(
            title=title,
            description=description,
            color=color or config.COLOR
        )

        await channel.send(embed=embed)

    async def check_target(self, interaction, member):

        if member.id == interaction.user.id:
            await interaction.response.send_message(
                "❌ Nie możesz wykonać tej czynności na sobie, sir."
            )
            return False

        if member.id == interaction.guild.owner_id:
            await interaction.response.send_message(
                "❌ Nie możesz moderować właściciela serwera."
            )
            return False

        if member.top_role >= interaction.user.top_role:
            await interaction.response.send_message(
                "❌ Ten użytkownik ma taką samą lub wyższą rolę."
            )
            return False

        if member.top_role >= interaction.guild.me.top_role:
            await interaction.response.send_message(
                "❌ Moja rola jest zbyt nisko w hierarchii."
            )
            return False

        return True

    # ==========================================
    # BAN
    # ==========================================

    @app_commands.command(name="ban", description="Banuje użytkownika.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(ban_members=True)
    async def ban(
        self,
        interaction: discord.Interaction,
        uzytkownik: discord.Member,
        powod: str = "Nie podano powodu"
    ):

        if not await self.check_target(interaction, uzytkownik):
            return

        if not interaction.guild.me.guild_permissions.ban_members:
            await interaction.response.send_message(
                "❌ Nie mam uprawnienia Ban Members."
            )
            return

        await uzytkownik.ban(reason=powod)

        await interaction.response.send_message(
            f"🔨 **{uzytkownik}** został zbanowany.\nPowód: {powod}"
        )

        await self.send_log(
            interaction.guild,
            "🔨 Ban",
            f"Użytkownik: {uzytkownik.mention}\n"
            f"Moderator: {interaction.user.mention}\n"
            f"Powód: {powod}",
            config.ERROR_COLOR
        )

    # ==========================================
    # KICK
    # ==========================================

    @app_commands.command(name="kick", description="Wyrzuca użytkownika.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(kick_members=True)
    async def kick(
        self,
        interaction: discord.Interaction,
        uzytkownik: discord.Member,
        powod: str = "Nie podano powodu"
    ):

        if not await self.check_target(interaction, uzytkownik):
            return

        if not interaction.guild.me.guild_permissions.kick_members:
            await interaction.response.send_message(
                "❌ Nie mam uprawnienia Kick Members."
            )
            return

        await uzytkownik.kick(reason=powod)

        await interaction.response.send_message(
            f"👢 **{uzytkownik}** został wyrzucony.\nPowód: {powod}"
        )

        await self.send_log(
            interaction.guild,
            "👢 Kick",
            f"Użytkownik: {uzytkownik.mention}\n"
            f"Moderator: {interaction.user.mention}\n"
            f"Powód: {powod}",
            config.WARNING_COLOR
        )

    # ==========================================
    # TIMEOUT
    # ==========================================

    @app_commands.command(
        name="timeout",
        description="Wycisza użytkownika na określony czas."
    )
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(moderate_members=True)
    async def timeout(
        self,
        interaction: discord.Interaction,
        uzytkownik: discord.Member,
        minuty: app_commands.Range[int, 1, 40320],
        powod: str = "Nie podano powodu"
    ):

        if not await self.check_target(interaction, uzytkownik):
            return

        if not interaction.guild.me.guild_permissions.moderate_members:
            await interaction.response.send_message(
                "❌ Nie mam uprawnienia Moderate Members."
            )
            return

        await uzytkownik.timeout(
            timedelta(minutes=minuty),
            reason=powod
        )

        await interaction.response.send_message(
            f"🔇 **{uzytkownik}** otrzymał timeout na **{minuty} min.**\n"
            f"Powód: {powod}"
        )

        await self.send_log(
            interaction.guild,
            "🔇 Timeout",
            f"Użytkownik: {uzytkownik.mention}\n"
            f"Czas: {minuty} minut\n"
            f"Moderator: {interaction.user.mention}\n"
            f"Powód: {powod}",
            config.WARNING_COLOR
        )

    # ==========================================
    # WARN
    # ==========================================

    @app_commands.command(name="warn", description="Ostrzega użytkownika.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(moderate_members=True)
    async def warn(
        self,
        interaction: discord.Interaction,
        uzytkownik: discord.Member,
        powod: str
    ):

        if not await self.check_target(interaction, uzytkownik):
            return

        warning_id = database.add_warning(
            interaction.guild.id,
            uzytkownik.id,
            interaction.user.id,
            powod
        )

        await interaction.response.send_message(
            f"⚠️ **{uzytkownik}** otrzymał ostrzeżenie.\n"
            f"ID ostrzeżenia: `{warning_id}`\n"
            f"Powód: {powod}"
        )

        await self.send_log(
            interaction.guild,
            "⚠️ Nowe ostrzeżenie",
            f"Użytkownik: {uzytkownik.mention}\n"
            f"Moderator: {interaction.user.mention}\n"
            f"ID: `{warning_id}`\n"
            f"Powód: {powod}",
            config.WARNING_COLOR
        )

    # ==========================================
    # WARNINGS
    # ==========================================

    @app_commands.command(
        name="warnings",
        description="Wyświetla ostrzeżenia użytkownika."
    )
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(moderate_members=True)
    async def warnings(
        self,
        interaction: discord.Interaction,
        uzytkownik: discord.Member
    ):

        records = database.get_warnings(
            interaction.guild.id,
            uzytkownik.id
        )

        if not records:
            await interaction.response.send_message(
                f"✅ **{uzytkownik}** nie ma ostrzeżeń."
            )
            return

        embed = discord.Embed(
            title=f"⚠️ Ostrzeżenia: {uzytkownik}",
            color=config.WARNING_COLOR
        )

        for record in records[:20]:
            embed.add_field(
                name=f"Ostrzeżenie #{record['id']}",
                value=(
                    f"Powód: {record['reason']}\n"
                    f"Moderator ID: `{record['moderator_id']}`\n"
                    f"Data: {record['created_at']}"
                ),
                inline=False
            )

        await interaction.response.send_message(embed=embed)

    # ==========================================
    # CLEAR
    # ==========================================

    @app_commands.command(
        name="clear",
        description="Usuwa określoną liczbę wiadomości."
    )
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(manage_messages=True)
    async def clear(
        self,
        interaction: discord.Interaction,
        liczba: app_commands.Range[int, 1, 100]
    ):

        if not interaction.channel.permissions_for(
            interaction.guild.me
        ).manage_messages:
            await interaction.response.send_message(
                "❌ Nie mam uprawnienia Manage Messages."
            )
            return

        if not interaction.channel.permissions_for(
            interaction.guild.me
        ).read_message_history:
            await interaction.response.send_message(
                "❌ Nie mam uprawnienia Read Message History."
            )
            return

        await interaction.response.defer()

        deleted = await interaction.channel.purge(limit=liczba)

        await interaction.followup.send(
            f"🧹 Usunięto **{len(deleted)}** wiadomości."
        )

        await self.send_log(
            interaction.guild,
            "🧹 Czyszczenie kanału",
            f"Moderator: {interaction.user.mention}\n"
            f"Kanał: {interaction.channel.mention}\n"
            f"Usunięte wiadomości: {len(deleted)}"
        )

    # ==========================================
    # UNBAN
    # ==========================================

    @app_commands.command(
        name="unban",
        description="Zdejmuje bana z użytkownika po ID."
    )
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(ban_members=True)
    async def unban(
        self,
        interaction: discord.Interaction,
        user_id: str,
        powod: str = "Nie podano powodu"
    ):

        try:
            target_id = int(user_id)
        except ValueError:
            await interaction.response.send_message(
                "❌ Podaj prawidłowe ID użytkownika."
            )
            return

        if not interaction.guild.me.guild_permissions.ban_members:
            await interaction.response.send_message(
                "❌ Nie mam uprawnienia Ban Members."
            )
            return

        try:
            user = await self.bot.fetch_user(target_id)
            await interaction.guild.unban(
                user,
                reason=powod
            )

        except discord.NotFound:
            await interaction.response.send_message(
                "❌ Ten użytkownik nie ma bana."
            )
            return

        await interaction.response.send_message(
            f"✅ Zdjęto bana z **{user}**."
        )

        await self.send_log(
            interaction.guild,
            "✅ Unban",
            f"Użytkownik: {user} (`{user.id}`)\n"
            f"Moderator: {interaction.user.mention}\n"
            f"Powód: {powod}",
            config.SUCCESS_COLOR
        )

    # ==========================================
    # USTAW LOGI
    # ==========================================

    @app_commands.command(
        name="ustaw-logi",
        description="Ustawia kanał logów serwera."
    )
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(manage_guild=True)
    async def ustaw_logi(
        self,
        interaction: discord.Interaction,
        kanal: discord.TextChannel
    ):

        if not kanal.permissions_for(
            interaction.guild.me
        ).send_messages:
            await interaction.response.send_message(
                "❌ Nie mogę pisać na tym kanale."
            )
            return

        database.set_log_channel(
            interaction.guild.id,
            kanal.id
        )

        await interaction.response.send_message(
            f"✅ Kanał logów ustawiony na {kanal.mention}."
        )

        await self.send_log(
            interaction.guild,
            "📋 System logów",
            f"Konfiguracja logów została zmieniona przez {interaction.user.mention}.",
            config.SUCCESS_COLOR
        )

    # ==========================================
    # LOGI STATUS
    # ==========================================

    @app_commands.command(
        name="logi-status",
        description="Sprawdza konfigurację logów."
    )
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(manage_guild=True)
    async def logi_status(self, interaction: discord.Interaction):

        channel_id = database.get_log_channel(
            interaction.guild.id
        )

        embed = discord.Embed(
            title="📋 Konfiguracja logów",
            color=config.COLOR
        )

        if channel_id:
            channel = interaction.guild.get_channel(channel_id)

            if channel:
                embed.description = (
                    f"✅ Kanał logów: {channel.mention}"
                )
            else:
                embed.description = (
                    "⚠️ Zapisany kanał nie istnieje lub nie jest dostępny."
                )
        else:
            embed.description = "❌ Nie ustawiono kanału logów."

        await interaction.response.send_message(embed=embed)

    
    @commands.Cog.listener()
    async def on_message_delete(self, message):

        if not message.guild or message.author.bot:
            return

        await self.send_log(
            message.guild,
            "🗑️ Usunięto wiadomość",
            f"Autor: {message.author.mention}\n"
            f"Kanał: {message.channel.mention}\n"
            f"Treść: {message.content[:1000] or '[brak treści]'}"
        )

    @commands.Cog.listener()
    async def on_message_edit(self, before, after):

        if not before.guild or before.author.bot:
            return

        if before.content == after.content:
            return

        await self.send_log(
            before.guild,
            "✏️ Edytowano wiadomość",
            f"Autor: {before.author.mention}\n"
            f"Kanał: {before.channel.mention}\n"
            f"Przed: {before.content[:700] or '[brak treści]'}\n"
            f"Po: {after.content[:700] or '[brak treści]'}"
        )

    @commands.Cog.listener()
    async def on_member_join(self, member):

        await self.send_log(
            member.guild,
            "📥 Nowy użytkownik",
            f"{member.mention} dołączył do serwera."
        )

    @commands.Cog.listener()
    async def on_member_remove(self, member):

        await self.send_log(
            member.guild,
            "📤 Użytkownik opuścił serwer",
            f"**{member}** (`{member.id}`) opuścił serwer."
        )



async def setup(bot):
    await bot.add_cog(Moderation(bot))
