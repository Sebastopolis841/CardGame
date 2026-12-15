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

# card object definition 
class Card:
    SUITS = ('Clubs', 'Diamonds', 'Hearts', 'Spades')
    RANKS = ('narf', 'Ace', '2', '3', '4', '5', '6', '7',
             '8', '9', '10', 'Jack', 'Queen', 'King')

    def __init__(self, suit=0, rank=0):
        self.suit = suit
        self.rank = rank

    # takes the rank and suit intiger and prints a string like "queen of spades"
    def __str__(self):
        return '{0} of {1}'.format(Card.RANKS[self.rank],
                                   Card.SUITS[self.suit])

    # superiority function, finds if self card is "better" then the other card
    def __cmp__(self, other):
        # check the suits
        if self.suit > other.suit: return 1
        if self.suit < other.suit: return -1
        # suits are the same... check ranks
        if self.rank > other.rank: return 1
        if self.rank < other.rank: return -1
        # ranks are the same... it's a tie
        return 0

# Deck object, poulates the deck useing a nested loop
# the body is executed fifty-two (thirteen times four) times, the amount of cards in a standard deck
class Deck:
    def __init__(self):
        self.cards = []
        for suit in range(4):
            for rank in range(1, 14):
                self.cards.append(Card(suit, rank))

# 0 is the suit so i need to make a function that finds the suit string from the number