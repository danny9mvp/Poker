class Card:

    def __init__(self, rank: int, value: str, suit: str):
        self.rank = rank
        self.value = value
        self.suit = suit

    def __repr__(self):
        return f"{self.rank}{self.suit}"