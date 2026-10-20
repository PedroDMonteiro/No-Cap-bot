import datetime
import os

from discord import File, Member, Message, VoiceState
from discord.ext import commands
from discord.ext.commands.context import Context

from cogs.debug.views import Carta_View
from log import Log_Type
from myBot import MyBot
from utils import checks, utils
from utils.cog import Cog


from cogs.economy.database import Database as economy_db
from cogs.debug.sqls import Database as db

async def setup(bot: MyBot):
    await bot.add_cog(Cog_Debug(bot))

class Cog_Debug(Cog, name= "Debug"):
    async def cog_load(self):
        self.economy_database = economy_db()
        self.database = db()
        self.channel = await self.bot.fetch_channel(862204731896365086)
        await super().cog_load()

    @commands.Cog.listener()
    async def on_message(self, message: Message):
        if message.channel.id == 862204731896365086:
            if message.author.id == 716390085896962058:
                print(message.components)

    @commands.command(name="debug")
    @checks.is_developer()
    async def debug(self, context: Context, cog_name: str, attribute_name: str) -> None:
        cog_instance = self.bot.get_cog(cog_name) # The name here is the class name

        if cog_instance:
            # Access the shared parameter
            param_value = getattr(cog_instance, attribute_name)
            await context.send(f"{cog_name}.{attribute_name}:")
            if utils.Utils.is_iterable(param_value):
                await context.send("[")
                for v in param_value:
                    await context.send(v)
                await context.send("]")
        else:
            await context.send(f"{cog_name} not found or not loaded.")
    
    @commands.command()
    async def nick(self, context: Context, member: Member = None):
        user = context.author
        if member:
            user = member
        await context.reply(f"{user.global_name=}")
        await context.reply(f"{user.display_name=}")
        await context.reply(f"{user.name=}")
        msg = await context.reply(f"{user.nick=}")

    @commands.command()
    @checks.is_developer()
    async def test(self, context: Context):
        for cmd in list(self.bot.commands):
            if cmd.cog is None:
                try:
                    await context.send(f"Removendo comando: {cmd.name}")
                    await self.bot.remove_command(cmd.name)
                except Exception as err:
                    await context.send(f"Falha ao remover comando: {cmd.name}")
                    await self.bot.log.embed(Log_Type.ERROR,f"{self}",err)

        print(self.bot.extensions)
        print([command.name for command in self.bot.commands])

    @commands.command()
    @checks.is_developer()
    async def check_members(self, context: Context):
        users_db = [user.id for user in self.economy_database.get_all()]
        bots_db = []
        for member in context.guild.members:
            if member.bot and member.id in users_db:
                bots_db.append(member.id)

        await context.send(f"Bots no banco: {bots_db}")

        try:
            self.database.delete_member(bots_db)
        except Exception as err:
            await self.bot.log.embed(type=Log_Type.ERROR,
                               module=self,
                               message=f"Error no check de usuarios: {err}")
            return
        await context.send(f"Bots removidos")

    @commands.command()
    @checks.is_developer()
    async def check_sql(self, context: Context):
        sql = "select *"
        sql += "\n"+f"FROM member"
        sql += "\n"+f"WHERE username like ?"
        rows = self.database.select_one(sql,[f"%pessimista%"])
        
        await context.send(f"{rows}")

    @commands.command()
    @checks.is_developer()
    async def v2(self, context: Context):
        view = Carta_View()
        await context.send(view=view)

    
    @commands.command(name="env")
    @checks.is_developer()
    async def env_test(self, context: Context):
        arr = os.getenv("DEVS")
        print(arr)
        await context.send(arr)