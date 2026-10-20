
from discord.ext.commands.context import Context

from discord import AllowedMentions, File, Member, Message, TextChannel

from cogs.staff.embeds import Embeds
from cogs.staff.database import Database
from cogs.staff.view import Add_Staff_Areas_View, Staff_Form_Msg, Staff_Period_View, Staff_TOP_5

from myBot import MyBot
from utils.utils import Period


async def setup(bot: MyBot):
    ...

class Responses():
    CHAT = 866894423164846110
    CALL_CATEGORY = 859442274698264586
    STAFF_FORM_CHANNEL = 862204731896365086
    AVISOS_CHANNEL = 859442272629293058
    STAFF_ROLE = 865415575902355487
    WEEK_STAFF_ROLE = 1553101750200700938

    def __init__(self, bot):
        self.bot = bot

    @staticmethod
    async def Staff(context: Context, member_staff: Member|int):
        id = member_staff
        if isinstance(member_staff,Member):
            avatar_url = member_staff.avatar.url
            id = member_staff.id

        staff = Database.Get(staff_id=id,period=Period.WEEK)
        if staff is None:
            await context.reply(f"{member_staff} não é staff")
            return

        embed, files = Embeds.Staff(staff=staff,avatar_url=member_staff.avatar.url)
        view = Staff_Period_View(author_id=context.author.id,staff_id=staff.id,staff_avatar_url=avatar_url)
        view.message = await context.reply(embed=embed,view=view,files=files,mention_author=False)

    @staticmethod
    async def Add_Staff(context: Context, new_staff: Member):
        view = Add_Staff_Areas_View(new_staff)
        await context.send(f"Em qual área {new_staff.mention} irá entrar?",view=view)
        await view.wait()
        area = view.select.area
        Database.Add(staff_id=new_staff.id,
                     username=new_staff.name,
                     area=area)

        await context.send(f"{new_staff.mention} bem vindo a staff")

    @staticmethod
    async def Send_msg_form(context: Context):
        await context.send(view=Staff_Form_Msg())

    @staticmethod
    async def Add_Message(staff: Member,points:bool=False):
        Database.Add_Message(staff_id=staff.id,points=points)

    @staticmethod
    async def Add_Time_Call(staff: Member, time: int, multiplier:float = 1.0):
        Database.Add_Time_Call(staff_id=staff.id,time=time,multiplier=multiplier)

    @staticmethod
    async def Add_Bump(staff: Member):
        Database.Add_Bump(staff_id=staff.id,points=True)

    @staticmethod
    async def Add_Invite(staff: Member, points:bool = False):
        Database.Add_Invite(staff_id=staff.id,points=points)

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

    @classmethod
    async def Reset_Staff_Week(cls, context: Context):
        bot = context.bot
        print(bot)
        
        staffs = Database.Get_TOP_5(period=Period.WEEK)
        Database.Reset_All(period=Period.WEEK)
        staff_week = staffs[0]
        role = bot.get_guild(bot.guild_id).get_role(cls.WEEK_STAFF_ROLE)
        for member in role.members:
            await member.remove_roles(role)

        member_staff = await bot.fetch_member(staff_week.id)
        await member_staff.add_roles(role)
        view = Staff_TOP_5(staffs,with_buttons=False)
        channel = await bot.fetch_channel(cls.AVISOS_CHANNEL)
        await channel.send(view)


    @classmethod
    async def Reset_Staff_Moth(cls, context: Context):
        bot = context.bot
        
        staffs = Database.Get_TOP_5(period=Period.MONTH)
        staff_week = staffs[0]
        role = bot.get_guild(bot.guild_id).get_role(cls.WEEK_STAFF_ROLE)
        for member in role.members:
            await member.remove_roles(role)

        await staff_week.add_roles(role)
        view = Staff_TOP_5(staffs)
        channel = await bot.fetch_channel(cls.AVISOS_CHANNEL)
        await channel.send(view)

    @classmethod
    async def Reset_Staff_All(cls, context: Context):
            bot = context.bot
            
            staffs = Database.Get_TOP_5(period=Period.MONTH)
            staff_week = staffs[0]
            role = bot.get_guild(bot.guild_id).get_role(cls.WEEK_STAFF_ROLE)
            for member in role.members:
                await member.remove_roles(role)
    
            await staff_week.add_roles(role)
            view = Staff_TOP_5(staffs)
            channel = await bot.fetch_channel(cls.AVISOS_CHANNEL)
            await channel.send(view)


    @staticmethod
    async def Fix(context: Context):
        staffs = Database.Get_All()
        for staff in staffs:
            Database.Fix(staff)

        await context.send("Feto")