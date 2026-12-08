#!/usr/bin/env python3
"""Exact and brute-force verification of a 3-block-colouring below 47/6238."""
from fractions import Fraction as F
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schur_block_density import density

NEW = [(20, 1), (28, 2), (4, 1), (56, 3), (2, 1), (22, 2), (2, 1)]
GREEDY = [(440, 1), (660, 2), (110, 1), (1320, 3), (55, 1), (487, 2), (47, 1)]


def count(colour):
    n = len(colour) - 1
    c = 0
    for x in range(1, n + 1):
        for y in range(x, n + 1 - x):
            if colour[x] == colour[y] == colour[x + y]:
                c += 1
    return c


def colouring(spec, k):
    colour = [None]
    for length, col in spec:
        colour.extend([col] * (length * k))
    return colour


def main():
    d = density(NEW)
    print('exact density of 20,28,4,56,2,22,2 :', d, float(1 / d))
    print('conjecture 47/6238 =', float(F(47, 6238)), ' strictly below conjecture:', d < F(47, 6238))
    for k in (1, 2, 4, 8, 16):
        colour = colouring(NEW, k)
        n = len(colour) - 1
        c = count(colour)
        print(f'n={n}: triples={c}, n^2/triples={n * n / c:.3f}, n^2/134={n * n / 134:.1f}, 47n^2/6238={47 * n * n / 6238:.1f}')
    colour = colouring(GREEDY, 1)
    n = len(colour) - 1
    c = count(colour)
    print(f'greedy n={n}: triples={c}, n^2/triples={n * n / c:.3f}')
    colour = colouring(NEW, 23)
    n = len(colour) - 1
    c = count(colour)
    print(f'new    n={n}: triples={c}, n^2/triples={n * n / c:.3f}')


if __name__ == '__main__':
    main()
