"""Educational computational examples for Feedback Control.

Concept ID: robotics.fundamentals.feedback-control
Version: 0.1.0
Scope: Abstract scalar discrete-time feedback recurrences, stability regime
classification, sensor bias steady-state offset, mathematical saturation,
conceptual discrete PID terms, and bounded 1D integer grid feedback.
Strictly non-operational; excludes physical controller tuning or hardware loops.
"""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Sequence

MAX_STEPS = 500


def _validate_finite_number(value: object, name: str) -> float:
    """Validate that value is a real finite number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def _validate_int(value: object, name: str) -> int:
    """Validate that value is an integer (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer, got {type(value).__name__}.")
    return value


def compute_error(reference: float, observed_state: float) -> float:
    """Compute scalar tracking error e = r - y."""
    r = _validate_finite_number(reference, "reference")
    y = _validate_finite_number(observed_state, "observed_state")
    return r - y


def classify_scalar_feedback_regime(gain_kp: float) -> str:
    """Classify the exact stability regime of x_{k+1} = x_k + K_p * (r - x_k)."""
    kp = _validate_finite_number(gain_kp, "gain_kp")
    if kp < 0.0:
        return "monotonic_divergence_positive_feedback"
    if kp == 0.0:
        return "marginal_stasis"
    if kp < 1.0:
        return "monotonic_convergence"
    if kp == 1.0:
        return "deadbeat_convergence"
    if kp < 2.0:
        return "damped_oscillation"
    if kp == 2.0:
        return "sustained_oscillation"
    return "oscillatory_divergence"


def simulate_scalar_feedback(
    initial_state: float,
    reference: float,
    gain_kp: float,
    steps: int,
    sensor_bias: float = 0.0,
    max_action: Optional[float] = None,
) -> Dict[str, object]:
    """Simulate a bounded scalar discrete-time proportional feedback recurrence."""
    x = _validate_finite_number(initial_state, "initial_state")
    r = _validate_finite_number(reference, "reference")
    kp = _validate_finite_number(gain_kp, "gain_kp")
    b = _validate_finite_number(sensor_bias, "sensor_bias")
    n = _validate_int(steps, "steps")
    if n < 0 or n > MAX_STEPS:
        raise ValueError(f"steps must be between 0 and {MAX_STEPS}, got {n}.")
    if max_action is not None:
        u_lim = _validate_finite_number(max_action, "max_action")
        if u_lim < 0.0:
            raise ValueError(f"max_action must be non-negative, got {u_lim}.")
    else:
        u_lim = None

    states: List[float] = [x]
    observations: List[float] = []
    errors: List[float] = []
    actions: List[float] = []

    for _ in range(n):
        y = x + b
        e = r - y
        u = kp * e
        if u_lim is not None:
            u = min(u_lim, max(-u_lim, u))
        x = x + u
        if not math.isfinite(x):
            raise OverflowError("Scalar feedback recurrence overflowed finite bounds.")
        observations.append(y)
        errors.append(e)
        actions.append(u)
        states.append(x)

    return {
        "states": states,
        "observations": observations,
        "errors": errors,
        "actions": actions,
        "final_state": x,
    }


def analytical_scalar_feedback_state(
    initial_state: float,
    reference: float,
    gain_kp: float,
    step_k: int,
) -> float:
    """Evaluate closed-form ideal proportional recurrence x_k = r + (1 - K_p)^k (x_0 - r)."""
    x0 = _validate_finite_number(initial_state, "initial_state")
    r = _validate_finite_number(reference, "reference")
    kp = _validate_finite_number(gain_kp, "gain_kp")
    k = _validate_int(step_k, "step_k")
    if k < 0 or k > MAX_STEPS:
        raise ValueError(f"step_k must be between 0 and {MAX_STEPS}, got {k}.")
    val = r + ((1.0 - kp) ** k) * (x0 - r)
    if not math.isfinite(val):
        raise OverflowError("Analytical state exceeded finite floating-point range.")
    return val


def conceptual_discrete_pid_terms(
    errors: Sequence[float],
    kp: float,
    ki: float,
    kd: float,
    dt: float,
) -> Dict[str, float]:
    """Compute conceptual discrete-time P, I, and D terms from a short error history."""
    if not isinstance(errors, (list, tuple)) or len(errors) == 0:
        raise ValueError("errors must be a non-empty sequence.")
    if len(errors) > MAX_STEPS:
        raise ValueError(f"errors length exceeds bound {MAX_STEPS}.")
    cleaned = [_validate_finite_number(e, f"errors[{i}]") for i, e in enumerate(errors)]
    kp_f = _validate_finite_number(kp, "kp")
    ki_f = _validate_finite_number(ki, "ki")
    kd_f = _validate_finite_number(kd, "kd")
    dt_f = _validate_finite_number(dt, "dt")
    if dt_f <= 0.0:
        raise ValueError(f"dt must be strictly positive, got {dt_f}.")

    p_term = kp_f * cleaned[-1]
    i_term = ki_f * sum(cleaned) * dt_f
    if len(cleaned) >= 2:
        d_term = kd_f * (cleaned[-1] - cleaned[-2]) / dt_f
    else:
        d_term = 0.0
    return {
        "p_term": p_term,
        "i_term": i_term,
        "d_term": d_term,
        "total": p_term + i_term + d_term,
    }


def simulate_bounded_grid_feedback_1d(
    initial_cell: int,
    target_cell: int,
    min_cell: int,
    max_cell: int,
    max_step: int,
    max_iterations: int,
) -> List[int]:
    """Step an integer token toward target_cell using bounded proportional integer error."""
    curr = _validate_int(initial_cell, "initial_cell")
    target = _validate_int(target_cell, "target_cell")
    lo = _validate_int(min_cell, "min_cell")
    hi = _validate_int(max_cell, "max_cell")
    step_lim = _validate_int(max_step, "max_step")
    iters = _validate_int(max_iterations, "max_iterations")
    if lo > hi:
        raise ValueError("min_cell cannot exceed max_cell.")
    if not (lo <= curr <= hi) or not (lo <= target <= hi):
        raise ValueError("initial_cell and target_cell must lie in [min_cell, max_cell].")
    if step_lim < 1:
        raise ValueError("max_step must be >= 1.")
    if iters < 0 or iters > MAX_STEPS:
        raise ValueError(f"max_iterations must lie in [0, {MAX_STEPS}].")

    history: List[int] = [curr]
    for _ in range(iters):
        err = target - curr
        delta = max(-step_lim, min(step_lim, err))
        curr = max(lo, min(hi, curr + delta))
        history.append(curr)
    return history
