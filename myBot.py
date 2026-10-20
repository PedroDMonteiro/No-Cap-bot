import os
import discord
from discord.ext import commands
from discord import Member

from log import Log, Log_Type

class MyBot(commands.Bot):
    def __init__(self,
                 main_guild: int,
                 prefixes: list[str]= [],
                 adm_roles:list[int] = [],
                 commands_channels:list[int] = [],
                 ):
        super().__init__(command_prefix=commands.when_mentioned_or(*prefixes),
                         case_insensitive=True,
                         intents=discord.Intents.all(),)
        
        self.guild_id = main_guild
        self.staff_roles = adm_roles
        self.commands_channels = commands_channels
        self.loaded_cogs = set()
        self.add_check(self.check)
        self.cog_count = 0

        self.devs = [
            650831130924417024, #PessimistaFeliz
            955209730639409254, #Tamanta
        ]
    
    async def is_bot_owner(self, member:Member):
        return await super().is_owner(member)
    
    def is_guild_owner(self, member:Member):
        return member.id == member.guild.owner_id

    # crown role adminstrator permissions
    def is_royalty(self, member: Member):
        return self.is_guild_owner(member) or self.is_bot_owner(member) or not set([role.id for role in member.roles]).isdisjoint(self.staff_roles[1:])

    def is_adm(self, member: Member):
        return self.is_royalty(member) or not set([role.id for role in member.roles]).isdisjoint(self.staff_roles[3:])
    
    def is_sup(self, member: Member):
        return self.is_adm(member) or not set([role.id for role in member.roles]).isdisjoint(self.staff_roles[2:])
    
    def is_mod(self, member: Member):
        return self.is_sup(member) or not set([role.id for role in member.roles]).isdisjoint(self.staff_roles[1:])
    
    def is_staff(self, member: Member):
        return set([role.id for role in member.roles]).isdisjoint(self.staff_roles[0:])
    
    async def check(self, context: commands.Context):
        if not context.guild:
            return True
        
        if context.author.guild_permissions.administrator:
            return True
        
        if self.is_sup(context.author):
            return True
            
        if context.channel.id in self.commands_channels:
            return True
            
        return False

    async def on_message_edit(self, before, after):
        await self.process_commands(after)

    async def on_ready(self):
        self.log.print(Log_Type.DEBUG,
                       f"Bot conectado como {self.user}")

    async def setup_hook(self):
        self.guild = await self.fetch_guild(self.guild_id)
        self.log = Log(default=1485802065509879948,
                       error=1485800424060489851,
                       moderation=873198241242578955,
                       call=968661076579344535,
                       guild=968662877605093386,
                       debug=1485801764623089734,)
        await self.log.setup(self)
        
        await self.load_initial_cogs()

        self.log.print(Log_Type.DEBUG,
                       "Setup finalizado")

    async def load_initial_cogs(self, ):
        for cog_name in os.listdir("./cogs"):
            if cog_name.count(".") == 0:
                if cog_name != "__pycache__":
                    await self.load_cog(cog_name)

        await self.log.embed(type=Log_Type.DEBUG,
                             module="Cog loader",
                             message="All avaiable cogs loaded")

    async def load_cog(self, cog_name: str):
        for filename in os.listdir(f"./cogs/{cog_name}"):
            try:
                if filename.endswith(".py") and not filename.startswith("__init__"):
                    await self.load_extension(f"cogs.{cog_name}.{filename[:-3]}")
                    self.log.print(Log_Type.DEBUG,
                                   f'{cog_name}.{filename[:-3]} loaded')
            except Exception as err:
                await self.log.embed(type=Log_Type.ERROR,
                                     module="Cog Loader",
                                     message=f"Error to load {cog_name}: {err}")
                await self.unload_cog(cog_name)
                return
        try:
            self.loaded_cogs.add(cog_name)
            self.log.print(Log_Type.DEBUG,
                           f"{cog_name} loaded")
        except Exception as err:
            await self.log.embed(type=Log_Type.ERROR,
                                     module="Cog Loader",
                                     message=f"Error to load {cog_name}: {err}")
            await self.unload_cog(cog_name)

    async def unload_cog(self, cog_name: str):
        try:
            for filename in os.listdir(f"./cogs/{cog_name}"):
                try:
                    if filename.endswith(".py") and not filename.startswith("__init__"):
                        await self.unload_extension(f"cogs.{cog_name}.{filename[:-3]}")
                        self.log.print(Log_Type.DEBUG,
                                       f'{cog_name}.{filename[:-3]} unloaded')
                except Exception as err:
                    await self.log.embed(type=Log_Type.ERROR,
                                         module="Cog loader",
                                         message=f"Error to unload cogs.{cog_name}.{filename[:-3]}: {err}")
        except:
            ...
        try:
            self.loaded_cogs.remove(cog_name)
        except:
            ...

        await self.log.embed(type=Log_Type.DEBUG,
                             module="Cog loader",
                             message=f"Cog {cog_name} unloaded")