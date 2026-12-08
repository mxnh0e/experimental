#!/usr/bin/env python3
"""Float local search over block 3-colourings; exact re-check of the best with Fractions."""
import random, sys
from fractions import Fraction as F
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schur_block_density import density as exact_density, thanatipanonda_r3


def strip_rect_area(a1, a2, b1, b2, c1, c2):
    cuts = sorted({a1, a2, c1 - b1, c1 - b2, c2 - b1, c2 - b2})
    cuts = [t for t in cuts if a1 <= t <= a2]
    def length(x):
        return max(0.0, min(b2, c2 - x) - max(b1, c1 - x))
    total = 0.0
    for lo, hi in zip(cuts, cuts[1:]):
        total += (hi - lo) * (length(lo) + 4 * length((lo + hi) / 2) + length(hi)) / 6
    return total


def density(lengths, colours):
    total = sum(lengths)
    bl, pos = [], 0.0
    for l, c in zip(lengths, colours):
        bl.append((pos, pos + l / total, c)); pos += l / total
    s = 0.0
    for a1, a2, ca in bl:
        for b1, b2, cb in bl:
            if cb != ca: continue
            for c1, c2, cc in bl:
                if cc == ca:
                    s += strip_rect_area(a1, a2, b1, b2, c1, c2)
    return s / 2


def search(rng, nblocks, rounds, target, r=3):
    lengths = [rng.uniform(0.2, 2) for _ in range(nblocks)]
    colours = [rng.randrange(r) for _ in range(nblocks)]
    best = density(lengths, colours)
    scale = 0.3
    for step in range(rounds):
        L, C = list(lengths), list(colours)
        i = rng.randrange(nblocks)
        u = rng.random()
        if u < 0.75:
            L[i] = max(1e-4, L[i] * (1 + rng.gauss(0, scale)))
        elif u < 0.9:
            C[i] = rng.randrange(r)
        else:
            j = rng.randrange(nblocks); L[i], L[j] = L[j], L[i]; C[i], C[j] = C[j], C[i]
        v = density(L, C)
        if v < best:
            lengths, colours, best = L, C, v
        if step % 2000 == 1999:
            scale = max(0.01, scale * 0.7)
    return best, lengths, colours


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    r = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    rng = random.Random(seed)
    # Thanatipanonda 2009 greedy constants: r=2 1/22, r=3 47/6238, r=4 1/963.3176, r=5 1/7610.0730
    target = {2: 1 / 22, 3: 47 / 6238, 4: 1 / 963.3176, 5: 1 / 7610.0730}[r]
    print(f'target (Thanatipanonda r={r}): {target:.10f}  1/target={1/target:.4f}', flush=True)
    overall = (1.0, None, None)
    sizes = {2: (3, 4, 5), 3: (7, 8, 9, 11, 13, 15), 4: (15, 17, 19, 21), 5: (31, 35, 39)}[r]
    for nblocks in sizes:
        for trial in range(2):
            best, L, C = search(rng, nblocks, rounds, target, r)
            tag = '  <-- BELOW CONJECTURE' if best < target - 1e-12 else ''
            print(f'blocks={nblocks} trial={trial}: {best:.10f} 1/d={1/best:.4f}{tag}', flush=True)
            if best < overall[0]:
                overall = (best, L, C)
    best, L, C = overall
    print('best float:', best, 1 / best)
    print('colours:', C)
    print('lengths:', [round(x / sum(L), 6) for x in L])
    ex = exact_density([(F(round(x / sum(L), 6)).limit_denominator(10**6), c) for x, c in zip(L, C)])
    print('exact recheck of rounded best:', ex, float(1 / ex), 'below greedy constant' if float(ex) < target else 'not below')


if __name__ == '__main__':
    main()
