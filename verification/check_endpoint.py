#!/usr/bin/env python3
"""Reproduce finite checks for endpoint drift calibration."""

import argparse
import cmath
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Window:
    duration: float
    action: float
    phase_low: float
    phase_high: float


def latest_window(gap, slope, horizon, delay=0.0):
    """Return the clipped action and the positive-hypothesis phase interval."""
    parameters = (gap, slope, horizon, delay)
    if not all(map(math.isfinite, parameters)) or min(parameters) < 0:
        raise ValueError("the gap, slope, horizon, and delay must be finite and nonnegative")

    effective_gap = max(0.0, gap - 2 * slope * delay)
    duration = min(horizon, effective_gap / (2 * slope)) if slope else horizon
    action = duration * (effective_gap - slope * duration)
    upper = duration * (gap + 2 * slope * delay + slope * duration) / 2
    return Window(duration, action, action / 2, upper)


def single_success(gap, window):
    """Return the single-probe value on the stated nonwrapping domain."""
    if gap * window.duration > math.pi:
        raise ValueError("the single-probe theorem here requires gap × duration ≤ pi")
    return (1 + math.sin(window.phase_low)) / 2


def grouped_design(probes, group_size, slope, horizon):
    """Invert the clipped action for a finite no-delay majority design."""
    if not 1 <= group_size <= probes:
        raise ValueError("require 1 ≤ group size ≤ number of probes")
    if not math.isfinite(slope) or not math.isfinite(horizon) or slope < 0 or horizon <= 0:
        raise ValueError("require a finite nonnegative slope and finite positive horizon")

    groups = probes // group_size
    target_phase = min(math.pi / 4, 2 / math.sqrt(groups))
    action = 2 * target_phase / group_size
    if action <= slope * horizon**2:
        gap = 2 * math.sqrt(slope * action)
    else:
        gap = action / horizon + slope * horizon
    return gap, groups, target_phase


def majority_success(groups, probability):
    """Evaluate the binomial tail with a fair tie in logarithmic arithmetic."""
    log_p = math.log(probability)
    log_q = math.log1p(-probability)
    half = groups // 2
    log_term = math.log(math.comb(groups, half)) + half * log_p + (groups - half) * log_q

    def terms():
        current = log_term
        if groups % 2 == 0:
            yield math.exp(current) / 2
        for votes in range(half, groups):
            current += math.log((groups - votes) / (votes + 1)) + log_p - log_q
            yield math.exp(current)

    return math.fsum(terms())


def cnot_from_first(state, target):
    target_mask = 1 << target
    for label in range(1, len(state), 2):
        if label & target_mask == 0:
            other = label ^ target_mask
            state[label], state[other] = state[other], state[label]


def ramsey_state(phase, group_size):
    """Simulate GHZ preparation, local phase gates, and inverse fanout."""
    state = [0j] * (1 << group_size)
    state[0] = state[1] = 1 / math.sqrt(2)
    for target in range(1, group_size):
        cnot_from_first(state, target)
    for label, amplitude in enumerate(state):
        # R_Z(phi) on every qubit contributes exp[i phi (weight - size/2)].
        state[label] = amplitude * cmath.exp(1j * phase * (label.bit_count() - group_size / 2))
    for target in reversed(range(1, group_size)):
        cnot_from_first(state, target)
    return state


def ramsey_probability(phase, group_size):
    state = ramsey_state(phase, group_size)
    # Applying S† and H to the first sensor maps its +Y result to the Z bit 0.
    return math.fsum(
        abs(state[label] - 1j * state[label + 1]) ** 2 / 2
        for label in range(0, len(state), 2)
    )


def integrate_trapezoids(function, duration, steps=2048):
    step = duration / steps
    return step * (
        (function(0.0) + function(duration)) / 2
        + math.fsum(function(index * step) for index in range(1, steps))
    )


def check_close(actual, expected, description, *, tolerance=1e-11):
    if not math.isclose(actual, expected, rel_tol=0.0, abs_tol=tolerance):
        raise AssertionError(f"{description}: expected {expected:.14g}, obtained {actual:.14g}")


def check_window(gap, slope, horizon, delay):
    window = latest_window(gap, slope, horizon, delay)
    closest = lambda age: max(0.0, gap / 2 - slope * (delay + age))
    highest = lambda age: gap / 2 + slope * (delay + age)
    # The two clipped histories meet outside the informative interval.
    difference = integrate_trapezoids(lambda age: 2 * closest(age), horizon)
    mesh_error = slope * (horizon / 2048) ** 2
    check_close(difference, window.action, "area of the closest pair", tolerance=mesh_error + 1e-11)
    check_close(
        integrate_trapezoids(closest, window.duration),
        window.phase_low,
        "closest integrated phase",
    )
    check_close(
        integrate_trapezoids(highest, window.duration),
        window.phase_high,
        "largest integrated phase",
    )

    # This family has bounded derivative since |linear| + |curved| ≤ 1.
    reference_age = max(1.0, delay + horizon)
    for linear, curved in [(-1, 0), (1, 0), (0, 0), (-0.3, 0.5), (0.4, -0.5)]:
        def rate(age):
            total_age = delay + age
            return gap / 2 + slope * (
                linear * total_age + curved * total_age**2 / (2 * reference_age)
            )

        phase = integrate_trapezoids(rate, window.duration)
        if not window.phase_low - 1e-11 <= phase <= window.phase_high + 1e-11:
            raise AssertionError("a Lipschitz test history lies outside the phase interval")

    if gap * window.duration > math.pi:
        return
    value = single_success(gap, window)
    grid_success = min(
        ramsey_probability(
            window.phase_low + (window.phase_high - window.phase_low) * index / 100,
            1,
        )
        for index in range(101)
    )
    check_close(grid_success, value, "single-probe Ramsey worst case on the arc")
    near = ramsey_probability(window.phase_low, 1)
    reflected = 1 - ramsey_probability(-window.phase_low, 1)
    positive = ramsey_state(window.phase_low, 1)
    negative = ramsey_state(-window.phase_low, 1)
    trace_distance = abs(positive[0] * negative[1] - positive[1] * negative[0])
    distance_bound = (1 + trace_distance) / 2
    check_close((near + reflected) / 2, distance_bound, "closest-pair Helstrom attainment")


def check_group_distance():
    for sizes in [(1, 1, 1), (1, 2, 3), (4,)]:
        for action in (0.0, 0.1, 0.6, 2.0):
            plus, minus = [1 + 0j], [1 + 0j]
            for size in sizes:
                plus = [a * b for a in plus for b in ramsey_state(action / 2, size)[:2]]
                minus = [a * b for a in minus for b in ramsey_state(-action / 2, size)[:2]]
            distance_squared = math.fsum(
                abs(plus[i] * minus[j] - plus[j] * minus[i]) ** 2
                for i in range(len(plus))
                for j in range(i + 1, len(plus))
            )
            expected = 1 - math.prod(math.cos(size * action / 2) ** 2 for size in sizes)
            check_close(distance_squared, expected, "product-group trace distance")
            if distance_squared > action**2 * sum(sizes) * max(sizes) / 4 + 1e-11:
                raise AssertionError("the product distance exceeds the group converse bound")


def check_group(probes, group_size, slope, horizon):
    gap, groups, phase = grouped_design(probes, group_size, slope, horizon)
    target_action = 2 * phase / group_size
    for gap_multiplier in (1, 2, 100):
        supplied_gap = gap * gap_multiplier
        latest = latest_window(supplied_gap, slope, horizon)
        # Stable form of the smaller root of L h² - δ h + 2a/k = 0.
        discriminant = max(0.0, supplied_gap**2 - 4 * slope * target_action)
        exposure = 2 * target_action / (supplied_gap + math.sqrt(discriminant))
        window = latest_window(supplied_gap, slope, exposure)
        check_close(window.duration, exposure, "duration in the monotone part of the action")
        check_close(window.action, target_action, "inversion of the target group action")
        if not 0 < exposure <= latest.duration + 1e-11:
            raise AssertionError("the selected exposure exceeds the latest-window limit")
        if group_size * supplied_gap * exposure > math.pi + 1e-11:
            raise AssertionError("the chosen GHZ phase wraps outside the certified domain")
        check_close(
            min(math.sin(group_size * window.phase_low), math.sin(group_size * window.phase_high)),
            math.sin(phase),
            "worst GHZ confidence at the chosen exposure",
        )
    success = majority_success(groups, (1 + math.sin(phase)) / 2)
    if success < 2 / 3:
        raise AssertionError("the exact binomial vote falls below the stated confidence")
    scale = max(math.sqrt(slope) / (probes * group_size) ** 0.25, 1 / (horizon * math.sqrt(probes * group_size)))
    if not scale / 2 <= gap <= 8 * scale:
        raise AssertionError("the finite construction falls outside the checked scaling constants")


def check_affine_detector():
    """Check fixed-window circular phases with visibility and an affine binary report."""
    gain, visibility, bias = 0.73, 0.65, -0.19
    for center, radius in [(0.6, 0.2), (3.0, 0.3), (3.6, 0.1), (5.9, 0.13), (8.0, 0.6), (8.0, 1.8)]:
        distance = math.acos(math.cos(2 * center))
        half_gap = max(0.0, distance - 2 * radius) / 2
        expected = (1 + gain * visibility * math.sin(half_gap)) / 2
        center_phase = abs(math.remainder(center, math.tau))
        if distance <= 2 * radius:
            common_phase = 0.0 if center_phase <= math.pi / 2 else math.pi
            for arc_center in (center, -center):
                if abs(math.remainder(common_phase - arc_center, math.tau)) > radius + 1e-11:
                    raise AssertionError("the circular arcs should share the displayed phase")
            check_close(expected, 0.5, "overlap gives a random-guess value")
            continue
        sign = math.copysign(1.0, math.sin(center))
        positive_rates = []
        negative_rates = []
        for index in range(101):
            offset = radius * (2 * index / 100 - 1)
            positive_rates.append((1 + bias + gain * visibility * sign * math.sin(center + offset)) / 2)
            negative_rates.append((1 + bias + gain * visibility * sign * math.sin(-center + offset)) / 2)
        actual = (min(positive_rates) + 1 - max(negative_rates)) / 2
        check_close(actual, expected, "circular arc attainment with affine readout")


def check_phase_diffusion(cases):
    for gap, slope, horizon, delay in cases:
        effective_gap = max(0.0, gap - 2 * slope * delay)
        duration = latest_window(gap, slope, horizon, delay).duration
        squared_norm = duration * (
            effective_gap**2 - 2 * effective_gap * slope * duration + 4 * (slope * duration)**2 / 3
        )
        integral = integrate_trapezoids(
            lambda age: max(0.0, gap - 2 * slope * (delay + age)) ** 2, horizon,
        )
        tolerance = 2 * horizon * (slope * horizon / 2048) ** 2
        check_close(integral, squared_norm, "squared norm of the Gaussian drift separation",
                    tolerance=tolerance + 1e-11)
        scale = effective_gap**2 * duration
        if not scale / 3 - 1e-11 <= squared_norm <= scale + 1e-11:
            raise AssertionError("the squared separation falls outside the stated bounds")

    for bias, gain in [(-0.7, 0.3), (-0.19, 0.73), (0, 1), (0.4, 0.5), (1, 0)]:
        offset_probability = (1 + bias) / 2
        attenuation = 1 / (1 + abs(bias))
        relabel_plus = 0.5 + attenuation * (1 - offset_probability)
        relabel_minus = 0.5 - attenuation * offset_probability
        if not 0 <= relabel_minus <= relabel_plus <= 1:
            raise AssertionError("the offset-removal probabilities are invalid")
        for quadrature in (-1, -0.4, 0, 0.6, 1):
            reported_plus = (1 + bias + gain * quadrature) / 2
            corrected_plus = reported_plus * relabel_plus + (1 - reported_plus) * relabel_minus
            check_close(2 * corrected_plus - 1, attenuation * gain * quadrature,
                        "offset removal and residual gain")


def run_checks():
    cases = [
        (2.0, 1.0, 0.3, 0.0),
        (2.0, 1.0, 1.4, 0.2),
        (2.0, 1.0, 0.5, 1.0),
        (2.0, 1.0, 1.0, 1.3),
        (1.2, 0.0, 0.8, 5.0),
        (1.2, 0.0, 0.0, 0.0),
        (0.0, 0.3, 0.8, 0.0),
        (math.pi, 0.0, 1.0, 0.0),
        (5.0, 0.0, 1.0, 0.0),
    ]
    for parameters in cases:
        check_window(*parameters)
    for group_size in range(1, 6):
        for phase in (-1.0, -0.2, 0.0, 0.17, 0.9, math.pi):
            check_close(
                ramsey_probability(phase, group_size),
                (1 + math.sin(group_size * phase)) / 2,
                "GHZ gate simulation",
            )
    for groups in (1, 2, 6, 7, 32, 256):
        for group_size in (1, 2, 7):
            for slope, horizon in [(0.0, 0.7), (0.3, 4.0), (0.3, 0.01), (8.0, 2.0)]:
                check_group(groups * group_size + group_size - 1, group_size, slope, horizon)
    check_group_distance()
    check_affine_detector()
    check_phase_diffusion(cases)
    print("Passed endpoint action, Ramsey circuit, grouped vote, readout, and phase-diffusion checks.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command")
    single = commands.add_parser("single", help="display the ideal single-probe window")
    single.add_argument("--gap", type=float, required=True)
    single.add_argument("--slope", type=float, required=True)
    single.add_argument("--horizon", type=float, required=True)
    single.add_argument("--delay", type=float, default=0.0)
    grouped = commands.add_parser("grouped", help="display a no-delay GHZ majority design")
    grouped.add_argument("--probes", type=int, required=True)
    grouped.add_argument("--group-size", type=int, required=True)
    grouped.add_argument("--slope", type=float, required=True)
    grouped.add_argument("--horizon", type=float, required=True)
    args = parser.parse_args()

    try:
        if args.command == "single":
            window = latest_window(args.gap, args.slope, args.horizon, args.delay)
            success = single_success(args.gap, window)
            print(f"duration = {window.duration:.12g}")
            print(f"action = {window.action:.12g}")
            print(f"positive phase arc = [{window.phase_low:.12g}, {window.phase_high:.12g}]")
            print(f"worst-pair success = {success:.12g}")
        elif args.command == "grouped":
            gap, groups, phase = grouped_design(args.probes, args.group_size, args.slope, args.horizon)
            probability = (1 + math.sin(phase)) / 2
            print(f"designed gap = {gap:.12g}")
            print(f"groups = {groups}")
            print(f"minimum group phase = {phase:.12g}")
            print(f"minimum majority success = {majority_success(groups, probability):.12g}")
        else:
            run_checks()
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
