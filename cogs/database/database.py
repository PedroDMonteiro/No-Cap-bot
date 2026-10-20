from cogs.database.models.column import Column
from database.general import Database as db
from utils.erros.database import Table_Not_Found
from myBot import MyBot

async def setup(bot: MyBot):
    pass

class Database(db):
    @classmethod
    def table_exist(cls, table: str) -> bool:
        args = []
        query = ""
        query += "\n" + f"SELECT *"
        query += "\n" + f"FROM information_schema.tables"
        query += "\n" + f"WHERE table_schema = 'no cap'"
        query += "\n" + f"AND TABLE_NAME = ?"
        args.append(table)

        rows = cls.select_all(query,args)

        return len(rows) > 0
    
    @classmethod
    def get_columns(cls, table: str) -> list[str]:
        if not cls.table_exist(table):
            raise Table_Not_Found(table)
        
        args = []
        query = ""
        query += "\n" + f"SELECT COLUMN_NAME"
        query += "\n" + f"FROM information_schema.columns"
        query += "\n" + f"WHERE table_schema = 'no cap'"
        query += "\n" + f"AND TABLE_NAME = ?"
        args.append(table)
        
        rows = cls.select_all(query,args)

        return [row[0] for row in rows]

    @classmethod
    def info(cls, table: str) -> tuple[list[Column],str]:
        if not cls.table_exist(table):
            raise Table_Not_Found(table)
        
        args = []
        query = ""
        query += "\n" +  f"SELECT"
        query += "\n" +  f"COLUMN_NAME"
        query += "\n" +  f",COLUMN_TYPE"
        query += "\n" +  f",COLUMN_DEFAULT"
        query += "\n" +  f",COLUMN_KEY"
        query += "\n" +  f",IS_NULLABLE"
        query += "\n" +  f",EXTRA"
        query += "\n" +  f"FROM information_schema.columns"
        query += "\n" +  f"WHERE table_schema = 'no cap'"
        query += "\n" +  f"AND table_name = ?"
        query += "\n" +  f"ORDER BY ORDINAL_POSITION"
        args.append(table)
        
        rows = cls.select_all(query,args)
        columns = [Column(name=row[0],
                          type=row[1],
                          default=row[2],
                          primary=(row[3] == 'PRI'))
                   for row in rows]

        args = []
        query = ""
        query += "\n" + f"SELECT COUNT(*)"
        query += "\n" + f"FROM {table}"
        
        rows_numbers = cls.select_one(query,args)

        return columns, rows_numbers[0]
    
    @classmethod
    def table(cls, table) -> tuple[list[str],list[any]]:
        columns = cls.get_columns(table)

        query = ""
        query += "\n" + f"SELECT {','.join(columns)}"
        query += "\n" + f"FROM {table}"
        rows = cls.select_all(query)

        return columns,rows
    