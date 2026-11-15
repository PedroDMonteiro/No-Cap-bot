
from discord.ext.commands.context import Context

from discord import AllowedMentions, File, Guild, Member, Message, TextChannel, User

from cogs.staff.embeds import Embeds
from cogs.staff.database import Database
from cogs.staff.models.areas import Areas
from cogs.staff.models.staff import Staff
from cogs.staff.view import Add_Staff_Areas_View, Staff_Form_Msg, Staff_Period_View, Staff_TOP_5

from myBot import MyBot
from utils.utils import STAFF_LEVELS, Period, Staff_Level
from utils.view import Confirmar_Cancelar, Confirmar_Cancelar_Buttons


async def setup(bot: MyBot):
    ...

class Responses():
    CHAT_GERAL = 866894423164846110
    STAFF_CHANNEL = 859442273157644305
    CALL_CATEGORY = 859442274698264586
    STAFF_FORM_CHANNEL = 862204731896365086
    AVISOS_CHANNEL = 859442272629293058
    TEST_CHANNEL = 1544171745056002139
    STAFF_ROLE = 865415575902355487
    WEEK_STAFF_ROLE = 1553101750200700938

    def __init__(self, bot):
        self.bot = bot

    @staticmethod
    async def Staff(context: Context, member_staff: User|Member|int):
        id = member_staff
        if not isinstance(member_staff,int):
            avatar_url = member_staff.avatar.url
            id = member_staff.id

        staff = Database.Get(id=id)
        if staff is None:
            await context.reply(f"{member_staff} não é staff")
            return
        rank = Database.Get_Rank(id=id,period=Period.WEEK)

        embed, files = Embeds.Staff(staff=staff,rank=rank,avatar_url=member_staff.avatar.url)
        view = Staff_Period_View(author_id=context.author.id,staff_id=staff.id,staff_avatar_url=avatar_url)
        view.message = await context.reply(embed=embed,view=view,files=files,mention_author=False)

    @classmethod
    async def Add_Staff(cls, context: Context, new_staff: Member):
        staff = Database.Get(new_staff.id)
        if staff:
            await context.reply(f"{new_staff.mention} já é staff",
                               allowed_mentions=AllowedMentions.none())
            return

        view = Add_Staff_Areas_View(new_staff)
        await context.send(f"Em qual área {new_staff.mention} irá entrar?",view=view)

        await view.wait()
        area = view.select.area
        if area is None:
            return
        
        staff = Database.Add(new_staff=new_staff,
                             area=area)

        # await context.send(f"{new_staff.mention} bem vindo a staff")
        bot: MyBot = context.bot
        guild = await bot.fetch_guild(bot.guild_id)

        staff_role = guild.get_role(STAFF_LEVELS.SUPORT.value.role_id)
        area_role = guild.get_role(staff.area.role_id)
        
        member = await guild.fetch_member(staff.id)
        if member is None:
            Database.Remove(staff.id)
            return
        await member.add_roles(staff_role)
        await member.add_roles(area_role)
        
        channel = await guild.fetch_channel(cls.STAFF_CHANNEL)
        await channel.send(f"<@{staff.id}> Bem vindo(a) a staff")

    @staticmethod
    async def Send_msg_form(context: Context):
        await context.send(view=Staff_Form_Msg())

    @staticmethod
    async def Add_Message(staff: Member,points:bool=False):
        Database.Add_Message(id=staff.id,points=points)

    @staticmethod
    async def Add_Time_Call(staff: Member, time: int, multiplier:float = 1.0):
        Database.Add_Time_Call(id=staff.id,time=time,multiplier=multiplier)

    @staticmethod
    async def Add_Bump(staff: Member):
        Database.Add_Bump(id=staff.id,points=True)

    @staticmethod
    async def Add_Invite(staff: Member, points:bool = False):
        Database.Add_Invite(id=staff.id,points=points)

    @staticmethod
    async def Remove_Invite(member_left: int, points:bool = False):
        Database.Remove_Invite(member_left=member_left,points=points)
        ...
        # invite = Database_Invite.get_invite(member_left)
        # if invite.time < 5:
        #     Database.Remove_Invite(staff_id=staff.id)

    @staticmethod
    async def Rank(context: Context):
        view = Staff_TOP_5()
        await context.send(view=view,allowed_mentions=AllowedMentions.none())

    async def Reset_Staff_Week(self,debug=False):
        bot: MyBot = self.bot
        guild = bot.get_guild(bot.guild_id)

        role = guild.get_role(self.__class__.WEEK_STAFF_ROLE)
        for member in role.members:
            await member.remove_roles(role)

        staff_week = Database.Staff_of_the(Period.WEEK)
        
        member_staff = await guild.fetch_member(staff_week.id)
        await member_staff.add_roles(role)

        view = Staff_TOP_5(period=Period.WEEK,with_buttons=False)
        channel = await guild.fetch_channel(self.__class__.AVISOS_CHANNEL)
        if debug:
            channel = await guild.fetch_channel(self.__class__.TEST_CHANNEL)

        await channel.send(view=view)
        await channel.send(f"{member_staff.mention}\nObg por ajudar nosso servidor <a:00_02Carinho_NC:951899094891233361>\nContinue o bom trabalho")

        if not debug:
            Database.Reset_All(period=Period.WEEK)

    async def Reset_Staff_Month(self,debug=False):
        bot: MyBot = self.bot
        guild = bot.get_guild(bot.guild_id)

        staff_month = Database.Staff_of_the(Period.MONTH)

        view = Staff_TOP_5(period=Period.MONTH,with_buttons=False)
        channel = await guild.fetch_channel(self.__class__.AVISOS_CHANNEL)
        if debug:
            channel = await guild.fetch_channel(self.__class__.TEST_CHANNEL)
        await channel.send(view=view)
        await channel.send(f"<@{staff_month.id}>\nMELHOR STAFF DO MÊS, <@650831130924417024> De o prêmio")

        if not debug:
            Database.Reset_All(period=Period.MONTH)

    async def Reset_Staff_All(self, debug= False):
        bot: MyBot = self.bot
        guild = bot.get_guild(bot.guild_id)

        staff_month = Database.Staff_of_the(Period.ALL)

        view = Staff_TOP_5(period=Period.ALL,with_buttons=False)
        channel = await guild.fetch_channel(self.__class__.AVISOS_CHANNEL)
        if debug:
            channel = await guild.fetch_channel(self.__class__.TEST_CHANNEL)
        await channel.send(view=view)
        await channel.send(f"<@{staff_month.id}>\nMELHOR STAFF DO MÊS, <@650831130924417024> De o prêmio")

        if not debug:
            Database.Reset_All(period=Period.MONTH)


    @staticmethod
    async def Fix(context: Context):
        staffs = Database.Get_All()
        for staff in staffs:
            Database.Fix(staff)

        await context.send("Feto")

    @staticmethod
    async def Fire(context: Context, staff_member: Member | int):
        id = staff_member
        if isinstance(staff_member, Member):
            id = id.id

        staff: Staff  = Database.Get(id)
        if staff is None:
            await context.send(f"{staff_member} não é staff")
            return

        view = Confirmar_Cancelar(can_confirm=[context.author.id])
        view.message = await context.send(f"Tem certeza de demitir {staff.username} da staff?\n-# Isso é irreversível",view=view)
        
        await view.wait()
        if not view.confirmed:
            return

        msg = await context.send(f"Removendo {staff.username} da staff\nAguarde")
        
        Database.Fire(staff.id)

        bot: MyBot = context.bot
        guild: Guild  = await bot.fetch_guild(bot.guild_id)
        member = await guild.fetch_member(staff.id)
        for role in STAFF_LEVELS:
            try:
                await member.remove_roles(guild.get_role(role.value.role_id))
            except:
                ...

        for area in Areas:
            try:
                await member.remove_roles(guild.get_role(area.value.role_id))
                await member.remove_roles(guild.get_role(area.value.leader_role_id))
            except:
                ...

        try:
            await msg.delete()
        except:
            ...
        await context.reply(f"{member} demitido")

    @classmethod
    async def Demote(cls, context: Context, staff_member: Member):
        staff: Staff  = Database.Get(staff_member.id)
        if staff is None:
            await context.reply(f"{staff_member} não é staff",
                                allowed_mentions=AllowedMentions.none())
            return

        if context.author.id not in context.bot.devs:
            staff_mod = Database.Get(context.author.id)
            if staff_mod.level.value <= staff.level.value:
                await context.reply(f"Apenas um superior de {staff_member} pode fazer isso",
                                    allowed_mentions=AllowedMentions.none())
                return
        
        if staff.level.value == 6 or staff.level.value == 7:
            view = Confirmar_Cancelar(can_confirm=[context.author.id])
            view.message = await context.reply(f"{staff_member.mention} {"está em treinamento" if staff.level.value == 7 else ""} ao rebaixar irá demiti-lo, posso proseguir?\n-# Isso é irreversível",view=view,allowed_mentions=AllowedMentions.none())

            await view.wait()
            if not view.confirmed:
                return

            await cls.Fire(context=context,staff_member=staff_member)
            return
        
        view = Confirmar_Cancelar(can_confirm=[context.author.id])
        view.message = await context.reply(f"Tem certeza de rebaixar {staff_member.mention} da staff?\n-# Isso é irreversível",view=view,allowed_mentions=AllowedMentions.none())
        
        await view.wait()
        if not view.confirmed:
            return

        msg = await context.send(f"Rebaixando {staff_member.mention} da staff\nAguarde",
                                 allowed_mentions=AllowedMentions.none())
        staff = Database.Demote(staff.id)
        
        bot: MyBot = context.bot
        guild: Guild  = await bot.fetch_guild(bot.guild_id)
        member = await guild.fetch_member(staff.id)
        for role in STAFF_LEVELS:
            if role.value.value < 6:
                try:
                    await member.remove_roles(guild.get_role(role.value.role_id))
                except:
                    ...
                
        await member.add_roles(guild.get_role(staff.level.role_id))

        try:
            await msg.delete()
        except:
            ...
        await context.reply(f"{member} rebaixado")

    @staticmethod
    async def Promote(context: Context, staff_member: Member):
        staff: Staff  = Database.Get(staff_member.id)
        if staff is None:
            await context.send(f"{staff_member} não é staff")
            return

        if context.author.id not in context.bot.devs:
            staff_mod = Database.Get(context.author.id)
            if staff_mod.level.value <= staff.level.value:
                await context.reply(f"Apenas um superior de {staff_member} pode fazer isso",
                                    allowed_mentions=AllowedMentions.none())
                return
        
        if staff.level.value == 1:
            await context.reply(f"{staff_member} já está no level máximo",
                                allowed_mentions=AllowedMentions.none())
            return
        
        view = Confirmar_Cancelar(can_confirm=[context.author.id])
        view.message = await context.send(f"Tem certeza de promover {staff_member.mention}?\n-# Isso é irreversível",view=view,allowed_mentions=AllowedMentions.none())
        
        await view.wait()
        if not view.confirmed:
            return

        msg = await context.send(f"Promovendo {staff_member.mention}\nAguarde",allowed_mentions=AllowedMentions.none())

        staff = Database.Promote(staff.id)

        bot: MyBot = context.bot
        guild:Guild  = await bot.fetch_guild(bot.guild_id)
        member = await guild.fetch_member(staff.id)

        # efetivação
        if staff.level.value == 6:
            await member.remove_roles(guild.get_role(STAFF_LEVELS.SUPORT.value.role_id))
            await member.add_roles(guild.get_role(STAFF_LEVELS.STAFF.value.role_id))

        for role in STAFF_LEVELS:
            if role.value.value < 6:
                try:
                    await member.remove_roles(guild.get_role(role.value.role_id))
                except:
                    ...

        await member.add_roles(guild.get_role(staff.level.role_id))

        try:
            await msg.delete()
        except:
            ...
        await context.reply(f"{member} parábens pela promoção <a:00_Doge_NC:951902486090907728>")