import asyncio

import discord

from discord.ui import Modal, TextInput
from discord import Interaction

from cogs.staff.embeds import Embeds
from cogs.staff.models.areas import Area
from cogs.staff.models.candidate import Candidate
from myBot import MyBot

async def setup(bot: MyBot):
    pass

class Staff_Form_Modal(Modal):
    def __init__(self, area: Area):
        super().__init__(title="Formulário Vaga Staff",timeout=90)
        # a future for the functions outside the scope to know if modal was submited or not
        self.submited = asyncio.get_running_loop().create_future()
        
        self.area = area
        self.nick = TextInput(
                    style=discord.TextStyle.short,
                    label="Como vc é conhecido no servidor:",
                    required=True,
                    min_length=1,
                    max_length=20)
        self.add_item(self.nick)
        
        self.age = TextInput(
            style=discord.TextStyle.short,
            label="Idade:",
            required=True,
            min_length=1,
            max_length=20)
        self.add_item(self.age)

        self.availability = TextInput(
            style=discord.TextStyle.short,
            label="Horário disponível:",
            required=True,
            min_length=1,
            max_length=100)
        self.add_item(self.availability)

        self.info = TextInput(
            style=discord.TextStyle.short,
            label="Em uma frase, pq vc quer entrar na staff:",
            required=True,
            min_length=1,
            max_length=200)
        self.add_item(self.info)

    async def on_submit(self, interaction: Interaction):
        try:
            age = int(self.age.value)
        except ValueError:
            await interaction.response.send_message(
                "Idade inválida.",
                ephemeral=True
            )
            if not self.submited.done():
                self.submited.set_result(False)
            return

        if not self.submited.done():
            self.submited.set_result(True)

        await interaction.response.defer()

    async def on_timeout(self):
        await super().on_timeout()
        if not self.submited.done():
            self.submited.set_result(False)
        return