from discord import Member

from cogs.staff.models.areas import Area

class Candidate:
    def __init__(
            self,
            member: Member | int,
            time: int,
            nick:str,
            age: int,
            info: str,
            availability: str,
            area: Area,
            ):
        self.member = member
        self.time = time
        self.nick = nick
        self.age = age
        self.info = info
        self.availability = availability
        self.area = area