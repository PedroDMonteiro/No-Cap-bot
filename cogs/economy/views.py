import discord
from discord import ButtonStyle, Embed, Interaction, Member, SelectOption
from discord.ui import ActionRow, Button, LayoutView, Container, Select, TextDisplay

from myBot import MyBot
async def setup(bot: MyBot):
    pass

class Tags_Select(Select):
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
        await self.view.stop()