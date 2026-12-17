"""Educational computational examples for Kinematics.

Concept ID: robotics.fundamentals.kinematics
Version: 0.1.0
Scope: Abstract two-dimensional particle and virtual pose kinematics, uniform
linear and angular motion, discrete-time Euler updates, and path-length vs.
net-displacement comparisons. Strictly non-operational classroom models.
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence

MAX_SIMULATION_STEPS = 1000


def _validate_finite_number(value: object, name: str) -> float:
    """Validate that value is a real finite number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def _validate_point_2d(point: object, name: str) -> tuple[float, float]:
    """Validate a 2D coordinate pair [x, y]."""
    if not isinstance(point, (list, tuple)) or len(point) != 2:
        raise ValueError(f"{name} must be a 2-element sequence [x, y].")
    return (
        _validate_finite_number(point[0], f"{name}[0]"),
        _validate_finite_number(point[1], f"{name}[1]"),
    )


def _validate_pose_2d(pose: object, name: str) -> tuple[float, float, float]:
    """Validate a 2D virtual pose [x, y, theta_rad]."""
    if not isinstance(pose, (list, tuple)) or len(pose) != 3:
        raise ValueError(f"{name} must be a 3-element sequence [x, y, theta_rad].")
    return (
        _validate_finite_number(pose[0], f"{name}[0]"),
        _validate_finite_number(pose[1], f"{name}[1]"),
        _validate_finite_number(pose[2], f"{name}[2]"),
    )


def displacement_2d(
    initial_pos: Sequence[float],
    final_pos: Sequence[float],
) -> List[float]:
    """Compute the 2D displacement vector delta_p = p_final - p_initial."""
    x0, y0 = _validate_point_2d(initial_pos, "initial_pos")
    x1, y1 = _validate_point_2d(final_pos, "final_pos")
    return [x1 - x0, y1 - y0]


def speed_2d(velocity: Sequence[float]) -> float:
    """Compute scalar speed ||v||_2 from a 2D velocity vector [vx, vy]."""
    vx, vy = _validate_point_2d(velocity, "velocity")
    return math.hypot(vx, vy)


def uniform_motion_pose(
    initial_pose: Sequence[float],
    vx: float,
    vy: float,
    omega: float,
    elapsed_time: float,
) -> List[float]:
    """Compute exact pose under constant global velocity and angular rate."""
    x0, y0, th0 = _validate_pose_2d(initial_pose, "initial_pose")
    vx_f = _validate_finite_number(vx, "vx")
    vy_f = _validate_finite_number(vy, "vy")
    om_f = _validate_finite_number(omega, "omega")
    dt = _validate_finite_number(elapsed_time, "elapsed_time")
    if dt < 0.0:
        raise ValueError(f"elapsed_time must be non-negative, got {dt}.")
    return [x0 + vx_f * dt, y0 + vy_f * dt, th0 + om_f * dt]


def step_planar_pose_euler(
    pose: Sequence[float],
    forward_speed: float,
    angular_velocity: float,
    dt: float,
) -> List[float]:
    """Perform one forward-Euler discrete-time update for a virtual planar pose."""
    x, y, th = _validate_pose_2d(pose, "pose")
    v = _validate_finite_number(forward_speed, "forward_speed")
    om = _validate_finite_number(angular_velocity, "angular_velocity")
    step_dt = _validate_finite_number(dt, "dt")
    if step_dt < 0.0:
        raise ValueError(f"dt must be non-negative, got {step_dt}.")
    return [
        x + v * math.cos(th) * step_dt,
        y + v * math.sin(th) * step_dt,
        th + om * step_dt,
    ]


def simulate_uniform_trajectory(
    initial_pose: Sequence[float],
    vx: float,
    vy: float,
    omega: float,
    dt: float,
    steps: int,
) -> List[List[float]]:
    """Generate a bounded discrete-time trajectory under constant global velocity."""
    x, y, th = _validate_pose_2d(initial_pose, "initial_pose")
    vx_f = _validate_finite_number(vx, "vx")
    vy_f = _validate_finite_number(vy, "vy")
    om_f = _validate_finite_number(omega, "omega")
    step_dt = _validate_finite_number(dt, "dt")
    if step_dt <= 0.0:
        raise ValueError(f"dt must be strictly positive, got {step_dt}.")
    if isinstance(steps, bool) or not isinstance(steps, int):
        raise TypeError("steps must be an integer.")
    if steps < 0 or steps > MAX_SIMULATION_STEPS:
        raise ValueError(
            f"steps must be between 0 and {MAX_SIMULATION_STEPS}, got {steps}."
        )

    trajectory: List[List[float]] = [[x, y, th]]
    for _ in range(steps):
        x = x + vx_f * step_dt
        y = y + vy_f * step_dt
        th = th + om_f * step_dt
        trajectory.append([x, y, th])
    return trajectory


def path_length_and_net_displacement(
    trajectory: Sequence[Sequence[float]],
) -> Dict[str, float]:
    """Compute cumulative path length and net displacement magnitude of a 2D path."""
    if not isinstance(trajectory, (list, tuple)) or len(trajectory) == 0:
        raise ValueError("trajectory must be a non-empty sequence of 2D points.")
    if len(trajectory) > MAX_SIMULATION_STEPS + 1:
        raise ValueError(f"trajectory length exceeds bound {MAX_SIMULATION_STEPS + 1}.")
    points = [_validate_point_2d(p, f"trajectory[{i}]") for i, p in enumerate(trajectory)]
    path_len = 0.0
    for i in range(1, len(points)):
        path_len += math.hypot(
            points[i][0] - points[i - 1][0],
            points[i][1] - points[i - 1][1],
        )
    net_disp = math.hypot(
        points[-1][0] - points[0][0],
        points[-1][1] - points[0][1],
    )
    return {
        "path_length": path_len,
        "net_displacement": net_disp,
    }


def wrap_angle_rad(theta_rad: float) -> float:
    """Wrap an angle in radians into the principal interval (-pi, pi]."""
    theta = _validate_finite_number(theta_rad, "theta_rad")
    wrapped = (theta + math.pi) % (2.0 * math.pi) - math.pi
    if wrapped == -math.pi:
        return math.pi
    return wrapped
