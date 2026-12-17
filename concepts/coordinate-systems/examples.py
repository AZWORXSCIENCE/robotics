"""Educational computational examples for Coordinate Systems.

Concept ID: robotics.fundamentals.coordinate-systems
Version: 0.1.0
Scope: Pure two-dimensional Cartesian geometry, rotation matrices, rigid-body
transformations, composition, inverses, and orthogonality invariants for
classroom virtual coordinate frames.
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence


def _validate_finite_number(value: object, name: str) -> float:
    """Validate that value is a real finite number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def _validate_point_2d(point: object, name: str) -> tuple[float, float]:
    """Validate a 2D point sequence [x, y] with finite coordinates."""
    if not isinstance(point, (list, tuple)) or len(point) != 2:
        raise ValueError(f"{name} must be a 2-element sequence [x, y].")
    x = _validate_finite_number(point[0], f"{name}[0]")
    y = _validate_finite_number(point[1], f"{name}[1]")
    return x, y


def degrees_to_radians(angle_deg: float) -> float:
    """Convert an angle from degrees to radians."""
    deg = _validate_finite_number(angle_deg, "angle_deg")
    return deg * (math.pi / 180.0)


def radians_to_degrees(angle_rad: float) -> float:
    """Convert an angle from radians to degrees."""
    rad = _validate_finite_number(angle_rad, "angle_rad")
    return rad * (180.0 / math.pi)


def rotation_matrix_2d(theta_rad: float) -> List[List[float]]:
    """Construct the 2x2 counterclockwise proper rotation matrix R(theta)."""
    theta = _validate_finite_number(theta_rad, "theta_rad")
    c = math.cos(theta)
    s = math.sin(theta)
    return [[c, -s], [s, c]]


def rotate_point_2d(
    point: Sequence[float],
    theta_rad: float,
    mode: str = "active",
) -> List[float]:
    """Rotate a 2D point (active) or re-express it in a rotated frame (passive)."""
    x, y = _validate_point_2d(point, "point")
    theta = _validate_finite_number(theta_rad, "theta_rad")
    if mode not in ("active", "passive"):
        raise ValueError(f"mode must be 'active' or 'passive', got {mode!r}.")

    c = math.cos(theta)
    s = math.sin(theta)
    if mode == "active":
        return [c * x - s * y, s * x + c * y]
    return [c * x + s * y, -s * x + c * y]


def local_to_global_2d(
    local_point: Sequence[float],
    frame_origin: Sequence[float],
    frame_theta_rad: float,
) -> List[float]:
    """Transform a 2D point from a local frame {L} to a global frame {G}."""
    lx, ly = _validate_point_2d(local_point, "local_point")
    tx, ty = _validate_point_2d(frame_origin, "frame_origin")
    theta = _validate_finite_number(frame_theta_rad, "frame_theta_rad")
    c = math.cos(theta)
    s = math.sin(theta)
    return [c * lx - s * ly + tx, s * lx + c * ly + ty]


def global_to_local_2d(
    global_point: Sequence[float],
    frame_origin: Sequence[float],
    frame_theta_rad: float,
) -> List[float]:
    """Inverse 2D rigid transformation from global frame {G} to local frame {L}."""
    gx, gy = _validate_point_2d(global_point, "global_point")
    tx, ty = _validate_point_2d(frame_origin, "frame_origin")
    theta = _validate_finite_number(frame_theta_rad, "frame_theta_rad")
    dx = gx - tx
    dy = gy - ty
    c = math.cos(theta)
    s = math.sin(theta)
    return [c * dx + s * dy, -s * dx + c * dy]


def compose_transforms_2d(
    origin_ab: Sequence[float],
    theta_ab_rad: float,
    origin_bc: Sequence[float],
    theta_bc_rad: float,
) -> Dict[str, object]:
    """Compose two 2D rigid-body transforms T_AC = T_AB * T_BC."""
    t_ab = _validate_point_2d(origin_ab, "origin_ab")
    th_ab = _validate_finite_number(theta_ab_rad, "theta_ab_rad")
    t_bc = _validate_point_2d(origin_bc, "origin_bc")
    th_bc = _validate_finite_number(theta_bc_rad, "theta_bc_rad")
    composed_origin = local_to_global_2d(t_bc, t_ab, th_ab)
    return {
        "origin": composed_origin,
        "theta_rad": th_ab + th_bc,
    }


def euclidean_distance_2d(
    point_a: Sequence[float],
    point_b: Sequence[float],
) -> float:
    """Compute the Euclidean distance between two 2D points."""
    ax, ay = _validate_point_2d(point_a, "point_a")
    bx, by = _validate_point_2d(point_b, "point_b")
    return math.hypot(bx - ax, by - ay)


def check_orthogonality_2d(theta_rad: float) -> Dict[str, float]:
    """Verify R(theta)^T * R(theta) = I_2 and det(R(theta)) = 1 numerically."""
    r = rotation_matrix_2d(theta_rad)
    m00 = r[0][0] * r[0][0] + r[1][0] * r[1][0]
    m01 = r[0][0] * r[0][1] + r[1][0] * r[1][1]
    m10 = r[0][1] * r[0][0] + r[1][1] * r[1][0]
    m11 = r[0][1] * r[0][1] + r[1][1] * r[1][1]
    max_err = max(abs(m00 - 1.0), abs(m01), abs(m10), abs(m11 - 1.0))
    det = r[0][0] * r[1][1] - r[0][1] * r[1][0]
    return {
        "max_identity_error": max_err,
        "determinant": det,
    }
