
import discord
import config


def create_embed(title, description=None, color=None):
    embed = discord.Embed(
        title=title,
        description=description,
        color=color or config.COLOR
    )

    embed.set_footer(
        text=f"{config.BOT_NAME} • v{config.VERSION}"
    )

    embed.description = (embed.description or "") + "\n\n*— Sir.*"

    return embed


def success_embed(title, description):
    return create_embed(
        f"✅ {title}",
        description,
        config.SUCCESS_COLOR
    )


def error_embed(title, description):
    return create_embed(
        f"❌ {title}",
        description,
        config.ERROR_COLOR
    )


def warning_embed(title, description):
    return create_embed(
        f"⚠️ {title}",
        description,
        config.WARNING_COLOR
    )
