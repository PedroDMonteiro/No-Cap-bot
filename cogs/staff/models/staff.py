import datetime

from cogs.staff.models.areas import Area
from cogs.staff.models.staff_rank import Staff_Rank
from utils.utils import Staff_Level

class Staff():
    def __init__(self,
                 id: int,
                 username: str,
                 level: Staff_Level,
                 area: Area,
                 start_time: int,
                 ranks: list[Staff_Rank] =[],
                 ):
        self.id = id
        self.username = username
        self.level = level
        self.area = area
        self.__start_time = start_time
        self.ranks = ranks

    @property
    def start_date(self) -> datetime.datetime:
        return datetime.datetime.fromtimestamp(self.__start_time)
