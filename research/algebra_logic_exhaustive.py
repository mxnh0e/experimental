"""Small exhaustive cross-checks for the algebra/logic research note.

No external packages or randomness are required. Run with Python 3.
"""
from fractions import Fraction
from itertools import product


def subset_counts_bruteforce(items, modulus):
    counts = [0] * modulus
    for mask in range(1 << len(items)):
        counts[sum(items[i] for i in range(len(items)) if mask >> i & 1) % modulus] += 1
    return counts


def subset_counts_dp(items, modulus):
    counts = [0] * modulus
    counts[0] = 1
    for a in items:
        old = counts[:]
        for r in range(modulus):
            counts[r] = old[r] + old[(r - a) % modulus]
    return counts


def subset_counts_polynomial(items, modulus):
    # Multiply by (1 + x**a) in the quotient ring Z[x]/(x**m - 1).
    coeff = [0] * modulus
    coeff[0] = 1
    for a in items:
        out = coeff[:]
        for r, c in enumerate(coeff):
            out[(r + a) % modulus] += c
        coeff = out
    return coeff


def run_subset_checks():
    checked = 0
    for n in range(6):
        for items in product(range(4), repeat=n):
            for modulus in range(2, 8):
                brute = subset_counts_bruteforce(items, modulus)
                assert subset_counts_dp(items, modulus) == brute
                assert subset_counts_polynomial(items, modulus) == brute
                checked += 1
    # A tempting but false invariant: reachable residues need not be a subgroup.
    counterexample = subset_counts_dp([1], 7)
    assert [i for i, c in enumerate(counterexample) if c] == [0, 1]
    return checked, counterexample


def run_probability_checks():
    # Event: a binary sequence of length n has a run of k consecutive 1s.
    # Forward probability DP tracks the current run length; brute force sums paths.
    checked = 0
    p = Fraction(2, 5)
    for n in range(9):
        for k in range(1, 5):
            states = [Fraction(0) for _ in range(k)]
            states[0] = 1
            hit = Fraction(0)
            for _ in range(n):
                nxt = [Fraction(0) for _ in range(k)]
                for run, mass in enumerate(states):
                    nxt[0] += mass * (1 - p)
                    if run + 1 == k:
                        hit += mass * p
                    else:
                        nxt[run + 1] += mass * p
                states = nxt
            brute = Fraction(0)
            for seq in product((0, 1), repeat=n):
                if any(all(seq[j:j+k]) for j in range(max(0, n-k+1))):
                    ones = sum(seq)
                    brute += p**ones * (1-p)**(n-ones)
            assert hit == brute, (n, k, hit, brute)
            checked += 1
    return checked


if __name__ == "__main__":
    modular_cases, counterexample = run_subset_checks()
    probability_cases = run_probability_checks()
    print(f"modular subset-sum instances cross-checked: {modular_cases}")
    print(f"probability instances cross-checked: {probability_cases}")
    print("counterexample to 'reachable residues form a subgroup': modulus 7, items [1], reachable {0,1}")
    print("all exact integer/Fraction comparisons passed")
