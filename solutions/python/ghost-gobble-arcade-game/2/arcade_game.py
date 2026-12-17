"""Implement the rules for Pac-Man's Ghost Gobble Arcade Game."""


def eat_ghost(power_pellet_active, touching_a_ghost):
    """Return True if Pac-Man can eat a ghost."""
    return power_pellet_active and touching_a_ghost

    
def score(touching_a_power_pellet, touching_a_dot):
    """Return True if Pac-Man touches a power pellet or a dot."""
    return touching_a_power_pellet or touching_a_dot


def lose(power_pellet_active, touching_a_ghost):
    """Return True if Pac-Man touches a ghost without an active power pellet."""
    return not power_pellet_active and touching_a_ghost


def win(eaten_all_of_the_dots, power_pellet_active, touching_a_ghost):
    """Return True if Pac-Man has eaten all dots and has not lost."""
    return eaten_all_of_the_dots and not lose(power_pellet_active, touching_a_ghost)
    
    
