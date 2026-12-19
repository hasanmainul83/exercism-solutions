"""Meltdown Mitigation.

Functions for calculating reactor criticality, efficiency, and fail-safe status.
"""


def is_criticality_balanced(temperature, neutrons_emitted):
    """Return True if the reactor is balanced in criticality, False otherwise."""
    return temperature < 800 and neutrons_emitted > 500 and temperature * neutrons_emitted < 500000


def reactor_efficiency(voltage, current, theoretical_max_power):
    """Return the efficiency band of the reactor: 'green', 'orange', 'red', or 'black'."""
    generated_power = voltage * current
    percentage = (generated_power / theoretical_max_power) * 100

    if percentage >= 80:
        return 'green'
    elif percentage >= 60:
        return 'orange'
    elif percentage >= 30:
        return 'red'
    else:
        return 'black'


def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """Return the fail-safe status code: 'LOW', 'NORMAL', or 'DANGER'."""
    value = temperature * neutrons_produced_per_second
    minimum_value = threshold * 0.9
    maximum_value = threshold * 1.1

    if value < minimum_value:
        return 'LOW'
    elif value >= minimum_value and value <= maximum_value:
        return 'NORMAL'
    else:
        return 'DANGER'