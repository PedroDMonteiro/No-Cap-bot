
from discord.ext.commands.context import Context

from discord import AllowedMentions, File, Member, Message, TextChannel

from cogs.economy.embeds import Embeds
from cogs.economy.database import Database

from myBot import MyBot

Roles = []

async def setup(bot: MyBot):
    ...
    
class Responses():

    def __init__(self, bot):
        self.bot = bot

    @staticmethod
    async def Shop(context: Context):
        ...