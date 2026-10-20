from discord.ext import commands
from discord.ext.commands.context import Context


from cogs.database.responses import Responses
from log import Log_Type
from myBot import MyBot
from cogs.database.database import Database
from utils import checks
from utils.erros.database import Table_Not_Found
from utils.cog import Cog

async def setup(bot: MyBot):
    await bot.add_cog(Cog_Database(bot))

class Cog_Database(Cog, name= "Database"):
    async def cog_load(self):
        self.responses = Responses(self.bot)
        await super().cog_load()

    @commands.command(name="sql")
    @checks.is_developer()
    async def sql(self, context: Context, *args) -> None:
        query = " ".join(args)

        if query == "":
            await context.send("query needed")

        rows = []
        try:
            initial = query[:10].lower()
            if initial.startswith("select"):
                rows = Database.select_all(query)
            else:
                Database.update(query)
        except Exception as err:
            await self.bot.log.embed(type=Log_Type.ERROR,
                                     module=self,
                                     message=f"Erro na query `{query}`:\n{err}")
            return

        await context.send(f"` {query} `")
        if len(rows) == 0:
            initial = query[:10].lower()
            if initial.startswith("select"):
                await context.send(f"` No match found `")
            else:
                await context.send("` Database Updated `")
                return

        for row in rows:
            await context.send(f"`{row}`")

    @commands.group(invoke_without_command=True)
    async def table(self, context: Context, table: str) -> None:
        if context.invoked_subcommand is None:
            try:
                columns, rows = Database.table(table)
            except Exception as err:
                if isinstance(err,Table_Not_Found):
                    await context.send(f"` {table.upper()} not found `")
                    return
                
                raise err

            await context.send(f"` {table.upper()} `")
            await context.send(f"` Linhas: {len(rows)} `")
            await context.send(f"` {','.join(columns)} `")
            for row in rows:
                await context.send(f"` {row} `")

    @table.command(name="info",
                   aliases=["i",])
    async def table_info(self, context: Context, table: str):
        await self.responses.Table_Info(context=context,table=table)
    
    @commands.command(name="database",
                      aliases=["db"])
    async def database_command(self, context: Context) -> None:
        ...
