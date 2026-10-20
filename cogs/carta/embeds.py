
from discord import File, Member
from utils.embed import Embed

from myBot import MyBot
async def setup(bot: MyBot):
    pass

class Embeds():
    @staticmethod
    def Letter(recipient: str, sender: str, message: str) -> tuple[Embed, list[File]]:
        files = []

        letter = ""
        letter += "\n"+f"### De: {sender}"
        letter += "\n"+f"### Para: {recipient}"
        letter += "\n"+f"## {message}"
        embed = Embed(description=letter,color=0xFFB6C1)

        return embed, files