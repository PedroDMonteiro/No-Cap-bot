import asyncio
import datetime

from discord import Member, Message
from discord.ext import commands,tasks

from log import Log_Type
from myBot import MyBot
from cogs.bump.sqls import Database as db
from utils.cog import Cog

async def setup(bot: MyBot):
    await bot.add_cog(Cog_Bump(bot))

class Cog_Bump(Cog, name = "Bump"):
    async def cog_load(self):
        self.bump_bot = 302050872383242240
        self.last_bumped = int(datetime.datetime.now().timestamp()//1) - 2*60*60 + 50
        self.database = db()
        self.channel = await self.bot.fetch_channel(978480902093033512)
        self.reminder.start()
        await super().cog_load()

    @tasks.loop(hours=1,name="Reminder")
    async def reminder(self) -> None:
        now = int(datetime.datetime.now().timestamp()//1)

        if now >= self.last_bumped + 2*60*60:
            await self.channel.send("Dê bump e ganhe 10 NoCoins\n-# <@&945038105432424449>\n-# <@&865415575902355487>")

    @reminder.before_loop
    async def before_update_bot(self):
        await self.bot.wait_until_ready()

    @commands.Cog.listener()
    async def on_message(self, message: Message):
        if message.author.id != self.bump_bot:
            return

        if not message.embeds:
            return
        
        if not message.embeds[0].description.strip().startswith("Bump"):
            return
        
        if message.interaction_metadata is None:
            print(
                f"Bump detectado, mas sem interaction_metadata. "
                f"Mensagem: {message.id}"
            )
            return
        
        await self.bumped(member=message.interaction_metadata.user)

    async def bumped(self, member: Member):
        await self.channel.send(f"{member} obg pelo bump <a:00_MeninaCore_NC:951874248010498048>")
        self.last_bumped = int(datetime.datetime.now().timestamp()//1)
        self.database.bumped(member_id=member.id)

        await asyncio.sleep(2*60*60)
        await self.reminder()