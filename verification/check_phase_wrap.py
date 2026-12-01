#!/usr/bin/env python3
"""Check the finite constructions behind the one-probe error exponent."""

import math
from fractions import Fraction


def majority_error(probabilities):
    """Poisson-binomial majority error for independent correct-vote probabilities."""
    counts = [1.0]
    for probability in probabilities:
        updated = [0.0] * (len(counts) + 1)
        for votes, mass in enumerate(counts):
            updated[votes] += mass * (1 - probability)
            updated[votes + 1] += mass * probability
        counts = updated
    rounds = len(probabilities)
    middle = rounds // 2
    tie = counts[middle] / 2 if rounds % 2 == 0 else counts[middle]
    return math.fsum(counts[:middle]) + tie


def check_recent_votes(gap, slope, horizon, delay):
    duration = 1 / gap
    rounds = math.floor(gap * min(horizon, gap / (8 * slope)))
    probabilities = []
    for shot in range(rounds):
        # For the positive class, the lower Lipschitz envelope is attainable
        # simultaneously on all these intervals.
        center = delay + (shot + 0.5) * duration
        phase_low = duration * (gap / 2 - slope * center)
        phase_high = duration * (gap / 2 + slope * center)
        assert 1 / 8 - 1e-12 <= phase_low <= phase_high <= 7 / 8 + 1e-12
        probabilities.append((1 + math.sin(phase_low)) / 2)
    error = majority_error(probabilities)
    assert error <= min(0.5, math.exp(-rounds * math.sin(1 / 8) ** 2 / 2))
    scale = gap * min(horizon, gap / slope)
    assert scale < 16 or rounds >= scale / 16
    return rounds, error


def check_hard_ramps(gap, slope, horizon, delay):
    support = gap / (2 * slope)
    stop = min(horizon, support)
    action = stop - stop**2 / (2 * support)
    endpoint_areas = [(0.0, 1.0), (stop, 1 - stop / support)]
    area_from_trapezoid = stop * (endpoint_areas[0][1] + endpoint_areas[1][1]) / 2
    assert math.isclose(action, area_from_trapezoid, rel_tol=1e-14)
    relevant_time = min(horizon, gap / slope)
    assert relevant_time / 4 <= action <= relevant_time

    for sign in (1, -1):
        for coefficient in (3 / 8, 7 / 16, 1 / 2):
            amplitude = sign * gap * coefficient
            ages = [0, delay, delay + stop]
            frequencies = [sign * gap / 2, amplitude, amplitude * (1 - stop / support)]
            if horizon > stop:
                ages.append(delay + horizon)
                frequencies.append(0.0)
            for index in range(1, len(ages)):
                assert abs(frequencies[index] - frequencies[index - 1]) <= (
                    slope * (ages[index] - ages[index - 1]) + 1e-12
                )


def check_lagrange_weights():
    point = Fraction(-1, 2)
    for count in (2, 3, 5, 8, 16, 24):
        nodes = [Fraction(3, 8) + Fraction(j, 8 * (count - 1)) for j in range(count)]
        weights = [
            math.prod((point - other) / (node - other) for other in nodes if other != node)
            for node in nodes
        ]
        assert sum(weights) == 1
        assert sum(abs(weight) for weight in weights) <= (
            (16 * (count - 1)) ** (count - 1) / math.factorial(count - 1)
        )
        for degree in range(count):
            assert sum(weight * node**degree for weight, node in zip(weights, nodes)) == (
                point**degree
            )


def check_controlled_response():
    first_action, second_action = 0.43, 0.71
    pulse_angle = 0.9
    positive_weight = (1 + math.cos(pulse_angle)) / 2
    negative_weight = (1 - math.cos(pulse_angle)) / 2
    total_action = first_action + second_action
    difference = second_action - first_action

    for index in range(-20, 21):
        amplitude = index / 12
        first_phase = first_action * amplitude
        second_phase = second_action * amplitude
        # Apply longitudinal evolution, an X rotation, and longitudinal
        # evolution to the Bloch vector (1, 0, 0).
        x = math.cos(first_phase)
        y = math.sin(first_phase) * math.cos(pulse_angle)
        y = x * math.sin(second_phase) + y * math.cos(second_phase)
        spectral_y = (
            positive_weight * math.sin(total_action * amplitude)
            + negative_weight * math.sin(difference * amplitude)
        )
        assert math.isclose(y, spectral_y, abs_tol=1e-14)
        for degree in range(1, 9):
            shift = degree * math.pi / 2
            derivative = (
                positive_weight * total_action**degree * math.sin(total_action * amplitude + shift)
                + negative_weight * difference**degree * math.sin(difference * amplitude + shift)
            ) / 2
            assert abs(derivative) <= total_action**degree


def main():
    for gap, slope, horizon, delay in (
        (32, 1, 2, 4),
        (32, 1, 2, 8),
        (32, 1, 12, 6),
        (32, 1, 40, 6),
        (8, 2, 0.7, 0.5),
    ):
        check_hard_ramps(gap, slope, horizon, delay)
        check_recent_votes(gap, slope, horizon, delay)
    check_lagrange_weights()
    check_controlled_response()
    rounds, error = check_recent_votes(32, 1, 40, 6)
    print("Passed ramp, interpolation, controlled-response, and short Ramsey checks.")
    print(f"Worked example: {rounds} rounds, worst-case majority error {error:.12g}.")


if __name__ == "__main__":
    main()
