
from discord.ext import commands,tasks
from discord.ext.commands.context import Context

from discord import File, Member, Message, TextChannel

from cogs.insta.embeds import Embeds
from cogs.insta.database import Database
from cogs.insta.view import Post
from log import Log_Type
from myBot import MyBot

from utils import checks

async def setup(bot: MyBot):
    ...

class Responses():
    CHANNEL_ID = 1135931353720963072
    WINNER_ROLE = 893650528981098558

    def __init__(self, bot: MyBot):
        self.bot = bot

    @classmethod
    async def Post_Update(cls, context: Context, post_id: int):
        post = Database.get_by_message_id(message_id=post_id)
        if post is None:
            await context.send("Post não encontrado")

        messsage: Message = await context.bot.fetch_channel(cls.CHANNEL_ID).fetch_message(post_id)

        await messsage.edit(view=Post(likes=len(post.likes),
                                      comments=len(post.comments))
                                      )