from enum import Enum
from io import BytesIO
from discord import File, Member
import requests
import aiohttp

class Period(Enum):
    ALL = 0
    WEEK = 1
    MONTH = 2

MONTHS_PT_BR ={
    1 : "Janeiro",
    2 : "Fevereiro",
    3 : "Março",
    4 : "Abril",
    5 : "Maio",
    6 : "Junho",
    7 : "Julho",
    8 : "Agosto",
    9 : "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro",
}

class Staff_Level():
    def __init__(self, role_id: int, level:int, description: str):
        self.role_id = role_id
        self.value = level
        self.description = description

class STAFF_LEVELS(Enum):
    CROWN = Staff_Level(level=1,role_id=868847569336426546,description="Supremos")
    LORDE = Staff_Level(level=2,role_id=861808601421185034,description="Lordes")
    ADM = Staff_Level(level=3,role_id=867875024193978368,description="Administrador")
    SUP = Staff_Level(level=4,role_id=1407862556755755151,description="Supervisor")
    MOD = Staff_Level(level=5,role_id=867823109247205376,description="Moderador")
    STAFF = Staff_Level(level=6,role_id=865415575902355487,description="Staff")
    SUPORT = Staff_Level(level=7,role_id=945038105432424449,description="Em Treinamento")

    def get_by_level(level: int) -> Staff_Level:
        for role in STAFF_LEVELS:
            if role.value.value == level:
                return role.value

class Utils:
    async def get_file_from_url(url: str,name: str)-> File:
        async with aiohttp.ClientSession().get(url) as response:
            buffer = BytesIO(response.content)
            return File(fp=buffer,filename=name)

    async def save_url(url: str, path: str) -> bool:
        async with aiohttp.ClientSession().get(url) as response:
            buffer = BytesIO(response.content)
            with open(path, "wb") as binary_file:
                binary_file.write(buffer.getvalue())

    def is_iterable(obj: any) -> bool:
        try:
            iter(obj)
            return True
        except Exception as err:
            return False
    
    # return Ah Bm Cs
    def format_seconds(seconds: int) -> str:
        hours = int((seconds - seconds%3600)/3600)
        minutes = int((seconds%3600 - seconds%60)/60)
        seconds = seconds%60

        t = ""
        if hours:
            t += f"{hours:02}h "
            
        if minutes or hours:
            t += f"{minutes:02}m "
            
        t += f"{seconds:02}s"
        
        return t

    def emoji_url(id:int, animated: bool = False) -> str:
        """:class:`str`:Returns emoji url based on its id
        """
        url = f"https://cdn.discordapp.com/emojis/{id}.webp"
        if animated:
            url += "?animated=true"

        return url
    
    def get_server_nick(member: Member) -> str:
        return "oi"