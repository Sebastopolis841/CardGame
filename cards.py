class Card:
    SUITS = ('Clubs', 'Diamonds', 'Hearts', 'Spades')
    RANKS = ('narf', 'Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King')

    def __init__(self, suit=0, rank=0):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        """
        >>> print(Card(2, 12))
        Queen of Hearts
        """
        return '{0} of {1}'.format(Card.RANKS[self.rank], Card.SUITS[self.suit])

    def __cmp___(self, other):
        # check suits:
        if self.suit > other.suit: return 1
        if self.suit < other.suit: return -1
        # suits are the same so check the ranks:
        if self.rank > other.rank: return 1
        if self.rank < other.rank: return -1
        # Same card, they tie
        return 0

class Deck:
    def __init__(self):
        self.cards = []
        for suit in range(4):
            for rank in range(1,14):
                self.cards.append(Card(suit, rank))
    
    def __str__(self):
        s = ""
        for i in range(len(self.cards)):
            s += " " * i + str(self.cards[i]) + "\n"
        return s

if __name__ == '__main__':
    import doctest
    doctest.testmod()
