from database.general import Database as db
from myBot import MyBot

async def setup(bot: MyBot):
    pass

class Database(db):
    @classmethod
    def bumped(cls, member_id:int):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE member"
            sql +="\n"+f"SET coins = coins + 10"
            sql +="\n"+f"WHERE id = ?"
            args.append(member_id)
            
            cls.update(sql,args)
        except Exception as err:
            raise (err)
