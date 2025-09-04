from random import random
import random

deck = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10] * 4
faces = ["jack", "queen", "king", "ten"]
suits = ["hearts", "spades", "clubs", "diamonds"]
dealer_cards = []
player_cards = []
advance = " "
card = 0
last_drawn = " "


def draw():
    card = random.choice(deck)
    deck.remove(card)
    global last_drawn
    if card == 1:
        last_drawn = "ace"
    if card == 2:
        last_drawn = "two"
    if card == 3:
        last_drawn = "three"
    if card == 4:
        last_drawn = "four"
    if card == 5:
        last_drawn = "five"
    if card == 6:
        last_drawn = "six"
    if card == 7:
        last_drawn = "seven"
    if card == 8:
        last_drawn = "eight"
    if card == 9:
        last_drawn = "nine"
    if card == 10:
        last_drawn = random.choice(faces)
    last_drawn = last_drawn + " of " + random.choice(suits)
    return card


def dealer_card_draw():
    dealer_cards.append(draw())
def player_card_draw():
    player_cards.append(draw())



print("Welcome to Blackjack")
advance = input(" ")

print("the cards are dealt")
dealer_card_draw()
dealer_card_draw()
print(f"the dealer has a face down card and a {last_drawn}")
print("")
print(dealer_cards)
player_card_draw()
print(f"you've been dealt a {last_drawn}")
player_card_draw()
print(f"and a {last_drawn}")
