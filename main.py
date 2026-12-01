import os 
from dotenv import load_dotenv
from myBot import MyBot
import logging


class ConnectionFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        message = record.getMessage().lower()

        return not any(text in message for text in (
            "attempting a reconnect",
            "heartbeat blocked",
        ))

def main():
    guild = 859442271908266034

    commands_channels = [866907725463289926, # comandos
                         859442272629293065, # categoria staff
                         ] 

    prefixes = ["nc!",".","Nc!","NC!","nC!"]
    
    logging.getLogger("discord.client").addFilter(ConnectionFilter())
    logging.getLogger("discord.gateway").addFilter(ConnectionFilter())

    load_dotenv(dotenv_path='./config.env')
    token = os.getenv("TOKEN")
    
    myBot = MyBot(main_guild=guild,
                  prefixes=prefixes,
                  commands_channels=commands_channels)
    myBot.run(token)

if __name__ == "__main__":
    main()