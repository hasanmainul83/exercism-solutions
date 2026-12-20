"""Functions for calculating card values and hands in Blackjack."""


def value_of_card(card):
    """Return the numerical value of the given card."""
    if card == 'J' or card == 'Q' or card == 'K':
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
    if card_one == 'A' or card_two == 'A':
        return 1

    hand_value = value_of_card(card_one) + value_of_card(card_two)

    if hand_value + 11 <= 21:
        return 11
    return 1


def is_blackjack(card_one, card_two):
    """Return True if the hand is a blackjack (an Ace and a ten-card)."""
    has_ace = card_one == 'A' or card_two == 'A'
    has_ten_card = (
        card_one == '10' or card_one == 'J' or card_one == 'Q' or card_one == 'K'
        or card_two == '10' or card_two == 'J' or card_two == 'Q' or card_two == 'K'
    )
    return has_ace and has_ten_card


def can_split_pairs(card_one, card_two):
    """Return True if both cards have the same value and can be split."""
    return value_of_card(card_one) == value_of_card(card_two)


def can_double_down(card_one, card_two):
    """Return True if the two-card hand totals 9, 10, or 11."""
    hand_value = value_of_card(card_one) + value_of_card(card_two)
    return hand_value == 9 or hand_value == 10 or hand_value == 11