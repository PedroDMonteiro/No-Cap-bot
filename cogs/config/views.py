import discord
from discord import ButtonStyle, Embed, Interaction
from discord.ui import ActionRow, Button, LayoutView, Container, TextDisplay

from myBot import MyBot
async def setup(bot: MyBot):
    pass

# 2. Define the main LayoutView that holds the container
class AutoBan_Info(LayoutView):
    container = Container()
    container.add_item(TextDisplay("# :radioactive: Atenção :radioactive:"))

    container.add_item(TextDisplay("## Qualquer mensagem enviada aqui resultará em:"))
    container.add_item(TextDisplay("- Expulsão automática do servidor\n- Remoção imediata das mensagens\n- Ban temporário"))
    # TextDisplay("- Remoção imediata das mensagens")
    # TextDisplay("- Expulsão automática do servidor")
    container.add_item(TextDisplay("-# Se você é um usuário legítimo, apenas ignore este canal e não interaja com ele."))