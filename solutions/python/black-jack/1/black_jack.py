"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""
winning_value: int = 21

def value_of_card(card: str) -> int:
    values = {
        "A": 1,
        "2": 2,
        "3": 3,
        "4": 4,
        "5": 5,
        "6": 6,
        "7": 7,
        "8": 8,
        "9": 9,
        "10": 10,
        "J": 10,
        "Q": 10,
        "K": 10,
    }
    return values[card]

def higher_card(card_one: str, card_two: str):
    value_one: int = value_of_card(card_one)
    value_two: int = value_of_card(card_two)
    if value_one > value_two:
        return card_one
    elif value_two > value_one:
        return card_two
    else:
        return card_one,card_two

def value_of_ace(card_one: str, card_two: str) -> int:
    ace_value: int = value_of_card('A')
    dif: int = 10
    current_value: int = value_of_card(card_one) + value_of_card(card_two)
    if 'A' in (card_one, card_two) or (current_value + ace_value + dif) > winning_value:
        return 1
    else: return 11

def is_blackjack(card_one: str, card_two: str) -> bool:
    return ('A' in (card_one,card_two)) and (value_of_card(card_one) == 10 or value_of_card(card_two) == 10)

def can_split_pairs(card_one: str, card_two: str) -> bool:
    return value_of_card(card_one) == value_of_card(card_two)

def can_double_down(card_one: str, card_two: str) -> bool:
    totals: list[int] = [9,10,11]
    return (value_of_card(card_one) +value_of_card(card_two)) in totals
    