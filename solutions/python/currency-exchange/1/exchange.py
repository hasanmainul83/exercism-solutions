"""Functions for calculating currency exchanges and banknotes."""


def exchange_money(budget, exchange_rate):
    """Convert the budget into foreign currency using the exchange rate."""
    return budget / exchange_rate


def get_change(budget, exchanging_value):
    """Calculate how much money is left after exchanging."""
    return budget - exchanging_value


def get_value_of_bills(denomination, number_of_bills):
    """Calculate the total value of the bills received."""
    return denomination * number_of_bills


def get_number_of_bills(amount, denomination):
    """Find how many whole bills fit into the given amount."""
    return int(amount / denomination)


def get_leftover_of_bills(amount, denomination):
    """Find the money left after giving out whole bills."""
    return amount % denomination


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """Calculate how much foreign currency can be exchanged into whole bills."""
    spread_decimal = spread / 100
    exchange_fee = exchange_rate * spread_decimal
    actual_rate = exchange_rate + exchange_fee

    exchanged_amount = budget / actual_rate
    number_of_bills = int(exchanged_amount / denomination)

    return number_of_bills * denomination