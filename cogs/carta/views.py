from discord import ButtonStyle, Embed, Interaction
from discord.ui import Button

from cogs.carta.modals import Letter
from utils.view import Aprovar_Recusar_Buttons, Aprovar_Recusar_Mod_Buttons, Confirmar_Cancelar, One_Time_Usage_Buttons


from myBot import MyBot
async def setup(bot: MyBot):
    pass

class Sender_Choice_View(One_Time_Usage_Buttons):
    def __init__(self, author_id: int):
        super().__init__(can_interact=[author_id])

        nick = Button(label="Seu @",
                      style= ButtonStyle.green,
                      custom_id=f"btn_nick",
                        )
        nick.callback = self.nick_callback
        self.add_item(nick)

        anonymous = Button(label="Admirador Secreto",
                      style= ButtonStyle.gray,
                      custom_id=f"btn_anonymous",
                      )
        anonymous.callback = self.anonymous_callback
        self.add_item(anonymous)

        custom = Button(label="Personalizado",
                         style= ButtonStyle.blurple,
                         custom_id=f"btn_custom",
                         )
        custom.callback = self.custom_callback
        self.add_item(custom)

    async def anonymous_callback(self, interaction: Interaction):
        modal = Letter(sender="Admirador Secreto")
        await self.send_check_letter(modal=modal,interaction=interaction)

    async def custom_callback(self, interaction: Interaction):
        modal = Letter()
        await self.send_check_letter(modal=modal,interaction=interaction)

    async def nick_callback(self, interaction: Interaction):
        modal = Letter(sender=f"<@{interaction.user.id}>")
        await self.send_check_letter(modal=modal,interaction=interaction)

    async def send_check_letter(self, modal: Letter, interaction: Interaction):
        await interaction.response.send_modal(modal)
        await modal.wait()
        check_view = Author_Check_Letter(recipient=modal.ping_recipient,can_confirm=[interaction.user.id])
        channel = await interaction.client.fetch_channel(1356712387163586801)
        await channel.send(content=f"## {interaction.user} Send \n-# ID:{interaction.user.id}\n",embed=modal.embed)
        await interaction.followup.send("Previa da carta",embed=modal.embed,view=check_view)
        await self.new_stop()

class Author_Check_Letter(Confirmar_Cancelar):
    def __init__(self, can_confirm, recipient = ""):
        super().__init__(can_confirm)
        self.recipient = recipient

    async def update_message(self, interaction: Interaction):
        if self.confirmed:
            channel = await interaction.client.fetch_channel(1382618820312563774)
            view = Check_Letter()
            await channel.send(content=self.recipient,embed=interaction.message.embeds[0],view=view)
        await super().update_message(interaction)

class Check_Letter(Aprovar_Recusar_Mod_Buttons):
    def __init__(self):
        super().__init__(timeout=None)
        
    async def update_message(self, interaction):
        if self.confirmed:
            channel = await interaction.client.fetch_channel(1377323018241708108)
            await channel.send(content=interaction.message.content,embed=interaction.message.embeds[0])
            msg = "Aprovado :white_check_mark:"
        else:
            msg = "Recusado :x:"

        await interaction.response.edit_message(content=f"{interaction.message.content}\n {msg} por {interaction.user.mention}",view=None)
        # await super().update_message(interaction)