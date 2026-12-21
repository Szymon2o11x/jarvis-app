
from discord.ext import commands


def is_admin():
    return commands.has_permissions(administrator=True)
