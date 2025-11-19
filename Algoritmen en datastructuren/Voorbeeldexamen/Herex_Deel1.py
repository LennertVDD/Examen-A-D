class Player:
    def __init__(self, name: str, number: int):
        self.name = name
        self.number = number

    def __eq__(self, other):
        if isinstance(other, Player):
            return self.name == other.name
        return False
    def __lt__(self, other):
        if isinstance(other, Player):
            return self.number < other.number
        return NotImplemented
    def __str__(self):
        return f"{self.name} ({self.number})"
