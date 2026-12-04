"""Reconstructed state enumeration; states are not validated antenna modes."""
from itertools import product
def switch_states(count):
    if isinstance(count, bool) or not isinstance(count, int) or not 1 <= count <= 12:
        raise ValueError("Use an integer switch count from 1 to 12")
    return list(product((0, 1), repeat=count))
