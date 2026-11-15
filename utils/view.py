import discord
from discord import Interaction, Message
from discord.ui import View as View_dc, Button

class View(View_dc):
    def __init__(self,can_interact:list[int], timeout: float = 20):
        super().__init__(timeout=timeout)
        self.interactable_with: list[int] = can_interact
        self.message: Message
        self.response: any

        # message that change views, only the view on top of stack will modify
        self.in_background = False

    def in_front(func):
        async def wrapper(self):
            if self.in_background:
                await self.new_stop()
                return
            await func(self)
        return wrapper
    
    #on click of a button
    async def interaction_check(self, interaction: Interaction) -> bool:
        if interaction.user.id not in self.interactable_with:
            await interaction.response.send_message(content="Você não pode usar isso.",ephemeral=True)
            return False
        
        return True
    
    async def on_timeout(self) -> None:
        await self.new_stop()

    async def finish(self, interaction: Interaction):
        """ defer interaction and stop view """
        await interaction.response.defer()
        await self.new_stop()

    # for views that disabled itens on stop or timeout
    async def new_stop(self):
        try:
            super().stop()
        except:
            ...

class My_Button(View):
    @View.in_front
    async def on_timeout(self) -> None:
        for item in self.children:
            if type(item) == Button:
                item.disabled = True
        try:
            await self.message.edit()
        except:
            ...
        await self.new_stop()

class One_Time_Usage_Buttons(My_Button):
    async def new_stop(self):
        for item in self.children:
            if type(item) == Button:
                item.disabled = True
        try:
            await self.message.edit(view=None)
        except:
            ...
        await super().new_stop()

class Yes_No_Buttons(One_Time_Usage_Buttons):
    def __init__(self, can_aprove:list[int], yes_label: str = "Yes", no_label: str = "No",timeout=20):
        super().__init__(can_interact=can_aprove,timeout=timeout)
        self.confirmed = False
        yes = Button(label=yes_label,
                         custom_id="btn_yes",
                         style= discord.ButtonStyle.success)
        yes.callback = self.on_yes
        self.add_item(yes)

        no = Button(label=no_label,
                        custom_id="btn_no",
                        style= discord.ButtonStyle.danger)
        no.callback = self.on_no
        self.add_item(no)

    async def on_yes(self, interaction: Interaction):
        self.confirmed = True
        await self.update_message(interaction)
        await self.new_stop()

    async def on_no(self, interaction: Interaction):
        self.confirmed = False
        await self.update_message(interaction)
        await self.new_stop()

    async def update_message(self, interaction: Interaction):
        await self.new_stop()
        
class Confirmar_Cancelar_Buttons(Yes_No_Buttons):
    def __init__(self,can_confirm:list[int],timeout=20):
        super().__init__(can_aprove=can_confirm,yes_label="Confirmar",no_label="Cancelar",timeout=timeout)

    # async def update_message(self, interaction: Interaction):
    #     await interaction.response.edit_message(content=f"{interaction.message.content}\n {"Confirmado" if self.confirmed else "Cancelado" }",view=None)

class Confirmar_Cancelar(Confirmar_Cancelar_Buttons):
    def __init__(self, can_confirm: list[int], timeout=20):
        super().__init__(can_confirm=can_confirm,timeout=timeout)

    async def update_message(self, interaction: Interaction):
        await interaction.response.edit_message(content=f"{interaction.message.content}\n {"Confirmado" if self.confirmed else "Cancelado" }",view=None)
        await super().update_message(interaction)

class Aprovar_Recusar_Buttons(Yes_No_Buttons):
    def __init__(self,can_aprove:list[int],timeout=20):
        super().__init__(can_aprove=can_aprove,yes_label="Aprovar",no_label="Recusar",timeout=timeout)

    async def update_message(self, interaction: Interaction):
        await interaction.response.edit_message(content=f"{interaction.message.content}\n {"Aprovado :white_check_mark:" if self.confirmed else "Recusado :x:" }",view=None)

class Aprovar_Recusar_Staff_Buttons(Aprovar_Recusar_Buttons):
    def __init__(self,timeout:float=20.0):
        super().__init__(can_aprove=[],timeout=timeout)

    async def interaction_check(self, interaction: Interaction) -> bool:
        if not interaction.client.is_staff_or_higher(interaction.user):
            await interaction.response.send_message(content="Você não pode usar isso.",ephemeral=True)
            return False
            
        return True
    
class Aprovar_Recusar_Mod_Buttons(Aprovar_Recusar_Buttons):
    def __init__(self,timeout:float=20.0):
        super().__init__(can_aprove=[],timeout=timeout)

    async def interaction_check(self, interaction: Interaction) -> bool:
        if not interaction.client.is_mod_or_higher(interaction.user):
            await interaction.response.send_message(content="Você não pode usar isso.",ephemeral=True)
            return False
            
        return True

class Aprovar_Recusar_Adm_Buttons(Aprovar_Recusar_Buttons):
    def __init__(self,timeout=20):
        super().__init__(can_aprove=[],timeout=timeout)
            
    async def interaction_check(self, interaction: Interaction) -> bool:
        if interaction.user.id not in self.interactable_with:
            if not interaction.client.is_adm_or_higher(interaction.user):
                await interaction.response.send_message(content="Você não pode usar isso.",ephemeral=True)
                return False
            
        return True