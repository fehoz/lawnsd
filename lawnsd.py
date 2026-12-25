#!/usr/bin/env python3
"""lawnsd: grams of grass seed for a new lawn."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: area_m2, grams_per_m2."""
    return round(a*b)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: lawnsd.py area_m2 grams_per_m2")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "grams")
