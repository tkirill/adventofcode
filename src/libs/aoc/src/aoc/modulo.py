def mod1(value: int, modulus: int):
    '''Returns 1-based reminder: [1..value] instead of traditional [0..value-1].'''
    if modulus <= 0:
        raise ValueError("Modulus must be positive")
    return (value - 1) % modulus + 1


def circular_distance(start: int, end: int, modulus: int) -> int:
    """Returns the number of forward circular steps from start to end in the range [1, modulus]."""
    return mod1(end - start, modulus)
