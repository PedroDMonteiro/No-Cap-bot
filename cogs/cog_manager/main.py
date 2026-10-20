from pathlib import Path

import os

from discord.ext import commands
from discord.ext.commands.context import Context

from log import Log_Type
from utils import checks
from myBot import MyBot
from utils.cog import Cog

COG_TEMPLATE = {}
COG_TEMPLATE["__init__.py"]= ""
COG_TEMPLATE["main.py"] ="""from discord.ext import commands

        async def setup(bot):
            await bot.add_cog(MyCog(bot))

        class MyCog(commands.Cog):
            def __init__(self, bot):
                self.bot = bot
        """

COG_TEMPLATE["views.py"] = ""
COG_TEMPLATE["sqls.py"] = ""


async def setup(bot: MyBot):
    await bot.add_cog(Cog_Cog_Manager(bot))

class Cog_Cog_Manager(Cog, name = "Cog_Manager"):
    @commands.guild_only()
    @commands.group(name="cog",
                    aliases=["cogs"],
                    invoke_without_command=True)
    async def cogs(self, context: Context):
        if context.subcommand_passed == None:
            await context.send("Cogs carregados:\n")
            for cog in self.bot.loaded_cogs:
                await context.send(f"{cog}\n")

    @cogs.command(name="load",
                  aliases=["l"])
    @checks.is_developer()
    async def cogs_load(self, context: Context, cog_name: str):
        cog_name = cog_name.lower()
        if cog_name == "cogs":
            await context.send(f"Any changes at Cogs management module, require bot reboot")
            return

        if not (await self.load(cog_name)):
            await context.send(f"Falha ao carregar {cog_name }.")
            return
        
        await context.send(f"{cog_name} carregado.")

    async def load(self, cog_name: str) -> bool:
        if cog_name in self.bot.loaded_cogs:
            await self.bot.log.embed(type=Log_Type.ERROR,
                                     module=self,
                                     message=f"Error to load {cog_name}: Already loaded")
            return False
        
        ok = await self.__load_files(cog_name)
        if not ok:
            await self.unload(cog_name)
            await self.bot.log.embed(type=Log_Type.ERROR,
                                     module=self,
                                     message=f"Error to load {cog_name}\n-# Check logs")
            return False

        self.bot.loaded_cogs.add(cog_name)
        self.bot.log.print(Log_Type.DEBUG,f"{cog_name} loaded")
        return True

    async def __load_files(self, cog_name: str) -> bool:
        for filename in os.listdir(f"./cogs/{cog_name}"):
            if filename.endswith(".py") and not filename.startswith("__init__"):
                extension = f"cogs.{cog_name}.{filename[:-3]}"
                try:
                    await self.bot.load_extension(extension)
                except Exception as err:
                    await self.bot.log.embed(type=Log_Type.ERROR,module=self,message=f"Error to load extension {extension}: {err}")
                    await self.__unload_files(cog_name)
                    return False
                
        return True

    @cogs.command(name="unload",
                  aliases=["u"])
    @checks.is_developer()
    async def cogs_unload(self, context: Context, cog_name: str):
        cog_name = cog_name.lower()
        if cog_name == "cogs":
            await context.send(f"Any changes at Cogs management module, require bot reboot")
            return

        ok = await self.unload(cog_name)
        if not ok:
            await context.send(f"Falha ao descarregar {cog_name}")
            return

        await context.send(f"{cog_name} descarregado.")

    async def unload(self, cog_name: str) -> bool:
        if cog_name not in self.bot.loaded_cogs:
            await self.bot.log.embed(type=Log_Type.ERROR,
                                     module=self,
                                     message=f"Error to unload {cog_name}: Not loaded")
            return False
        
        await self.__unload_files(cog_name)
        self.bot.loaded_cogs.discard(cog_name)
        self.bot.log.print(Log_Type.DEBUG,
                           f"{cog_name} unloaded")
        return True
    
    async def __unload_files(self, cog_name: str):
        for filename in os.listdir(f"./cogs/{cog_name}"):
            if filename.endswith(".py") and not filename.startswith("__init__"):
                extension = f"cogs.{cog_name}.{filename[:-3]}"
                try:
                    await self.bot.unload_extension(extension)
                except Exception as err:
                    await self.bot.log.embed(type=Log_Type.ERROR,module=self,message=f"Error to unload exetension {extension}: {err}")
    
    async def reload(self, cog_name: str) -> bool:
        ok = await self.unload(cog_name)
        if not ok:
            await self.bot.log.embed(type=Log_Type.ERROR,
                                     module=self,
                                     message=f"Error to reload {cog_name}: Error on unload")
            return False
        
        ok = await self.load(cog_name)
        if not ok:
            await self.bot.log.embed(type=Log_Type.ERROR,
                                     module=self,
                                     message=f"Error to reload {cog_name}: Error on load")
            return False
        
        return True

    @cogs.command(name="reload",
                  aliases=["r"])
    @checks.is_developer()
    async def cogs_reload(self, context: Context, cog_name: str):
        cog_name = cog_name.lower()
        if cog_name == "cogs":
            await context.send(f"Any changes at Cogs management module, require bot reboot")
            return

        ok = await self.reload(cog_name)
        if not ok:
            await context.send(f"Erro ao recarrecar `{cog_name}`.")
            return
        
        await context.send(f"{cog_name} recarregado")


    async def create_cog(self, name: str):

        path = Path(f"./cogs/{name}")

        # cria pasta
        path.mkdir(parents=True, exist_ok=True)
        dir = "./cogs"
        for filename, content in COG_TEMPLATE.items():
            file = path / filename

            if not file.exists():
                file.write_text(content, encoding="utf-8")

    @cogs.command(name="new",
                  aliases=["create"])
    @checks.is_developer()
    async def cogs_create(self, context: Context, cog_name: str):
        cog_name = cog_name.lower()

        if cog_name in self.bot.loaded_cogs:
            await context.send(f"I already have a cog `{cog_name}`\nTry a diferent name")
            return
        try:
            await self.create_cog(cog_name)
        except:
            ...
            await context.send(f"Erro ao criar {cog_name}")
            return
        
        await self.bot.log.embed(Log_Type.DEBUG,module=self,message=f"{cog_name} criado")
        await context.send(f"{cog_name} criado")