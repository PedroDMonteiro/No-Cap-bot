import os 
from dotenv import load_dotenv
from myBot import MyBot

def main():
    guild = 859442271908266034

    commands_channels = [866907725463289926, # comandos
                         859442272629293065, # categoria staff
                         ] 

    prefixes = ["nc!",".","Nc!","NC!","nC!"]

    load_dotenv(dotenv_path='./config.env')
    token = os.getenv("TOKEN")
    myBot = MyBot(main_guild=guild,
                  prefixes=prefixes,
                  commands_channels=commands_channels)
    myBot.run(token)

if __name__ == "__main__":
    main()