from random import randrange


def random_ints(length, min_value, max_value):
    """Return a list of random integers in the inclusive range
    [min_value, max_value]."""
    return [randrange(min_value, max_value + 1) for _ in range(length)]

