from discord import Embed, File

from cogs.staff.models.candidate import Candidate as Candidate_md
from cogs.staff.models.staff import Staff as md_Staff
from cogs.staff.models.staff_rank import Staff_Rank
from myBot import MyBot
from utils.embed import Embed as Umbed
from utils.utils import MONTHS_PT_BR

async def setup(bot: MyBot):
    pass

class Embeds():
    @staticmethod
    def Candidate(candidate:Candidate_md) -> tuple[Embed, list[File]]:
        files: list[File] = []
        embed = Umbed(title=f"{candidate.nick} - {candidate.area.name}")
        embed.set_thumbnail(url=candidate.member.avatar.url)
        embed.description = f"{candidate.member.mention} está aplicando para {candidate.area.description.lower()}"
        embed.add_field(name="Idade:",value=f"{candidate.age} anos",inline=False)
        embed.add_field(name="Disponibilidade:",value=f"{candidate.availability}",inline=False)
        embed.add_field(name="Sobre:",value=f"{candidate.info}",inline=False)
        embed.set_footer(text=f"ID: {candidate.member.id}")

        return embed, files

    @staticmethod
    def Staff(staff: md_Staff, rank: Staff_Rank, avatar_url: str = None) -> tuple[Embed, list[File]]:
        files: list[File] = []
        embed = Umbed(title=f"{staff.level.description} - {staff.area.name}")
        if avatar_url:
            embed.set_thumbnail(url=avatar_url)
        embed.description = f"<@{staff.id}> entrou na staff {staff.start_date.day:02d} de {MONTHS_PT_BR[staff.start_date.month]}, {staff.start_date.year}"
        # embed.add_field(name="Area:",value=f"{staff.area.name}",inline=False)
        embed.add_field(name="",value=f"**Rank:** {rank.rank}",inline=False)
        embed.add_field(name="",value=f"**Pontos:** {rank.points}",inline=False)
        embed.add_field(name="",value=f"**Tempo em call:** {rank.time_call_str()}",inline=False)
        embed.add_field(name="",value=f"**Mensagens:** {rank.messages}",inline=False)
        embed.add_field(name="",value=f"**Convites:** {rank.invites}",inline=False)
        embed.add_field(name="",value=f"**Bumps:** {rank.bumps}",inline=False)
        embed.set_footer(text=f"ID: {staff.id}")

        return embed, files

    @staticmethod
    def TOP_5(staffs: list[md_Staff]) -> tuple[Embed, list[File]]:
        files: list[File] = []
        embed = Umbed(title=f"TOP 5 staffs")
        if len(staffs):
            embed.add_field(name=f" # {staffs[0].username}\n Pontos: {staffs[0].points}",value=f" # {staffs[0].username}\n Pontos: {staffs[0].points}",inline=False)
            
        if len(staffs) > 1:
            embed.add_field(name="",value=f" ## {staffs[1].username}\n Pontos: {staffs[1].points}",inline=False)

        if len(staffs) > 2:
            embed.add_field(name="",value=f" ### {staffs[2].username}\n Pontos: {staffs[2].points}",inline=False)

        if len(staffs) > 3:
            embed.add_field(name="",value=f"{staffs[3].username}\n Pontos: {staffs[3].points}",inline=False)

        if len(staffs) > 4:
            embed.add_field(name="",value=f"{staffs[4].username}\n Pontos: {staffs[4].points}",inline=False)

        return embed, files