#!/usr/bin/env python3
"""Exact densities of the improved 3- and 4-colourings versus the 2009 greedy constants."""
from fractions import Fraction as F
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schur_block_density import density

R3 = [(20, 1), (28, 2), (4, 1), (56, 3), (2, 1), (22, 2), (2, 1)]
R4 = [(56, 2), (76, 3), (10, 2), (150, 0), (4, 2), (60, 3), (4, 2), (364, 1), (58, 3), (144, 0), (58, 3)]


def main():
    d3 = density(R3)
    print('r=3 blocks', R3, 'sum', sum(l for l, _ in R3))
    print('  density', d3, '=1/%s' % (1 / d3), '; greedy 47/6238=1/132.72 ; improved:', d3 < F(47, 6238))
    print('  as multiple of n^2/276 (Mao et al. 2024 scale):', float(276 * d3), '(published upper 2.08)')
    d4 = density(R4)
    print('r=4 blocks', R4, 'sum', sum(l for l, _ in R4))
    print('  density', d4, '=1/%s' % (1 / d4), '; greedy ~1/963.3176 ; improved:', float(d4) < 1 / 963.3176)


if __name__ == '__main__':
    main()
