import datetime

from cogs.staff.models.areas import Area

class Staff():
    def __init__(self,
                 id: int,
                 username: str,
                 area: Area,
                 start_time: int,
                 messages: int,
                 time_call: int,
                 invites: int,
                 bumps: int,
                 points: int,
                 rank: int,
                 ):
        self.id = id
        self.username = username
        self.area = area
        self.__start_time = start_time
        self.messages = messages
        self.time_call = time_call
        self.invites = invites
        self.bumps = bumps
        self.points = points
        self.rank = rank

    @property
    def start_date(self) -> datetime.datetime:
        return datetime.datetime.fromtimestamp(self.__start_time)

    def time_call_str(self) -> str:
        temp = self.time_call
        seconds = temp%60
        temp = (temp-temp%60)//60
        minutes = temp%60
        temp = (temp-temp%60)//60
        hours = temp%24
        temp = (temp -temp%24)//24
        days = temp

        # days, resto = divmod(self.time_call, 60*60*24)
        # hours, resto = divmod(self.time_call, 60*60)
        # minutes, seconds = divmod(self.time_call, 60)

        return f"{days}d {hours}h {minutes}m {seconds}s"
