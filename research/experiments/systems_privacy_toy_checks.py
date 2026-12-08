#!/usr/bin/env python3
"""Exact-sized sanity checks for the systems/privacy research screen.

No third-party packages or data. This is a finite toy counterexample, not a
proof of a general privacy claim or a performance benchmark.
"""
from math import exp, isclose


def conditional_geometric(count, maximum, ratio):
    weights = [ratio ** abs(output - count) for output in range(maximum + 1)]
    total = sum(weights)
    return [weight / total for weight in weights]


def clamped_geometric(count, maximum, ratio):
    # Sum the infinite tails analytically after clamping to the endpoints.
    normalizer = (1 - ratio) / (1 + ratio)
    probabilities = [0.0] * (maximum + 1)
    probabilities[0] = ratio**count / (1 + ratio)
    probabilities[maximum] = ratio ** (maximum - count) / (1 + ratio)
    for output in range(1, maximum):
        probabilities[output] = normalizer * ratio ** abs(output - count)
    return probabilities


def max_neighbor_ratio(distributions):
    largest = 1.0
    for left, right in zip(distributions, distributions[1:]):
        for p, q in zip(left, right):
            assert p > 0 and q > 0
            largest = max(largest, p / q, q / p)
    return largest


def partition_exposure(partition_ticks, reads_per_tick=1):
    """A remote write is invisible throughout a partition of this duration."""
    return partition_ticks * reads_per_tick


def main():
    maximum = 2
    epsilon = 1.0
    ratio = exp(-epsilon)

    conditional = [
        conditional_geometric(count, maximum, ratio)
        for count in range(maximum + 1)
    ]
    conditional_ratio = max_neighbor_ratio(conditional)
    assert conditional_ratio > exp(epsilon)
    assert isclose(conditional_ratio, 3.138794313179069, rel_tol=1e-12)

    clamped = [
        clamped_geometric(count, maximum, ratio)
        for count in range(maximum + 1)
    ]
    clamped_ratio = max_neighbor_ratio(clamped)
    assert clamped_ratio <= exp(epsilon) + 1e-12
    assert isclose(clamped_ratio, exp(epsilon), rel_tol=1e-12)

    exposure = partition_exposure(partition_ticks=20)
    assert exposure == 20

    print(f"domain=[0,{maximum}], epsilon={epsilon}, geometric ratio={ratio:.9f}")
    print(f"conditioned-with-original-calibration max adjacent ratio: {conditional_ratio:.9f} > exp(epsilon)={exp(epsilon):.9f}")
    print(f"clamped geometric max adjacent ratio: {clamped_ratio:.9f} <= exp(epsilon)")
    print(f"one remote write + 20-tick partition: {exposure} stale reads before healing (at 1 read/tick)")
    print("all toy assertions passed")


if __name__ == "__main__":
    main()
