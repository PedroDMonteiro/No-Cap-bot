from discord.ext import commands
from discord.ext.commands.context import Context

from cogs.carta.views import Check_Letter, Sender_Choice_View
from myBot import MyBot
from utils import checks
from utils.cog import Cog


async def setup(bot: MyBot):
    await bot.add_cog(Cog_Carta(bot))

class Cog_Carta(Cog, name= "Carta"):
    async def cog_load(self):
        await super().cog_load()
        # Registrar a view persistente
        self.bot.add_view(Check_Letter())
        
        # self.check_channel = await self.bot.fetch_channel(1382618820312563774)
        # self.channel = await self.bot.fetch_channel(1377323018241708108)

    @commands.command(name="carta")
    @checks.is_adm()
    async def carta(self, context: Context):
        if context.guild:
            dm = await context.author.create_dm()
            await context.send(f"Funciona apenas na minha dm\n <#{dm.id}>")
            return
        
        create_view = Sender_Choice_View(context.author.id)
        create_view.message = await context.send("Como você gostaria de se identificar na carta?",view=create_view)