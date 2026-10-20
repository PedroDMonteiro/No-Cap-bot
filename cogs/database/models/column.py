class Column():
    def __init__(self, name: str, type: str, default: str,primary: bool):
        self.name = name
        self.type = type
        self.default = default
        self.primary = primary