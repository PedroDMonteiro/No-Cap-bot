import datetime
import os
import discord
from discord.ext import commands
from discord import Member

from log import Log, Log_Type
from utils.utils import STAFF_LEVELS

class MyBot(commands.Bot):
    def __init__(self,
                 main_guild: int,
                 prefixes: list[str]= [],
                 commands_channels:list[int] = [],
                 ):
        super().__init__(command_prefix=commands.when_mentioned_or(*prefixes),
                         case_insensitive=True,
                         intents=discord.Intents.all(),)
        
        self.disconnected_at: datetime.datetime | None = None
        self.guild_id = main_guild
        self.commands_channels = commands_channels
        self.loaded_cogs = set()
        self.add_check(self.check)
        self.cog_count = 0

        self.devs = [
            650831130924417024, #PessimistaFeliz
            955209730639409254, #Tamanta
        ]

    def is_dev(self, member: Member):
        return member.id in self.devs
    
    def is_administrator_or_higher(self, member: Member):
        ret = member.guild_permissions.administrator
        return ret or self.is_dev(member)

    def is_royalty_or_higher(self, member: Member):
        ret = STAFF_LEVELS.CROWN.value.role_id in [role.id for role in member.roles]
        return ret or self.is_administrator_or_higher(member)
    
    def is_lorde_or_higher(self, member: Member):
        ret = STAFF_LEVELS.LORDE.value.role_id in [role.id for role in member.roles]
        return ret or self.is_royalty_or_higher(member)

    def is_adm_or_higher(self, member: Member):
        ret = STAFF_LEVELS.ADM.value.role_id in [role.id for role in member.roles]
        return ret or self.is_lorde_or_higher(member)
    
    def is_sup_or_higher(self, member: Member):
        ret = STAFF_LEVELS.SUP.value.role_id in [role.id for role in member.roles]
        return ret or self.is_adm_or_higher(member)
    
    def is_mod_or_higher(self, member: Member):
        ret = STAFF_LEVELS.MOD.value.role_id in [role.id for role in member.roles]
        return ret or self.is_sup_or_higher(member)
    
    def is_staff_or_higher(self, member: Member):
        ret = STAFF_LEVELS.STAFF.value.role_id in [role.id for role in member.roles]
        return ret or self.is_mod_or_higher(member)

    def is_suporte_or_higher(self, member: Member):
        ret = STAFF_LEVELS.SUPORT.value.role_id in [role.id for role in member.roles]
        return ret or self.is_staff_or_higher(member)

    async def check(self, context: commands.Context):
        if not context.guild:
            return True
        
        if context.author.guild_permissions.administrator:
            return True
        
        if self.is_adm_or_higher(context.author):
            return True

        if context.channel.category.id in self.commands_channels:
            return True
        
        if context.channel.id in self.commands_channels:
            return True
        
        return False

    async def on_message_edit(self, before, after):
        await self.process_commands(after)

    async def on_disconnect(self):
        if self.disconnected_at is None:
            self.log.print(Log_Type.ERROR,
                           f"Bot perdeu a conexão {self.user}")
            self.disconnected_at = datetime.datetime.now(datetime.timezone.utc)

    async def on_resumed(self):
        self.connection_restored()

    async def on_ready(self):
        self.connection_restored()

    def connection_restored(self):
        msg = f"Bot conectado como {self.user}"
        self.log.print(Log_Type.DEBUG,msg)
        
        if self.disconnected_at is None:
            return

        duration = datetime.datetime.now(datetime.timezone.utc) - self.disconnected_at
        msg = f"Conexão restabelecida após {duration.total_seconds():.2f}s"
        self.log.print(Log_Type.DEBUG,msg)

        self.disconnected_at = None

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