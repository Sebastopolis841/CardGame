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

# Card class definition 
class Card:
    def __init__(self, suit=0, rank=0):
        self.suit = suit
        self.rank = rank

# example, creates a three of clubs
three_of_clubs = Card(0, 3)