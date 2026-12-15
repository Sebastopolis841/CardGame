# OBJECTS NEEDED:
# - Card
# - Deck
# - Hand
# - CardGame
# - OldMaidHand
# - OldMaidGame

# planning what each card needs

# Suit:
#Hearts   -->  3
#Spades   -->  2
#Diamonds -->  1
#Clubs    -->  0

# black or red (red is odd, black is even )
# Value 

# card class definition/ doctest
class Card:
    SUITS = ('Clubs', 'Diamonds', 'Hearts', 'Spades')
    RANKS = ('narf', 'Ace', '2', '3', '4', '5', '6', '7',
             '8', '9', '10', 'Jack', 'Queen', 'King')

    def __init__(self, suit=0, rank=0):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        """
          >>> print(Card(2, 12))
          Queen of Hearts
        """
        return '{0} of {1}'.format(Card.RANKS[self.rank],
                                   Card.SUITS[self.suit])


if __name__ == '__main__':
    import doctest
    doctest.testmod()

# 0 is the suit so i need to make a function that finds the suit string from the number