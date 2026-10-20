import os 
from dotenv import load_dotenv
from myBot import MyBot

def main():
    guild = 859442271908266034

    commands_channels = [866907725463289926] # comandos

    staff_roles = [
        868847569336426546,  # 👑
        861808601421185034,  # 𝙻𝙾𝚁𝙳𝙴
        867875024193978368,  # 𝙰𝙳𝙼 ✮✮✮
        1407862556755755151, # 𝚂𝚄𝙿 ✮✮
        867823109247205376,  # 𝙼𝙾𝙳 ✮
        865415575902355487,  # staff
        945038105432424449,  # suporte
        ]

    prefixes = ["nc!",".","Nc!","NC!","nC!"]

    load_dotenv(dotenv_path='./config.env')
    token = os.getenv("TOKEN")
    myBot = MyBot(main_guild=guild,
                  prefixes=prefixes,
                  adm_roles=staff_roles,
                  commands_channels=commands_channels)
    myBot.run(token)

if __name__ == "__main__":
    main()