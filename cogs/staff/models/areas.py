from enum import Enum

class Area():
    def __init__(self, id: int, name: str, role_id: int, description: str,vacancy: bool):
        self.id = id
        self.name = name
        self.role_id = role_id
        self.description = description
        self.vacancy = vacancy

    @staticmethod
    def get_by_id(id: int)-> "Area":
        for area in Areas:
            if area.value.id == id:
                return area.value

    @staticmethod
    def get_by_name(name: str) -> "Area":
        for area in Areas:
            if area.value.name.lower() == name.lower():
                return area.value

    
class Areas(Enum):
    CALL = Area(id=1,name="Linguarudos",role_id=944313088151261246,description="Staff responsável por calls",vacancy=False)
    CHAT = Area(id=2,name="Mensageiros",role_id=944312013511876649,description="Staff responsável por chats",vacancy=True)
    DIV = Area(id=3,name="Telemarketing",role_id=950236042080956417,description="Staff responsável por divulgação",vacancy=True)
    EVENT = Area(id=4,name="Festeiros",role_id=944312618175307786,description="Staff responsável por eventos",vacancy=True)