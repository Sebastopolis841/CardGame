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

    def shuffle(self):
        import random
        num_cards = len(self.cards)
        for i in range(num_cards):
            j = random.randrange(i, num_cards)
            self.cards[i], self.cards[j] = self.cards[j], self.cards[i]

    def remove(self, card)
        if card in self.cards:
            self.cards.remove(card)
            return True
        else:
            return False
    
    def pop(self):
        return self.cards.pop()

    def is_empty(self):
        return (len(self.cards) == 0)

    def deal(self, hands, num_cards=999):
        num_hands = len(hands)
        for i in range(num_cards):
            if self.is_empty(): break # Stop if there are no cards
            card = self.pop() # Take the top card
            hand = hands[i % num_hands] # Who is going next
            hand.add(card) # Add the card to the hand

class Hand(Deck):
    def __init__(self, name=""):
        self.cards = []
        self.name = name

    def add(self, card):
        self.cards.append(card)

    def __str__(self):
        s = "Hand " + self.name
        if self.is_empty():
            s = s + " is empty\n"
        else:
            s = s + " contains\n"
        return s + Deck.__str__(self)

class CardGame:
    def __init__(self):
        self.deck = Deck()
        self.deck.shuffle()

class OldMaidHand(Hand):
    def remove_matches(self):
        count = 0
        original_cards = self.cards[:]
        for card in original_cards:
            match = Card(3 - card.suit, card.rank)
            if match in self.cards:
                self.cards.remove(card)
                self,cards.remove(match)
                print("hand {0}: {1} matches {2}".format(self.name, card, match))
                count += 1
        return count

if __name__ == '__main__':
    import doctest
    doctest.testmod()
