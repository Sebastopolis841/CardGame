import random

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

    # prints the deck in a clear, one per line, way
    # new_deck = Deck()
    # new_deck.print_deck()
    def print_deck(self):
        for card in self.cards:
            print(card)

    # prints the deck in a fancy cascade, one per line
    # new_deck = Deck()
    # print(new_deck)
    def __str__(self):
        s = ""
        for i in range(len(self.cards)):
            s += " " * i + str(self.cards[i]) + "\n"
        return s

    # shuffles the deck
    def shuffle(self):
        num_cards = len(self.cards)
        for i in range(num_cards):
            j = random.randrange(i, num_cards)
            self.cards[i], self.cards[j] = self.cards[j], self.cards[i]

    # removes a card from the deck and forgets about it 
    def remove(self, card):
        if card in self.cards:
            self.cards.remove(card)
            return True
        else:
            return False

    # uses the pop fucntion to remove and return a card from the deck, this will be used for dealing
    def pop(self):
        return self.cards.pop()

    # Fuction to see if the deck is empty/ no more cards left
    def is_empty(self):
        return (len(self.cards) == 0)

    # main dealing function
    def deal(self, hands, num_cards=999):
        num_hands = len(hands)
        for i in range(num_cards):
            if self.is_empty(): break   # break if out of cards
            card = self.pop()           # take the top card
            hand = hands[i % num_hands] # whose turn is next?
            hand.add(card)              # add the card to the hand


# hand is a child of Deck
class Hand(Deck):
    def __init__(self, name=""):
       self.cards = []
       self.name = name

    # adds a new card to the list of cards (in the hand)
    def add(self,card):
        self.cards.append(card)

    # New str methoid overrides the one inherited from deck 
    def __str__(self):
        s = "Hand " + self.name
        if self.is_empty():
            s = s + " is empty\n"
        else:
            s = s + " contains\n"
        return s + Deck.__str__(self)

# new class that takes care of common fetures of all games, like creating the deck and shuffling
class CardGame:
    def __init__(self):
        self.deck = Deck()
        self.deck.shuffle()

# the following is code for old maid, the game we selected is not old maid
# steps 8.14 on in the example

# inherits from Hand and provides an additional method called remove_matches:
class OldMaidHand(Hand):
    def remove_matches(self):
        count = 0
        original_cards = self.cards[:]
        for card in original_cards:
            match = Card(3 - card.suit, card.rank)
            if match in self.cards:
                self.cards.remove(card)
                self.cards.remove(match)
                print("Hand {0}: {1} matches {2}".format(self.name, card, match))
                count = count + 1
        return count

#  new OldMaidGame object contains a new shuffled deck:
class OldMaidGame(CardGame):
    def play(self, names):
        # remove Queen of Clubs
        self.deck.remove(Card(0,12))

        # make a hand for each player
        self.hands = []
        for name in names:
            self.hands.append(OldMaidHand(name))

        # deal the cards
        self.deck.deal(self.hands)
        print("---------- Cards have been dealt")
        self.printHands()

        # remove initial matches
        matches = self.removeAllMatches()
        print("---------- Matches discarded, play begins")
        self.printHands()

        # play until all 50 cards are matched
        turn = 0
        numHands = len(self.hands)
        while matches < 25:
            matches = matches + self.playOneTurn(turn)
            turn = (turn + 1) % numHands

        print("---------- Game is Over")
        self.printHands()

        def remove_all_matches(self):
            count = 0
            for hand in self.hands:
                count = count + hand.remove_matches()
            return count

        def play_one_turn(self, i):
            if self.hands[i].is_empty():
                return 0
            neighbor = self.find_neighbor(i)
            pickedCard = self.hands[neighbor].popCard()
            self.hands[i].add(pickedCard)
            print("Hand", self.hands[i].name, "picked", pickedCard)
            count = self.hands[i].remove_matches()
            self.hands[i].shuffle()
            return count

        def find_neighbor(self, i):
            numHands = len(self.hands)
            for next in range(1,numHands):
                neighbor = (i + next) % numHands
                if not self.hands[neighbor].is_empty():
                    return neighbor


new_deck = Deck()
# print(new_deck)
new_deck.print_deck()

# To print the contents of a hand, we can take advantage of the printDeck and __str__ methods inherited from Deck. 
# Printing hand example: 

# >>> deck.shuffle()
# >>> deck = Deck()
# >>> hand = Hand("frank")
# >>> deck.deal([hand], 5)
# >>> print(hand)
# Hand frank contains
# 2 of Spades
#  3 of Spades
#   4 of Spades
#    Ace of Hearts
#     9 of Clubs
# 