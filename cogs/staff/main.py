
import asyncio
import datetime

from discord.ext import commands,tasks
from discord.ext.commands.context import Context

from discord import File, Member, Message, TextChannel, VoiceState

from cogs.staff.responses import Responses
from cogs.staff.view import Aprove_Deny_Staff, Staff_Form_Msg
from log import Log_Type
from myBot import MyBot

from utils import checks
from utils.cog import Cog
from utils.utils import STAFF_LEVELS


async def setup(bot: MyBot):
    await bot.add_cog(Cog_Staff(bot))

MOD_ROLE = 960707548514775070

def talking(voice: VoiceState) -> bool:
        if voice.channel is None:
            return False

        if voice.mute:
            return False

        if voice.self_mute:
            return False

        if voice.deaf:
            return False

        if voice.self_deaf:
            return False

        return True

class Cog_Staff(Cog, name = "Staff"):
    CHATS = [866894423164846110,1376389786469662812]
    CALL_CATEGORY = 859442274698264586
    BUMP_BOT = 302050872383242240
    STAFF_FORM_CHANNEL = 1006680087703322694
    # STAFF_FORM_CHANNEL = 862204731896365086

    def is_staff(self, member: Member):
        if member.guild_permissions.administrator:
            return True
        
        staff_roles_ids = [staff_role.value.role_id for staff_role in STAFF_LEVELS]
        member_roles_ids = [role.id for role in member.roles]
        return any(role_id in staff_roles_ids for role_id in member_roles_ids)

    async def cog_load(self):
        self.in_cooldown = set()
        self.in_call = {}
        self.responses = Responses(self.bot)
        self.bot.add_view(Staff_Form_Msg())
        self.bot.add_view(Aprove_Deny_Staff())
        self.staff_update.start()
        self.invites = await self.bot.guild.invites()

    @tasks.loop(time=datetime.time(hour=23))
    async def staff_update(self) -> None:
        # 0 -> monday
        # 6 -> sunday
        match datetime.datetime.now().weekday():
            case 4: # sexta
                await self.responses.Reset_Staff_Week()
            case _:
                return

        match datetime.datetime.now().day:
            case 1:
                await self.responses.Reset_Staff_Month()
            case _:
                return

    async def check_message(self, message: Message):
        if message.channel.id not in self.CHATS:
            return
        
        if not self.is_staff(message.author):
            return
        
        author = message.author
        in_cooldown = author.id in self.in_cooldown
        await self.responses.Add_Message(author,points=(not in_cooldown))

        if not in_cooldown:
            self.in_cooldown.add(author.id)
            await asyncio.sleep(15)
            self.in_cooldown.remove(author.id)

    async def check_bump(self, message: Message):
        if message.author.id == self.__class__.BUMP_BOT:
            if len(message.embeds) > 0:
                if message.embeds[0].description.startswith("Bump"):
                    await self.responses.Add_Bump(staff=message.interaction_metadata.user)

    @commands.Cog.listener()
    async def on_message(self, message: Message):
        if message.guild:
            await self.check_bump(message)
            await self.check_message(message)

    @commands.Cog.listener()
    async def on_member_join(self, member: Member):
        old_invites = self.invites.copy()
        guild = await self.bot.fetch_guild(self.bot.guild.id)
        self.invites = await guild.invites()
        

    async def enter_call(self, member: Member, voice: VoiceState):
        if voice.channel.category_id == self.__class__.CALL_CATEGORY:
            now = int(datetime.datetime.now().timestamp()//1)
            self.in_call[member.id] = now

    async def left_call(self, member: Member, voice: VoiceState):
        now = int(datetime.datetime.now().timestamp()//1)
        multiplier = 1.0
        time = self.in_call.pop(member.id, now)
        
        if voice.mute or voice.self_mute:
            multiplier = 0.5
        if voice.deaf or voice.self_deaf:
            multiplier = 0.0

        # voice.channel.user_limit ==> 0 call with out limit
        if voice.channel.user_limit and voice.channel.user_limit < 4:
            multiplier *= voice.channel.user_limit/5

        await self.responses.Add_Time_Call(staff=member,time=now-time,multiplier=multiplier)

    @commands.Cog.listener()
    async def on_voice_state_update(self, member: Member, before: VoiceState, after: VoiceState):
        if member.bot:
            return
        if not self.is_staff(member=member):
            return

        # left call
        if before.channel:
            await self.left_call(member, before)

        # enter call
        if after.channel:
            await self.enter_call(member, after)

    @checks.is_staff()
    @commands.group(name="staff",invoke_without_command=True)
    async def staff(self, context: Context, member: Member|int = None):
        if member is None:
            member = context.author

        await self.responses.Staff(context=context,member_staff=member)

    @checks.is_adm()
    @staff.command(name="form_msg")
    async def form_msg(self, context:Context):
        await self.responses.Send_msg_form(context=context)

    @checks.is_adm()
    @staff.command(name="add",aliases=['a'])
    async def staff_add(self, context: Context, new_staff: Member):
        await self.responses.Add_Staff(context, new_staff)

    @checks.is_staff()
    @staff.command(name="rank")
    async def staff_rank(self, context:Context):
        await self.responses.Rank(context=context)

    @checks.is_adm()
    @staff.command(name="fire", aliases=["demitir"])
    async def staff_fire(self, context:Context, staff: Member| int):
        await self.responses.Fire(context=context,staff_member=staff)

    @checks.is_developer()
    @staff.command(name="check_week", aliases=["cw"])
    async def check_week(self, context:Context):
        await self.responses.Reset_Staff_Week(debug=True)

    @checks.is_developer()
    @staff.command(name="check_month", aliases=["cm"])
    async def check_month(self, context:Context):
        await self.responses.Reset_Staff_Month(debug=True)

    @checks.is_staff()
    @staff.command(name="demote", aliases=["rebaixar"])
    async def staff_demote(self, context:Context, staff: Member| int):
        await self.responses.Demote(context=context,staff_member=staff)

    @checks.is_staff()
    @staff.command(name="promote", aliases=["p"])
    async def staff_promote(self, context:Context, staff: Member| int):
        await self.responses.Promote(context=context,staff_member=staff)