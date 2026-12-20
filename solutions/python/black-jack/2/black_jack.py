"""Functions for calculating card values and hands in Blackjack."""


def value_of_card(card):
    """Return the numerical value of the given card."""
    if card in ('J', 'Q', 'K'):
        return 10
    if card == 'A':
        return 1
    return int(card)


def higher_card(card_one, card_two):
    """Return the higher card, or both cards if they have equal value."""
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)

    if value_one > value_two:
        return card_one
    if value_two > value_one:
        return card_two
    return card_one, card_two


def value_of_ace(card_one, card_two):
    """Return the value of an upcoming ace: 1 or 11, without going over 21."""
    if 'A' in (card_one, card_two):
        return 1

    hand_value = value_of_card(card_one) + value_of_card(card_two)

    if hand_value + 11 <= 21:
        return 11
    return 1


def is_blackjack(card_one, card_two):
    """Return True if the hand is a blackjack (an Ace and a ten-card)."""
    has_ace = 'A' in (card_one, card_two)
    ten_cards = ('10', 'J', 'Q', 'K')
    has_ten_card = card_one in ten_cards or card_two in ten_cards
    return has_ace and has_ten_card


def can_split_pairs(card_one, card_two):
    """Return True if both cards have the same value and can be split."""
    return value_of_card(card_one) == value_of_card(card_two)


def can_double_down(card_one, card_two):
    """Return True if the two-card hand totals 9, 10, or 11."""
    hand_value = value_of_card(card_one) + value_of_card(card_two)
    return hand_value in (9, 10, 11)