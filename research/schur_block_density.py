#!/usr/bin/env python3
"""Asymptotic density of monochromatic Schur triples for block colourings of [0,1].

A block colouring is a list of (length, colour) in order. The density is the
area of {(x,y): 0<=x<=y, x+y<=1, c(x)=c(y)=c(x+y)}, so that an n-point
colouring with the same proportions has density*n^2 + O(n) monochromatic
unordered Schur triples. Areas are exact piecewise-linear integrals.
"""
from fractions import Fraction as F
import random
import sys


def strip_rect_area(a1, a2, b1, b2, c1, c2):
    """Area of {a1<=x<=a2, b1<=y<=b2, c1<=x+y<=c2}; exact for Fractions."""
    cuts = sorted({a1, a2, c1 - b1, c1 - b2, c2 - b1, c2 - b2})
    cuts = [t for t in cuts if a1 <= t <= a2]

    def length(x):
        return max(F(0), min(b2, c2 - x) - max(b1, c1 - x))

    total = F(0)
    for lo, hi in zip(cuts, cuts[1:]):
        mid = (lo + hi) / 2
        # integrand is linear on each piece: Simpson is exact
        total += (hi - lo) * (length(lo) + 4 * length(mid) + length(hi)) / 6
    return total


def blocks(spec):
    total = sum(length for length, _ in spec)
    out, pos = [], F(0)
    for length, colour in spec:
        nxt = pos + F(length) / total
        out.append((pos, nxt, colour))
        pos = nxt
    return out


def density(spec):
    bl = blocks(spec)
    ordered = F(0)
    for a1, a2, ca in bl:
        for b1, b2, cb in bl:
            if cb != ca:
                continue
            for c1, c2, cc in bl:
                if cc == ca:
                    ordered += strip_rect_area(a1, a2, b1, b2, c1, c2)
    return ordered / 2


def thanatipanonda_r3():
    return [(F(1), 1), (F(3, 2), 2), (F(1, 4), 1), (F(3), 3), (F(1, 8), 1),
            (F(487, 440), 2), (F(47, 440), 1)]


def local_search(colours, nblocks, rng, rounds=4000, scale=0.05):
    spec = [(F(rng.randint(1, 40)), rng.randrange(colours)) for _ in range(nblocks)]
    best = density(spec)
    for step in range(rounds):
        cand = list(spec)
        i = rng.randrange(nblocks)
        if rng.random() < 0.8:
            delta = F(rng.randint(-20, 20), 400)
            new_len = max(F(1, 1000), cand[i][0] * (1 + delta))
            cand[i] = (new_len, cand[i][1])
        else:
            cand[i] = (cand[i][0], rng.randrange(colours))
        value = density(cand)
        if value < best:
            spec, best = cand, value
    return best, spec


def main():
    print('r=1 single block:', density([(1, 1)]), '(expect 1/4)')
    two = [(F(1), 1), (F(3, 2), 2), (F(1, 4), 1)]
    print('r=2 Robertson-Zeilberger blocks:', density(two), '(expect 1/22)')
    three = density(thanatipanonda_r3())
    print('r=3 Thanatipanonda greedy blocks:', three, float(1 / three), '(paper: 47/6238, 1/132.7234)')
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    overall = three
    for nblocks in (7, 9, 11, 13):
        for trial in range(3):
            best, spec = local_search(3, nblocks, rng)
            flag = ' <-- better than conjecture' if best < three else ''
            print(f'blocks={nblocks} trial={trial}: density={float(best):.8f} 1/density={float(1/best):.4f}{flag}')
            if best < overall:
                overall = best
                print('   spec:', [(str(l), c) for l, c in spec])
    print('best found:', overall, float(1 / overall))


if __name__ == '__main__':
    main()
