import asyncio
import datetime

from discord import Member, Message, RawMessageUpdateEvent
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
        self.last_bumped_time = int(datetime.datetime.now().timestamp()//1) - 2*60*60 + 50
        self.last_bumped_msg_id = 0
        self.database = db()
        self.channel = await self.bot.fetch_channel(978480902093033512)
        self.reminder.start()
        await super().cog_load()

    @tasks.loop(hours=1,name="Reminder")
    async def reminder(self) -> None:
        now = int(datetime.datetime.now().timestamp()//1)

        if now >= self.last_bumped_time + 2*60*60:
            await self.channel.send("Dê bump e ganhe 10 NoCoins\n-# <@&945038105432424449>\n-# <@&865415575902355487>")

    @reminder.before_loop
    async def before_update_bot(self):
        await self.bot.wait_until_ready()

    @commands.Cog.listener()
    async def on_message(self, message: Message):
        if message.author.id != self.bump_bot:
            return

        if message.author.id != self.bump_bot:
            return

        await self.bumped(message=message)

    @commands.Cog.listener()
    async def on_raw_message_edit(self, payload: RawMessageUpdateEvent):
        # Verifica se a atualização contém embeds
        if "embeds" not in payload.data:
            return

        # Busca a mensagem atualizada
        channel = self.bot.get_channel(payload.channel_id)

        if channel is None:
            channel = await self.bot.fetch_channel(payload.channel_id)

        message = await channel.fetch_message(payload.message_id)

        if message.author.id != self.bump_bot:
            return

        await self.bumped(message=message)

    @commands.Cog.listener()
    async def on_message_edit(self, before: Message, after: Message):
        message = after
        if message.author.id != self.bump_bot:
            return
        
        await self.bumped(message=message)
        
    async def bumped(self, message: Message):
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
        
        if self.last_bumped_msg_id == message.id:
            return
        self.last_bumped_msg_id = message.id

        member = message.interaction_metadata.user
        await self.channel.send(f"{member} obg pelo bump <a:00_MeninaCore_NC:951874248010498048>")
        
        self.last_bumped_time = int(datetime.datetime.now().timestamp()//1)
        self.database.bumped(member_id=member.id)

        await asyncio.sleep(2*60*60)
        await self.reminder()