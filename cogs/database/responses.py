from discord.ext.commands.context import Context

from cogs.database.database import Database
from myBot import MyBot
from utils.erros.database import Table_Not_Found

async def setup(bot: MyBot):
    ...
    
class Responses():
    def __init__(self, bot: MyBot):
        self.bot = bot

    @classmethod
    async def Table_Info(cls, context: Context, table: str):
        try:
            columns, rows = Database.info(table)
        except Exception as err:
            if isinstance(err,Table_Not_Found):
                await context.send(f"` {table.upper()} not found `")
                return
            
            raise err

        await context.send(f"` {table.upper()} `")
        await context.send(f"` Linhas: {rows} `")

        await context.send(f"` Nome | Tipo | Default | Primary `")
        for column in columns:
            await context.send(f"` {column.name} | {column.type} | {column.default} | {"・" if column.primary else " " }`")