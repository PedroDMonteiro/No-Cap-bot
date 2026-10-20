from functools import wraps

from discord import Member, User

from database.general import Database as db
from utils.erros.database import User_Not_Found
from cogs.economy.models.user import User as md_User

from myBot import MyBot

async def setup(bot: MyBot):
    pass

class Database(db):
    @classmethod
    def new_member(cls, user:Member):
        try:
            args = []
            sql=""
            sql +="\n"+f"INSERT INTO member (id, username)"
            sql +="\n"+f"values (?, ?)"
            args.append(user.id)
            args.append(user.name)

            cls.update(sql,args)
        except Exception as err:
            raise (err)
    
    @classmethod
    def get(cls, identifier:int|Member|User) -> md_User:
        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id

        args = []
        sql=""
        sql +="\n"+f"SELECT id"
        sql +="\n"+f",username"
        sql +="\n"+f",xp"
        sql +="\n"+f",coins"
        sql +="\n"+f",week_messages"
        sql +="\n"+f",total_messages"
        sql +="\n"+f",week_time_call"
        sql +="\n"+f",total_time_call"
        sql +="\n"+f"FROM member"
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        row = cls.select_one(sql,args)

        if row is None:
            return None

        return md_User(id=id,
                       username=row[1],
                       xp=int(row[2]),
                       coins=int(row[3]),
                       week_messages=int(row[4]),
                       total_messages=int(row[5]),
                       week_time_call=int(row[6]),
                       total_time_call=int(row[7]),
                       )

    @classmethod
    def get_all(cls, ) -> list[md_User]:
        sql=""
        sql +="\n"+f"SELECT id"
        sql +="\n"+f",username"
        sql +="\n"+f",xp"
        sql +="\n"+f",points"
        sql +="\n"+f",week_messages"
        sql +="\n"+f",total_messages"
        sql +="\n"+f",week_time_call"
        sql +="\n"+f",total_time_call"
        sql +="\n"+f"FROM member"
        rows = cls.select_all(sql)

        return [md_User(id=id,
                        username=row[1],
                        xp=int(row[2]),
                        coins=int(row[3]),
                        week_messages=int(row[4]),
                        total_messages=int(row[5]),
                        week_time_call=int(row[6]),
                        total_time_call=int(row[7]),
                        )
                for row in rows]

    @classmethod
    def add_coins(cls, identifier: int|Member|User, coins: int) -> md_User:
        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id

        args = []
        sql=""
        sql +="\n"+f"UPDATE member"
        sql +="\n"+f"SET coins = coins + ?"
        args.append(coins)
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        cls.update(sql,args)

        return cls.get(identifier=identifier)
    
    @classmethod
    def remove_coins(cls, identifier: int|Member|User, coins: int) -> md_User:
        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id
            
        args = []
        sql=""
        sql +="\n"+f"UPDATE member"
        sql +="\n"+f"SET coins = GREATEST(coins - ?, 0)"
        args.append(coins)
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        cls.update(sql,args)

        return cls.get(identifier=identifier)

    @classmethod
    def set_coins(cls, identifier: int|Member|User, coins: int) -> md_User:
        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id

        args = []
        sql=""
        sql +="\n"+f"UPDATE member"
        sql +="\n"+f"SET coins = ?"
        args.append(coins)
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        cls.update(sql,args)

        return cls.get(identifier=identifier)

    @classmethod
    def get_coins_rank(cls, ) -> list[md_User]:
        sql=""
        sql +="\n"+f"SELECT id,username,xp,coins"
        sql +="\n"+f"FROM member"
        sql +="\n"+f"ORDER BY coins desc"
        rows = cls.select_all(sql)

        return [md_User(id=int(row[0]),
                    username=row[1],
                    xp=int(row[2]),
                    coins=int(row[3]),
                    week_messages=0,
                    )
                for row in rows]

    @classmethod
    def add_xp(cls, identifier: int|Member|User, points: int) -> md_User:
        if cls.get(identifier) is None:
            if not isinstance(identifier,Member):
                raise User_Not_Found(identifier)
            
            cls.new_member(identifier)

        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id
            
        args = []
        sql=""
        sql +="\n"+f"UPDATE member"
        sql +="\n"+f"SET xp = xp + ?"
        args.append(points)
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        cls.update(sql,args)

        return cls.get(identifier=identifier)

    @classmethod
    def add_time_call(cls, identifier: int|Member|User, time: int) -> md_User:
        if cls.get(identifier) is None:
            if not isinstance(identifier,Member):
                raise User_Not_Found(identifier)
            
            cls.new_member(identifier)

        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id
            
        args = []
        sql=""
        sql +="\n"+f"UPDATE member"
        sql +="\n"+f"SET week_time_call = week_time_call + ?"
        sql +="\n"+f",total_time_call = total_time_call + ?"
        args.append(time)
        args.append(time)
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        cls.update(sql,args)

        return cls.get(identifier=identifier)
    
    @classmethod
    def add_message(cls, identifier: int|Member|User) -> md_User:
        if cls.get(identifier) is None:
            if not isinstance(identifier,Member):
                raise User_Not_Found(identifier)
            
            cls.new_member(identifier)

        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id
            
        args = []
        sql=""
        sql +="\n"+f"UPDATE member"
        sql +="\n"+f"SET week_messages = week_messages + 1"
        sql +="\n"+f",total_message = total_messages + 1"
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        cls.update(sql,args)

        return cls.get(identifier=identifier)
    
    @classmethod
    def remove_xp(cls, identifier: int|Member|User, points: int) -> md_User:
        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id
            
        args = []
        sql=""
        sql +="\n"+f"UPDATE member"
        sql +="\n"+f"SET xp = GREATEST(xp - ?, 0)"
        args.append(points)
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        cls.update(sql,args)

        return cls.get(identifier=identifier)
    
    @classmethod
    def set_xp(cls, identifier: int|Member|User, points: int) -> md_User:
        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id
        
        args = []
        sql=""
        sql +="\n"+f"UPDATE member"
        sql +="\n"+f"SET xp = ?"
        args.append(points)
        sql +="\n"+f"WHERE id = ?"
        args.append(id)

        cls.update(sql,args)

        return cls.get(identifier=identifier)

    @classmethod
    def get_xp_rank(cls, ) -> list[md_User]:
        sql=""
        sql +="\n"+f"SELECT id,username,xp,coins"
        sql +="\n"+f"FROM member"
        sql +="\n"+f"ORDER BY xp desc"
        rows = cls.select_all(sql)

        return [md_User(id=int(row[0]),
                    username=row[1],
                    xp=int(row[2]),
                    coins=int(row[3]),)
                for row in rows]
    
    @classmethod
    def get_xp_multiplier(cls, member_id: int) -> float:
        args = []
        sql = ""
        sql += "\n"+f"SELECT v.xp_multiplier"
        sql += "\n"+f"FROM vip_member vu"
        sql += "\n"+f"LEFT JOIN vips v on v.id = vu.vip_id "
        sql += "\n"+f"WHERE vu.member_id = ?"
        args.append(member_id)
        sql += "\n"+f"AND active = TRUE"

        row = cls.select_one(sql,args)

        if row is None:
            return 1.0

        return float(row[0])

    @classmethod
    def get_level(cls, identifier: int|Member|User) -> int:
        if isinstance(identifier,int):
            id = identifier
        else:
            id = identifier.id
        args = []
        sql = ""
        sql += "\n"+f"SELECT xp"
        sql += "\n"+f"FROM member"
        sql += "\n"+f"WHERE id = ?"
        args.append(identifier)

        row = cls.select_one(sql,args)

        xp = int(row[0])

        return int(xp//1000)