"""Educational computational examples for Actuators.

Concept ID: robotics.fundamentals.actuators
Version: 0.1.0
Scope: Abstract input-output state-change operations, mathematical command
saturation, slew-rate limiting, discrete virtual grid actions, and introductory
conceptual Newtonian force, work, and energy-efficiency accounting.
Strictly non-operational; excludes hardware construction, wiring, and sizing.
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence, Union

MAX_SEQUENCE_LENGTH = 500
MAX_GRID_DIM = 100
GRID_DELTAS = {
    "STAY": (0, 0),
    "UP": (0, 1),
    "DOWN": (0, -1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0),
}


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


def saturate_command(
    command: float,
    min_limit: float,
    max_limit: float,
) -> float:
    """Clamp an abstract scalar command into the closed interval [min_limit, max_limit]."""
    u = _validate_finite_number(command, "command")
    low = _validate_finite_number(min_limit, "min_limit")
    high = _validate_finite_number(max_limit, "max_limit")
    if low > high:
        raise ValueError(f"min_limit ({low}) cannot exceed max_limit ({high}).")
    return min(high, max(low, u))


def apply_bounded_action_1d(
    state: float,
    command: float,
    max_step: float,
) -> Dict[str, Union[float, bool]]:
    """Apply a symmetrically saturated virtual displacement to a 1D scalar state."""
    x = _validate_finite_number(state, "state")
    u = _validate_finite_number(command, "command")
    limit = _validate_finite_number(max_step, "max_step")
    if limit < 0.0:
        raise ValueError(f"max_step must be non-negative, got {limit}.")
    applied = saturate_command(u, -limit, limit)
    return {
        "next_state": x + applied,
        "applied_command": applied,
        "saturated": applied != u,
    }


def apply_discrete_grid_action(
    position: Sequence[int],
    action: str,
    grid_width: int,
    grid_height: int,
) -> Dict[str, object]:
    """Apply a symbolic virtual action inside a bounded integer 2D grid."""
    if not isinstance(position, (list, tuple)) or len(position) != 2:
        raise ValueError("position must be a 2-element integer sequence [x, y].")
    x = _validate_int(position[0], "position[0]")
    y = _validate_int(position[1], "position[1]")
    w = _validate_int(grid_width, "grid_width")
    h = _validate_int(grid_height, "grid_height")
    if w < 1 or w > MAX_GRID_DIM or h < 1 or h > MAX_GRID_DIM:
        raise ValueError(f"Grid dimensions must lie in [1, {MAX_GRID_DIM}].")
    if not (0 <= x < w and 0 <= y < h):
        raise ValueError(f"position {[x, y]} lies outside {w}x{h} grid.")
    if action not in GRID_DELTAS:
        raise ValueError(
            f"Unsupported action {action!r}; expected one of {sorted(GRID_DELTAS)}."
        )

    dx, dy = GRID_DELTAS[action]
    cand_x = x + dx
    cand_y = y + dy
    if 0 <= cand_x < w and 0 <= cand_y < h:
        return {"position": [cand_x, cand_y], "blocked": False}
    return {"position": [x, y], "blocked": True}


def apply_rate_limited_sequence(
    commands: Sequence[float],
    initial_output: float,
    max_delta: float,
    min_limit: float,
    max_limit: float,
) -> List[float]:
    """Apply per-step slew-rate limiting and amplitude saturation to a command list."""
    if not isinstance(commands, (list, tuple)):
        raise TypeError("commands must be a sequence of numbers.")
    if len(commands) > MAX_SEQUENCE_LENGTH:
        raise ValueError(f"commands length exceeds bound {MAX_SEQUENCE_LENGTH}.")
    y_prev = _validate_finite_number(initial_output, "initial_output")
    delta_lim = _validate_finite_number(max_delta, "max_delta")
    low = _validate_finite_number(min_limit, "min_limit")
    high = _validate_finite_number(max_limit, "max_limit")
    if delta_lim < 0.0:
        raise ValueError(f"max_delta must be non-negative, got {delta_lim}.")
    if low > high:
        raise ValueError(f"min_limit ({low}) cannot exceed max_limit ({high}).")
    if not (low <= y_prev <= high):
        raise ValueError("initial_output must lie within [min_limit, max_limit].")

    outputs: List[float] = []
    for idx, raw_cmd in enumerate(commands):
        cmd = _validate_finite_number(raw_cmd, f"commands[{idx}]")
        step = saturate_command(cmd - y_prev, -delta_lim, delta_lim)
        y_curr = saturate_command(y_prev + step, low, high)
        outputs.append(y_curr)
        y_prev = y_curr
    return outputs


def conceptual_acceleration(net_force_n: float, mass_kg: float) -> float:
    """Compute idealized translational acceleration a = F_net / m (SI units)."""
    f = _validate_finite_number(net_force_n, "net_force_n")
    m = _validate_finite_number(mass_kg, "mass_kg")
    if m <= 0.0:
        raise ValueError(f"mass_kg must be strictly positive, got {m}.")
    return f / m


def conceptual_constant_force_work(force_n: float, displacement_m: float) -> float:
    """Compute conceptual mechanical work W = F * delta_s for collinear force."""
    f = _validate_finite_number(force_n, "force_n")
    s = _validate_finite_number(displacement_m, "displacement_m")
    return f * s


def conceptual_energy_efficiency(
    useful_work_out_j: float,
    energy_in_j: float,
) -> Dict[str, float]:
    """Compute idealized energy efficiency eta = E_out / E_in and energy loss."""
    e_out = _validate_finite_number(useful_work_out_j, "useful_work_out_j")
    e_in = _validate_finite_number(energy_in_j, "energy_in_j")
    if e_in <= 0.0:
        raise ValueError(f"energy_in_j must be strictly positive, got {e_in}.")
    if e_out < 0.0:
        raise ValueError(f"useful_work_out_j must be non-negative, got {e_out}.")
    if e_out > e_in:
        raise ValueError(
            "useful_work_out_j cannot exceed energy_in_j under conservation of energy."
        )
    return {
        "efficiency": e_out / e_in,
        "energy_loss_j": e_in - e_out,
    }
