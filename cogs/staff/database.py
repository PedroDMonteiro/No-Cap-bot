import datetime

from cogs.staff.models.areas import Area
from cogs.staff.models.candidate import Candidate
from cogs.staff.models.staff import Staff
from database.general import Database as db
from utils.erros.database import *

from myBot import MyBot
from utils.utils import Period

async def setup(bot: MyBot):
    pass

class Database(db):
    @classmethod
    def Add(cls, staff_id: int, username: str, area: Area) -> Staff:
        try:
            now = int(datetime.datetime.now().timestamp())

            for period in Period:
                args = []
                sql=""
                sql +="\n"+f"INSERT INTO STAFF"
                sql +="\n"+f"(staff_id, username, start_date, area_id,period) VALUES"
                sql +="\n"+f"(?,?,?,?,?)"
                args.append(str(staff_id))
                args.append(username)
                args.append(str(now))
                args.append(area.id)
                args.append(period.value)

                cls.update(sql,args)

            return cls.Get(staff_id=staff_id,period=Period.ALL)
        except Exception as err:
            raise (err)

    @classmethod
    def Get(cls, staff_id: int, period: Period) -> Staff:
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
            sql +="\n"+f"SELECT staff_id"
            sql +="\n"+f",username"
            sql +="\n"+f",area_id"
            sql +="\n"+f",start_date"
            sql +="\n"+f",messages"
            sql +="\n"+f",time_call"
            sql +="\n"+f",invites"
            sql +="\n"+f",bumps"
            sql +="\n"+f",points"
            sql +="\n"+f",rank"
            sql +="\n"+f"FROM {view}"
            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(staff_id))

            row = cls.select_one(sql,args)

            if not row:
                return None

            return Staff(id=int(row[0]),
                         username=row[1],
                         area=Area.get_by_id(int(row[2])),
                         start_time=int(row[3]),
                         messages=int(row[4]),
                         time_call=int(row[5]),
                         invites=int(row[6]),
                         bumps=int(row[7]),
                         points=int(row[8]),
                         rank=int(row[9]),
                         )

        except Exception as err:
            raise (err)

    @classmethod
    def Get_All(cls) -> list[Staff]:
        try:
            args = []
            sql=""
            sql +="\n"+f"SELECT staff_id"
            sql +="\n"+f",username"
            sql +="\n"+f",area_id"
            sql +="\n"+f",start_date"
            sql +="\n"+f",messages"
            sql +="\n"+f",time_call"
            sql +="\n"+f",invites"
            sql +="\n"+f",bumps"
            sql +="\n"+f",points"
            sql +="\n"+f"FROM staff"
            sql +="\n"+f"WHERE period = 0"

            rows = cls.select_all(sql,args)

            return [Staff(id=int(row[0]),
                            username=row[1],
                            area=Area.get_by_id(int(row[2])),
                            start_time=int(row[3]),
                            messages=int(row[4]),
                            time_call=int(row[5]),
                            invites=int(row[6]),
                            bumps=int(row[7]),
                            points=int(row[8]),
                            rank=1,
                            )
                    for row in rows]

        except Exception as err:
            raise (err)

    @classmethod
    def Remove(cls, staff_id: int):
        try:
            args = []
            sql=""
            sql +="\n"+f"DELETE FROM STAFF"
            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(staff_id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Is_Staff(cls, staff_id: int) -> bool:
        try:
            args = []
            sql=""
            sql +="\n"+f"SELECT staff_id"
            sql +="\n"+f"FROM STAFF"
            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(staff_id))

            row = cls.select_one(sql,args)
            return bool(row)
        
        except Exception as err:
            raise (err)
        
    @classmethod
    def Add_Message(cls, staff_id: int, points:bool = False):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET messages = messages + 1"
            if points:
                sql +="\n"+f",points = points + 10"
            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(staff_id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Add_Invite(cls, staff_id: int, points:bool = False):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET invites = invites + 1"
            if points:
                sql +="\n"+f",points = points + 100"
            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(staff_id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Remove_Invite(cls, member_left: int, points:bool = False):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET invites = invites - 1"
            if points:
                sql +="\n"+f",points = points - 100"
            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(member_left))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Add_Bump(cls, staff_id: int, points:bool = False):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET bumps = bumps + 1"
            if points:
                sql +="\n"+f",points = points + 30"
            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(staff_id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)

    @classmethod
    def Add_Time_Call(cls, staff_id: int, time: int, multiplier:bool = 1.0):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET time_call = time_call + ?"
            args.append(time)

            points = int((time*0.02*multiplier)//1)
            sql +="\n"+f",points = points + ?"
            args.append(points)

            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(staff_id))

            cls.update(sql,args)
        except Exception as err:
            raise (err)
        
    @classmethod
    def Reset_by_id(cls, staff_id: int, period: Period):
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET points = 0"
            sql +="\n"+f",messages = 0"
            sql +="\n"+f",time_call = 0"
            sql +="\n"+f",invites = 0"
            sql +="\n"+f",bumps = 0"
            sql +="\n"+f"WHERE staff_id = ?"
            args.append(str(staff_id))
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
            sql +="\n"+f"UPDATE STAFF"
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
    def Get_TOP_5(cls, period: Period):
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
            sql +="\n"+f"SELECT staff_id"
            sql +="\n"+f",username"
            sql +="\n"+f",area_id"
            sql +="\n"+f",start_date"
            sql +="\n"+f",messages"
            sql +="\n"+f",time_call"
            sql +="\n"+f",invites"
            sql +="\n"+f",bumps"
            sql +="\n"+f",points"
            sql +="\n"+f",rank"
            sql +="\n"+f"FROM {view}"
            sql +="\n"+f"ORDER BY rank"
            sql +="\n"+f"LIMIT 5"

            rows = cls.select_all(sql,args)


            return [Staff(id=int(row[0]),
                         username=row[1],
                         area=Area.get_by_id(int(row[2])),
                         start_time=int(row[3]),
                         messages=int(row[4]),
                         time_call=int(row[5]),
                         invites=int(row[6]),
                         bumps=int(row[7]),
                         points=int(row[8]),
                         rank=int(row[9]),
                         ) for row in rows]

        except Exception as err:
            raise (err)


    @classmethod
    def Fix(cls, staff: Staff) -> None:
        try:
            args = []
            sql=""
            sql +="\n"+f"UPDATE STAFF"
            sql +="\n"+f"SET start_date = ?"
            args.append(str(int(staff.start_date.timestamp()//1)))
            sql +="\n"+f"WHERE staff_id  = ?"
            args.append(str(staff.id))

            cls.update(sql,args)
                
        except Exception as err:
            raise (err)

    @classmethod
    def Add_Form(cls, candidate: Candidate, msg_id: int) -> None:
        try:
            args = []
            sql=""
            sql +="\n"+f"INSERT INTO FORM_STAFF"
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
            args.append(candidate.member.nick)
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
        sql +="\n"+f"FROM FORM_STAFF"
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
        sql +="\n"+f"FROM FORM_STAFF"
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
    def Aprove_Form(cls, msg_id: int) -> Staff:
        candidate = cls.Get_Form(msg_id)
        if candidate is None:
            raise("Form not found")
        
        cls.Add(staff_id=candidate.member,username=candidate.nick,area=candidate.area)
        cls.Deny_Form(msg_id=msg_id)
        
        return cls.Get(staff_id=candidate.member,period=Period.ALL)

    @classmethod
    def Deny_Form(cls, msg_id: int):
        try:
            args = []
            sql=""
            sql +="\n"+f"DELETE FROM FORM_STAFF"
            sql +="\n"+f"WHERE msg_id  = ?"
            args.append(str(msg_id))

            cls.update(sql,args)

        except Exception as err:
            raise (err)