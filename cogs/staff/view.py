import asyncio
import datetime

from discord import AllowedMentions, ButtonStyle, Interaction, MediaGalleryItem, Member, SelectOption
from discord.ui import ActionRow, Button, Container, LayoutView, MediaGallery, Select, TextDisplay, View

from cogs.staff.database import Database
from cogs.staff.embeds import Embeds
from cogs.staff.models.candidate import Candidate
from myBot import MyBot

from cogs.staff.modals import Staff_Form_Modal
from cogs.staff.models.areas import Area, Areas
from cogs.staff.models.staff import Staff as md_Staff

from utils.utils import STAFF_LEVELS, Period

from utils.view import Aprovar_Recusar_Adm_Buttons, My_Button, View as MyView

STAFF_APROVE_FORM_CHANNEL = 972557756873707580
STAFF_CHANNEL = 859442273157644305

async def setup(bot: MyBot):
    pass

class Aprove_Deny_Staff(Aprovar_Recusar_Adm_Buttons):
    def __init__(self):
        super().__init__(timeout=None)

    async def update_message(self, interaction):
        await super().update_message(interaction)
        if self.confirmed:
            staff = Database.Aprove_Form(msg_id=interaction.message.id,
                                         moderator=interaction.user.id)

            bot: MyBot = interaction.client
            guild = await interaction.client.fetch_guild(bot.guild_id)

            staff_role = guild.get_role(STAFF_LEVELS.SUPORT.value.role_id)
            area_role = guild.get_role(staff.area.role_id)
            
            member = await guild.fetch_member(staff.id)
            if member is None:
                Database.Remove(staff.id)
                return
            await member.add_roles(staff_role)
            await member.add_roles(area_role)
            
            channel = await guild.fetch_channel(STAFF_CHANNEL)
            await interaction.followup.send(f"<@{staff.id}> aprovado por {interaction.user.mention}")
            await channel.send(f"<@{staff.id}> Bem vindo(a) a staff")
        else:
            form = Database.Get_Form(interaction.message.id)
            Database.Deny_Form(msg_id=interaction.message.id,
                               moderator=interaction.user.id)
            await interaction.followup.send(f"<@{form.member}> recusado por {interaction.user.mention}")

class Candidate_Areas_Select(Select):
    def __init__(self,):
        options = [SelectOption(label=area.value.name,
                                description=area.value.description,
                                value=area.value.id)
                                    for area in Areas if area.value.vacancy]
        
        super().__init__(placeholder="Qual area gostaria de entrar?",
                         options = options,
                         custom_id="areas_select",)

    async def callback(self, interaction: Interaction) -> None:
        area = Area.get_by_id(int(self.values[0]))
        modal = Staff_Form_Modal(area=area)
        await interaction.response.send_modal(modal)

        try:
            submited = await asyncio.wait_for(
                asyncio.shield(modal.submited),
                timeout=120
            )
        except asyncio.TimeoutError:
            return

        if submited:
            candidate = Candidate(member=interaction.user,
                                  time=int(datetime.datetime.now().timestamp()),
                                  nick=modal.nick.value,
                                  age=int(modal.age.value),
                                  info=modal.info.value,
                                  availability=modal.availability.value,
                                  area=modal.area)

            embed, _ = Embeds.Candidate(candidate=candidate)

            channel = interaction.client.get_guild(interaction.client.guild_id).get_channel(STAFF_APROVE_FORM_CHANNEL)
            message = await channel.send(embed=embed,view=Aprove_Deny_Staff())

            Database.Add_Form(candidate=candidate,msg_id=message.id)

            await interaction.followup.send("Formulario enviado, vamos analizar.\nAguarde resposta", ephemeral=True)

class Candidate_Areas_View(View):
    def __init__(self):
        super().__init__()
        self.add_item(Candidate_Areas_Select())

class Add_Staff_Areas_Select(Select):
    def __init__(self,new_staff:Member):
        options = [SelectOption(label=area.value.name,
                                description=area.value.description,
                                value=area.value.id)
                                    for area in Areas]

        super().__init__(placeholder=f"Em qual area {new_staff.name} irá entrar?",
                         options = options,
                         custom_id="areas_select",)
        self.area = None

    async def callback(self, interaction: Interaction) -> None:
        self.area = Area.get_by_id(int(self.values[0]))
        await interaction.response.defer()
        self.view.stop()

class Add_Staff_Areas_View(View):
    def __init__(self, new_staff:Member):
        super().__init__(timeout=20)
        self.select = Add_Staff_Areas_Select(new_staff)
        self.add_item(self.select)

class Button_Form(Button):
    def __init__(self):
        super().__init__(
            label="Se inscreva",
            style=ButtonStyle.blurple,
            custom_id="form",
        )

    async def callback(self, interaction: Interaction):
        staff = Database.Get(id=interaction.user.id)
        if staff:
            await interaction.response.send_message("Você já é staff.\n Se quiser mudar de área fale com algum superior.",ephemeral=True)
            return
        
        if Database.Has_Pending_Form(interaction.user.id):
            await interaction.response.send_message("Você tem uma inscrição em análise, aguarde a resposta.",ephemeral=True)
            return

        await interaction.response.send_message("Selecione qual área quer entrar:",
                                                view=Candidate_Areas_View(),
                                                ephemeral=True)

class Staff_Form_Msg(LayoutView):
    def __init__(self):
        super().__init__(timeout=None)
        container = Container()
        container.add_item(TextDisplay("# <:nocap:1382449148003094769> Staff NO CAP <:nocap:1382449148003094769>"))
        container.add_item(TextDisplay("### Vagas Abertas"))

        container.add_item(TextDisplay("## Gostou do servidor e quer fazer uma diferença?"))

        container.add_item(TextDisplay("### Requisitos:"))
        container.add_item(TextDisplay("- Saber se expressar\n- Ser criativo e proativo\n- Ter conhecimento do Português Básico\n- Ter maturidade\n- Saber aceitar críticas construtivas\n"))

        container.add_item(TextDisplay("## Clique abaixo para fazer seu formulário da staff"))

        buttons = ActionRow()
        buttons.add_item(Button_Form())
        container.add_item(buttons)

        container.add_item(TextDisplay("-# Não seja inconveniente, espere ser chamado."))

        self.add_item(container)

class Staff_TOP_5_Container(Container):
    def __init__(self, staffs: list[md_Staff]):
        super().__init__()

        self.add_item(TextDisplay(f"# ・TOP 5 staffs・"))

        self.first = TextDisplay(f"<a:gold_medal:1033905676747030569> <@{staffs[0].id}>\n-# Pontos: {staffs[0].points}")
        self.add_item(self.first)

        self.second =TextDisplay(f"<a:silver_medal:1033906681786150962> <@{staffs[1].id}>\n-# Pontos: {staffs[1].points}")
        self.add_item(self.second)

        self.third = TextDisplay(f"<a:bronze_medal:1038155615735914616> <@{staffs[2].id}>\n-# Pontos: {staffs[2].points}")
        self.add_item(self.third)
        
        self.fourth = TextDisplay(f"<:four:1552728846745210910> <@{staffs[3].id}>\n-# Pontos: {staffs[3].points}")
        self.add_item(self.fourth)

        self.fifth = (TextDisplay(f"<:five:1552728906778411118> <@{staffs[4].id}>\n-# Pontos: {staffs[4].points}"))
        self.add_item(self.fifth)

    def update(self, staffs: list[md_Staff]):
        self.first.content = f"<a:gold_medal:1033905676747030569> <@{staffs[0].id}>\n-# Pontos: {staffs[0].points}"

        self.second.content = f"<a:silver_medal:1033906681786150962> <@{staffs[1].id}>\n-# Pontos: {staffs[1].points}"

        self.third.content = f"<a:bronze_medal:1038155615735914616> <@{staffs[2].id}>\n-# Pontos: {staffs[2].points}"
        
        self.fourth.content = f"<:four:1552728846745210910> <@{staffs[3].id}>\n-# Pontos: {staffs[3].points}"

        self.fifth.content = f"<:five:1552728906778411118> <@{staffs[4].id}>\n-# Pontos: {staffs[4].points}"


class Rank_Staff_Button(Button):
    def __init__(self, label:str, period: Period):
        super().__init__(label=label,
                         style=ButtonStyle.blurple)
        self.period = period

    async def callback(self, interaction: Interaction):
        self.view.reset_buttons()
        self.style = ButtonStyle.green
        
        staffs_top_5 = Database.Get_TOP_5(self.period)
        self.view.container_staffs.update(staffs_top_5)

        await interaction.response.edit_message(
            view=self.view,allowed_mentions=AllowedMentions.none()
        )

class Staff_TOP_5(LayoutView):
    def __init__(self, period: Period = Period.WEEK, with_buttons: bool = True):
        super().__init__(timeout=20)
        staffs_top_5 = Database.Get_TOP_5(period)
        self.container_staffs = Staff_TOP_5_Container(staffs=staffs_top_5)
        self.add_item(self.container_staffs)

        if with_buttons:
            self.periods = ActionRow()
            week = Rank_Staff_Button(label="Semanal",period=Period.WEEK)
            month = Rank_Staff_Button(label="Mensal",period=Period.MONTH)
            all = Rank_Staff_Button(label="All time",period=Period.ALL)

            if period == Period.WEEK:
                week.style = ButtonStyle.green
            if period == Period.MONTH:
                month.style = ButtonStyle.green
            if period == Period.ALL:
                all.style = ButtonStyle.green

            self.periods.add_item(week)
            self.periods.add_item(month)
            self.periods.add_item(all)
            self.add_item(self.periods)

    def reset_buttons(self):
        for b in self.periods.children:
            b.style = ButtonStyle.blurple

class Staff_Period_View(My_Button):
    def __init__(self, author_id: int, staff_id: int, staff_avatar_url: str = None):
        super().__init__(can_interact=[author_id])
        self.staff_id = staff_id
        self.staff_avatar_url = staff_avatar_url

        week = Button(label="Semanal",
                        style= ButtonStyle.green,
                        custom_id=f"btn_week",
                        )
        week.callback = self.week_callback
        self.add_item(week)

        month = Button(label="Mensal",
                        style= ButtonStyle.blurple,
                        custom_id=f"btn_month",
                        )
        month.callback = self.month_callback
        self.add_item(month)

        all = Button(label="Todo tempo",
                            style= ButtonStyle.blurple,
                            custom_id=f"btn_all",
                            )
        all.callback = self.all_callback
        self.add_item(all)

    async def week_callback(self, interaction: Interaction):
        self.period = Period.WEEK
        await self.send_check_letter(interaction=interaction)

    async def month_callback(self, interaction: Interaction):
        self.period = Period.MONTH
        await self.send_check_letter(interaction=interaction)

    async def all_callback(self, interaction: Interaction):
        self.period = Period.ALL
        await self.send_check_letter(interaction=interaction)

    def update_buttons(self):
        buttons = [child for child in self.children if type(child) == Button]
        for button in buttons:
            button.style = ButtonStyle.blurple

        match self.period:
            case Period.WEEK:
                active_id = "btn_week"
            case Period.MONTH:
                active_id = "btn_month"
            case Period.ALL:
                active_id = "btn_all"

        active_button = [b for b in buttons if b.custom_id == active_id]
        active_button[0].style = ButtonStyle.green

    async def send_check_letter(self, interaction: Interaction):
        self.update_buttons()
        staff = Database.Get(id=self.staff_id)
        rank = Database.Get_Rank(id=self.staff_id,period=self.period)
        embed, files = Embeds.Staff(staff=staff,rank=rank,avatar_url=self.staff_avatar_url)
        await interaction.response.edit_message(embed=embed,
                                                attachments=files,
                                                view=self)
