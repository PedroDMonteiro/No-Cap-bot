import discord

from discord.ui import Modal, TextInput
from discord import Interaction, Member

from cogs.carta.embeds import Embeds
from myBot import MyBot
async def setup(bot: MyBot):
    pass

SENDER = TextInput(style=discord.TextStyle.short,
                     label="Como vc quer ser identificado:",
                     placeholder="Vidah",
                     required=True,
                     min_length=1,
                     max_length=20)

MESSAGE = TextInput(style=discord.TextStyle.long,
                       label="Escreva abaixo sua menssagem:",
                       placeholder="Você é minha vidinha",
                       required=True,
                       max_length=200)

RECIPIENT = TextInput(style=discord.TextStyle.short,
                     label="Para quem é a carta:",
                     placeholder="Usuario ou id para marcar a pessoa na msg",
                     required=True,
                     min_length=1,
                     max_length=20)

class Letter(Modal):
    def __init__(self, sender=""):
        super().__init__(title="Carta")
        self.ping_recipient = ""
        self.custom_sender = sender
        if sender == "":
            self.sender = SENDER.copy()
            self.add_item(self.sender)

        self.message = MESSAGE.copy()
        self.add_item(self.message)

        self.recipient = RECIPIENT.copy()
        self.add_item(self.recipient)
        self.embed = None
    
    async def on_submit(self, interaction: Interaction):
        if self.custom_sender == "":
            self.custom_sender = self.sender.value

        guild = interaction.client.get_guild(interaction.client.guild_id)
        member = None
        recipient = self.recipient.value
        if recipient.isdigit():
            try:
                member = await guild.fetch_member(int(recipient))
            except:
                ...
        else:
            member = guild.get_member_named(recipient)

        if member:
            recipient = f"<@{member.id}>"
            self.ping_recipient = recipient

        self.embed, _ = Embeds.Letter(recipient=recipient,sender=self.custom_sender,message=self.message.value)

        # if isinstance(recipient,Member):
        #     await interaction.response.send_message(content=f"{recipient.mention}",embed=embed)
        # else:
        #     await interaction.response.send_message(embed=embed)
        await interaction.response.defer()

