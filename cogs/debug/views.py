import discord
from discord import ButtonStyle, Embed, Interaction
from discord.ui import ActionRow, Button, LayoutView, Container, TextDisplay

from myBot import MyBot
async def setup(bot: MyBot):
    pass

class MyContainer(Container):
    # Add text inside the container
    text = TextDisplay("I am a text display nested inside a container! Markdown **works** here.")
    
    # Initialize an ActionRow to hold the interactive button
    action_row = ActionRow()

    # Decorate a function inside the ActionRow to attach a button and its logic
    @action_row.button(emoji='👑', style=discord.ButtonStyle.primary)
    async def container_button(self, interaction: discord.Interaction, button: Button):
        # Respond natively to the button click interaction
        await interaction.response.send_message('You clicked the button inside the container!', ephemeral=True)

# 2. Define the main LayoutView that holds the container
class Carta_View(LayoutView):
    def __init__(self):
        super().__init__()
        # Add an instance of our custom container to the View layout
        self.add_item(MyContainer())
