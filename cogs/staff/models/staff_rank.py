import datetime

from cogs.staff.models.areas import Area

class Staff_Rank():
    def __init__(self,
                 id: int,
                 messages: int,
                 time_call: int,
                 invites: int,
                 bumps: int,
                 points: int,
                 rank: int,
                 ):
        self.id = id
        self.messages = messages
        self.time_call = time_call
        self.invites = invites
        self.bumps = bumps
        self.points = points
        self.rank = rank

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
