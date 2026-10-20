class User:
    def __init__(self,
                 id:int,
                 username:str,
                 xp:int,
                 coins:int,
                 week_messages:int,
                 total_messages:int,
                 week_time_call:int,
                 total_time_call:int,
                 ):
        self.id = id
        self.username = username
        self.xp = xp
        self.coins = coins
        self.week_messages = week_messages
        self.total_messages = total_messages
        self.week_time_call = week_time_call
        self.total_time_call = total_time_call
