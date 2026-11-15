import datetime

from discord import Member

from cogs.staff.models.areas import Area
from cogs.staff.models.candidate import Candidate
from cogs.staff.models.staff import Staff
from cogs.staff.models.staff_rank import Staff_Rank
from database.general import Database as db
from utils.erros.database import *

from myBot import MyBot
from utils.utils import STAFF_LEVELS, Period

def get_view(period:Period):
    match period:
        case Period.WEEK:
            return "staff_week"
        case Period.MONTH:
            return "staff_month"
        case _:
            return "staff_all"

async def setup(bot: MyBot):
    pass

class Database(db):
    @classmethod
    def Add(cls, new_staff: Member, area: Area) -> Staff:
        try:
            now = int(datetime.datetime.now().timestamp())

            args = []
            sql=""
            sql +="\n"+f"INSERT INTO STAFF"
            sql +="\n"+f"(id, username, start_date, area_id) VALUES"
            sql +="\n"+f"(?,?,?,?)"
            args.append(str(new_staff.id))
            args.append(new_staff.name)
            args.append(str(now))
            args.append(area.id)

            cls.update(sql,args)

            for period in Period:
                args = []
                sql=""
                sql +="\n"+f"INSERT INTO STAFF_RANK"
                sql +="\n"+f"(id, period) VALUES"
                sql +="\n"+f"(?,?)"
                args.append(str(new_staff.id))
                args.append(period.value)
    
                cls.update(sql,args)
            return cls.Get(id=new_staff.id)
        except Exception as err:
            raise (err)

    @classmethod
    def Add_From_Form(cls, new_staff_id: int, new_staff_username: str, area: Area) -> Staff:
        try:
            now = int(datetime.datetime.now().timestamp())

            args = []
            sql=""
            sql +="\n"+f"INSERT INTO STAFF"
            sql +="\n"+f"(id, username, start_date, area_id) VALUES"
            sql +="\n"+f"(?,?,?,?)"
            args.append(str(new_staff_id))
            args.append(new_staff_username)
            args.append(str(now))
            args.append(area.id)

            cls.update(sql,args)

            for period in Period:
                args = []
                sql=""
                sql +="\n"+f"INSERT INTO STAFF_RANK"
                sql +="\n"+f"(id, period) VALUES"
                sql +="\n"+f"(?,?)"
                args.append(str(new_staff_id))
                args.append(period.value)

                cls.update(sql,args)
            return cls.Get(id=new_staff_id)
        except Exception as err:
            raise (err)

    @classmethod
    def Get(cls, id: int) -> Staff:
        try:
            args = []
            sql=""
            sql +="\n"+f"SELECT id"
            sql +="\n"+f",username"
            sql +="\n"+f",level"
            sql +="\n"+f",area_id"
            sql +="\n"+f",start_date"
            sql +="\n"+f"FROM staff"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))

            row = cls.select_one(sql,args)

            if not row:
                return None

            return Staff(id=int(row[0]),
                         username=row[1],
                         level=STAFF_LEVELS.get_by_level(int(row[2])),
                         area=Area.get_by_id(int(row[3])),
                         start_time=int(row[4]),
                         )

        except Exception as err:
            raise (err)

    @classmethod
    def Get_Rank(cls, id: int, period: Period) -> Staff_Rank:
        view = get_view(period)

        try:
            args = []
            sql=""
            sql +="\n"+f"SELECT id"
            sql +="\n"+f",messages"
            sql +="\n"+f",time_call"
            sql +="\n"+f",invites"
            sql +="\n"+f",bumps"
            sql +="\n"+f",points"
            sql +="\n"+f",rank"
            sql +="\n"+f"FROM {view}"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))

            row = cls.select_one(sql,args)

            if not row:
                return None

            return Staff_Rank(id=int(row[0]),
                              messages=int(row[1]),
                              time_call=int(row[2]),
                              invites=int(row[3]),
                              bumps=int(row[4]),
                              points=int(row[5]),
                              rank=int(row[6]),
                              )

        except Exception as err:
            raise (err)

    @classmethod
    def Get_All(cls) -> list[Staff]:
        '''
        Get every staff to expensive, preference not to use
        '''
        try:
            args = []
            sql=""
            sql +="\n"+f"SELECT id"
            sql +="\n"+f",username"
            sql +="\n"+f",level"
            sql +="\n"+f",area_id"
            sql +="\n"+f",start_date"
            sql +="\n"+f"FROM staff"
            sql +="\n"+f"WHERE period = 0"

            rows = cls.select_all(sql,args)

            return [Staff(id=int(row[0]),
                            username=row[1],
                            level=STAFF_LEVELS.get_by_level(int(row[2])),
                            area=Area.get_by_id(int(row[3])),
                            start_time=int(row[4]),
                            )
                    for row in rows]

        except Exception as err:
            raise (err)

    @classmethod
    def Remove(cls, id: int):
        try:
            args = []
            sql=""
            sql +="\n"+f"DELETE FROM STAFF"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Is_Staff(cls, id: int) -> bool:
        try:
            args = []
            sql=""
            sql +="\n"+f"SELECT id"
            sql +="\n"+f"FROM STAFF"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))

            row = cls.select_one(sql,args)
            return bool(row)
        
        except Exception as err:
            raise (err)
        
    @classmethod
    def Add_Message(cls, id: int, points:bool = False):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF_RANK"
            sql +="\n"+f"SET messages = messages + 1"
            if points:
                sql +="\n"+f",points = points + 10"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Add_Invite(cls, id: int, points:bool = False):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF_RANK"
            sql +="\n"+f"SET invites = invites + 1"
            if points:
                sql +="\n"+f",points = points + 100"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Remove_Invite(cls, member_left: int, points:bool = False):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF_RANK"
            sql +="\n"+f"SET invites = invites - 1"
            if points:
                sql +="\n"+f",points = points - 100"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(member_left))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Add_Bump(cls, id: int, points:bool = False):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF_RANK"
            sql +="\n"+f"SET bumps = bumps + 1"
            if points:
                sql +="\n"+f",points = points + 30"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Add_Time_Call(cls, id: int, time: int, multiplier:bool = 1.0):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF_RANK"
            sql +="\n"+f"SET time_call = time_call + ?"
            args.append(time)

            points = int((time*0.02*multiplier)//1)
            sql +="\n"+f",points = points + ?"
            args.append(points)

            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)
        
    @classmethod
    def Reset_by_id(cls, id: int, period: Period):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF_RANK"
            sql +="\n"+f"SET points = 0"
            sql +="\n"+f",messages = 0"
            sql +="\n"+f",time_call = 0"
            sql +="\n"+f",invites = 0"
            sql +="\n"+f",bumps = 0"
            sql +="\n"+f"WHERE id = ?"
            args.append(str(id))
            sql +="\n"+f"AND period = ?"
            args.append(period.value)

            cls.update(sql,args)
        except Exception as err:
            raise (err)
        
    @classmethod
    def Reset_All(cls, period: Period):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF_RANK"
            sql +="\n"+f"SET points = 0"
            sql +="\n"+f",messages = 0"
            sql +="\n"+f",time_call = 0"
            sql +="\n"+f",invites = 0"
            sql +="\n"+f",bumps = 0"
            sql +="\n"+f"WHERE period = ?"
            args.append(period.value)

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Get_TOP_5(cls, period: Period) -> list[Staff_Rank]:
        '''
        Return top 5 staffs order by rank
        0 first
        1 second
        ...
        '''

        match period:
            case Period.WEEK:
                view = "staff_week"
            case Period.MONTH:
                view = "staff_month"
            case _:
                view = "staff_all"
        try:
            args = []
            sql=""
            sql +="\n"+f"SELECT id"
            sql +="\n"+f",messages"
            sql +="\n"+f",time_call"
            sql +="\n"+f",invites"
            sql +="\n"+f",bumps"
            sql +="\n"+f",points"
            sql +="\n"+f",rank"
            sql +="\n"+f"FROM {view} v"
            sql +="\n"+f"ORDER BY rank"
            sql +="\n"+f"LIMIT 5"

            rows = cls.select_all(sql,args)

            return [Staff_Rank(id=int(row[0]),
                               messages=int(row[1]),
                               time_call=int(row[2]),
                               invites=int(row[3]),
                               bumps=int(row[4]),
                               points=int(row[5]),
                               rank=int(row[6]),
                         ) for row in rows]

        except Exception as err:
            raise (err)

    @classmethod
    def Add_Form(cls, candidate: Candidate, msg_id: int) -> None:
        try:
            args = []
            sql=""
            sql +="\n"+f"INSERT INTO STAFF_FORM"
            sql +="\n"+f"(candidate_id"
            sql +="\n"+f",time"
            sql +="\n"+f",username"
            sql +="\n"+f",age"
            sql +="\n"+f",area_id"
            sql +="\n"+f",info"
            sql +="\n"+f",availability"
            sql +="\n"+f",msg_id"
            sql +="\n"+f") VALUES"
            sql +="\n"+f"(?,?,?,?,?,?,?,?)"
            args.append(str(candidate.member.id))
            args.append(str(candidate.time))
            args.append(candidate.member.name)
            args.append(candidate.age)
            args.append(candidate.area.id)
            args.append(candidate.info)
            args.append(candidate.availability)
            args.append(str(msg_id))

            cls.update(sql,args)

        except Exception as err:
            raise (err)

    @classmethod
    def Get_Form(cls, msg_id: int) -> Candidate:
        args = []
        sql=""
        sql +="\n"+f"SELECT "
        sql +="\n"+f"candidate_id"
        sql +="\n"+f",time"
        sql +="\n"+f",username"
        sql +="\n"+f",age"
        sql +="\n"+f",area_id"
        sql +="\n"+f",info"
        sql +="\n"+f",availability"
        sql +="\n"+f"FROM STAFF_FORM"
        sql +="\n"+f"WHERE msg_id = ?"
        args.append(msg_id)

        row = cls.select_one(sql,args)
        
        if not row:
            return None

        return Candidate(member=int(row[0]),
                         time=int(row[1]),
                         nick=row[2],
                         age=int(row[3]),
                         area=Area.get_by_id(int(row[4])),
                         info=row[5],
                         availability=row[6],
                         )

    @classmethod
    def Has_Pending_Form(cls, member_id: int) -> bool:
        args = []
        sql=""
        sql +="\n"+f"SELECT "
        sql +="\n"+f"candidate_id"
        sql +="\n"+f"FROM STAFF_FORM"
        sql +="\n"+f"WHERE candidate_id = ?"
        sql +="\n"+f"AND status is NULL"
        args.append(str(member_id))

        row = cls.select_one(sql,args)

        return bool(row)

    @classmethod
    def Get_Form_by_member_id(cls, member_id: int) -> Candidate:
        args = []
        sql=""
        sql +="\n"+f"SELECT "
        sql +="\n"+f"candidate_id"
        sql +="\n"+f",time"
        sql +="\n"+f",username"
        sql +="\n"+f",age"
        sql +="\n"+f",area_id"
        sql +="\n"+f",info"
        sql +="\n"+f",availability"
        sql +="\n"+f"FROM STAFF_FORM"
        sql +="\n"+f"WHERE candidate_id = ?"
        args.append(member_id)

        row = cls.select_one(sql,args)
        
        if not row:
            return None

        return Candidate(member=int(row[0]),
                         time=int(row[1]),
                         nick=row[2],
                         age=int(row[3]),
                         area=Area.get_by_id(int(row[4])),
                         info=row[5],
                         availability=row[6],
                         )

    @classmethod
    def Aprove_Form(cls, msg_id: int, moderator: int) -> Staff:
        candidate = cls.Get_Form(msg_id)
        if candidate is None:
            raise("Form not found")
        
        cls.Add_From_Form(new_staff_id=candidate.member,
                          new_staff_username=candidate.nick,
                          area=candidate.area)

        args = []
        sql=""
        sql +="\n"+f"UPDATE STAFF_FORM"
        sql +="\n"+f"SET status = 1"
        sql +="\n"+f",moderator = ?"
        args.append(str(moderator))
        sql +="\n"+f"WHERE msg_id  = ?"
        args.append(str(msg_id))

        cls.update(sql,args)
        
        return cls.Get(id=candidate.member)

    @classmethod
    def Deny_Form(cls, msg_id: int, moderator: int):
        args = []
        sql=""
        sql +="\n"+f"UPDATE STAFF_FORM"
        sql +="\n"+f"SET status = 0"
        sql +="\n"+f",moderator = ?"
        args.append(str(moderator))
        sql +="\n"+f"WHERE msg_id  = ?"
        args.append(str(msg_id))

        cls.update(sql,args)

    @classmethod
    def Staff_of_the(cls, period: Period) -> Staff:
        try:
            table = get_view(period)
            args = []
            sql =""
            sql +="\n"+f"SELECT s.id from staff s"
            sql +="\n"+f"JOIN {table} v on v.id=s.id "
            sql +="\n"+f"WHERE level > 2"
            sql +="\n"+f"ORDER BY v.rank"
            sql +="\n"+f"LIMIT 1"

            row = cls.select_one(sql,args)
            if row is None:
                raise("Sem staff válidos para premiação")

            id = int(row[0])
            return cls.Get(id=id)
        except Exception as err:
            raise (err)

    @classmethod
    def Promote(cls, id: int) -> Staff:
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET level = GREATEST(1,level - 1)"
            sql +="\n"+f"WHERE id  = %s"
            args.append(str(id))

            cls.update(sql,args)

            return cls.Get(id)
        except Exception as err:
            raise (err)

    @classmethod
    def Demote(cls, id: int) -> Staff:
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET level = LEAST(7,level + 1)"
            sql +="\n"+f"WHERE id  = ?"
            args.append(str(id))

            cls.update(sql,args)

            return cls.Get(id)
        except Exception as err:
            raise (err)

    @classmethod
    def Fire(cls, id: int):
        try:
            args = []
            sql=""
            sql +="\n"+f"DELETE FROM STAFF_RANK"
            sql +="\n"+f"WHERE id  = ?"
            args.append(str(id))

            cls.update(sql,args)

            args = []
            sql=""
            sql +="\n"+f"DELETE FROM STAFF"
            sql +="\n"+f"WHERE id  = ?"
            args.append(str(id))

            cls.update(sql,args)

        except Exception as err:
            raise (err)