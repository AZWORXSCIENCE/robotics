"""Educational computational examples for Virtual Robot Simulation.

Concept ID: robotics.fundamentals.virtual-robot-simulation
Version: 0.1.0
Scope: Offline, bounded, deterministic two-dimensional finite-grid token
simulation formulated as a deterministic finite-state transition system with
symbolic actions, virtual observations, obstacle/boundary guards, and invariant
verification. Strictly classroom-level; zero real-world navigation or control.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Set, Tuple

MAX_GRID_DIM = 100
MAX_ACTIONS = 500
HEADINGS: Tuple[str, ...] = ("N", "E", "S", "W")
ACTIONS: Tuple[str, ...] = ("FORWARD", "TURN_LEFT", "TURN_RIGHT", "WAIT")
HEADING_DELTAS: Dict[str, Tuple[int, int]] = {
    "N": (0, 1),
    "E": (1, 0),
    "S": (0, -1),
    "W": (-1, 0),
}


def _validate_int(value: object, name: str) -> int:
    """Validate that value is an integer (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer, got {type(value).__name__}.")
    return value


def _validate_grid_dims(width: int, height: int) -> Tuple[int, int]:
    """Validate bounded positive grid dimensions."""
    w = _validate_int(width, "width")
    h = _validate_int(height, "height")
    if w < 1 or w > MAX_GRID_DIM or h < 1 or h > MAX_GRID_DIM:
        raise ValueError(f"Grid dimensions must lie in [1, {MAX_GRID_DIM}].")
    return w, h


def _validate_cell(cell: object, name: str) -> Tuple[int, int]:
    """Validate a 2D integer grid cell [x, y]."""
    if not isinstance(cell, (list, tuple)) or len(cell) != 2:
        raise ValueError(f"{name} must be a 2-element integer sequence [x, y].")
    return _validate_int(cell[0], f"{name}[0]"), _validate_int(cell[1], f"{name}[1]")


def _validate_obstacles(
    obstacles: Optional[Sequence[Sequence[int]]],
    width: int,
    height: int,
) -> Set[Tuple[int, int]]:
    """Validate optional obstacle cell list inside [0, width) x [0, height)."""
    if obstacles is None:
        return set()
    if not isinstance(obstacles, (list, tuple)):
        raise TypeError("obstacles must be a sequence of [x, y] pairs or None.")
    obs_set: Set[Tuple[int, int]] = set()
    for idx, cell in enumerate(obstacles):
        cx, cy = _validate_cell(cell, f"obstacles[{idx}]")
        if not (0 <= cx < width and 0 <= cy < height):
            raise ValueError(f"Obstacle {[cx, cy]} lies outside {width}x{height} grid.")
        obs_set.add((cx, cy))
    return obs_set


def _validate_state(
    state: object,
    width: int,
    height: int,
    obs_set: Set[Tuple[int, int]],
) -> Tuple[int, int, str]:
    """Validate virtual robot state [x, y, heading] inside free grid cells."""
    if not isinstance(state, (list, tuple)) or len(state) != 3:
        raise ValueError("state must be a 3-element sequence [x, y, heading].")
    x = _validate_int(state[0], "state[0]")
    y = _validate_int(state[1], "state[1]")
    heading = state[2]
    if not isinstance(heading, str) or heading not in HEADINGS:
        raise ValueError(f"heading must be one of {HEADINGS}, got {heading!r}.")
    if not (0 <= x < width and 0 <= y < height):
        raise ValueError(f"state position {[x, y]} lies outside {width}x{height} grid.")
    if (x, y) in obs_set:
        raise ValueError(f"state position {[x, y]} cannot occupy an obstacle cell.")
    return x, y, heading


def manhattan_distance(pos_a: Sequence[int], pos_b: Sequence[int]) -> int:
    """Compute grid Manhattan (L1) distance |x_a - x_b| + |y_a - y_b|."""
    ax, ay = _validate_cell(pos_a, "pos_a")
    bx, by = _validate_cell(pos_b, "pos_b")
    return abs(ax - bx) + abs(ay - by)


def step_grid_robot(
    state: Sequence[object],
    action: str,
    width: int,
    height: int,
    obstacles: Optional[Sequence[Sequence[int]]] = None,
) -> Dict[str, object]:
    """Execute one deterministic finite-state transition delta(state, action)."""
    w, h = _validate_grid_dims(width, height)
    obs_set = _validate_obstacles(obstacles, w, h)
    x, y, heading = _validate_state(state, w, h, obs_set)
    if not isinstance(action, str) or action not in ACTIONS:
        raise ValueError(f"action must be one of {ACTIONS}, got {action!r}.")

    if action == "WAIT":
        return {"next_state": [x, y, heading], "moved": False, "collision": False}
    if action == "TURN_LEFT":
        idx = (HEADINGS.index(heading) - 1) % 4
        return {"next_state": [x, y, HEADINGS[idx]], "moved": False, "collision": False}
    if action == "TURN_RIGHT":
        idx = (HEADINGS.index(heading) + 1) % 4
        return {"next_state": [x, y, HEADINGS[idx]], "moved": False, "collision": False}

    dx, dy = HEADING_DELTAS[heading]
    nx, ny = x + dx, y + dy
    if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in obs_set:
        return {"next_state": [nx, ny, heading], "moved": True, "collision": False}
    return {"next_state": [x, y, heading], "moved": False, "collision": True}


def observe_grid_state(
    state: Sequence[object],
    width: int,
    height: int,
    obstacles: Optional[Sequence[Sequence[int]]] = None,
    goal: Optional[Sequence[int]] = None,
) -> Dict[str, object]:
    """Compute a deterministic virtual observation o = h(state)."""
    w, h = _validate_grid_dims(width, height)
    obs_set = _validate_obstacles(obstacles, w, h)
    x, y, heading = _validate_state(state, w, h, obs_set)

    dx, dy = HEADING_DELTAS[heading]
    fx, fy = x + dx, y + dy
    front_blocked = not (0 <= fx < w and 0 <= fy < h) or ((fx, fy) in obs_set)

    at_goal: Optional[bool] = None
    dist_goal: Optional[int] = None
    if goal is not None:
        gx, gy = _validate_cell(goal, "goal")
        if not (0 <= gx < w and 0 <= gy < h):
            raise ValueError(f"goal {[gx, gy]} lies outside {w}x{h} grid.")
        if (gx, gy) in obs_set:
            raise ValueError(f"goal {[gx, gy]} cannot occupy an obstacle cell.")
        at_goal = (x == gx and y == gy)
        dist_goal = abs(x - gx) + abs(y - gy)

    return {
        "x": x,
        "y": y,
        "heading": heading,
        "front_blocked": front_blocked,
        "at_goal": at_goal,
        "manhattan_to_goal": dist_goal,
    }


def run_grid_simulation(
    initial_state: Sequence[object],
    actions: Sequence[str],
    width: int,
    height: int,
    obstacles: Optional[Sequence[Sequence[int]]] = None,
    goal: Optional[Sequence[int]] = None,
) -> Dict[str, object]:
    """Run a bounded deterministic finite-grid simulation and check state invariants."""
    w, h = _validate_grid_dims(width, height)
    obs_set = _validate_obstacles(obstacles, w, h)
    x0, y0, h0 = _validate_state(initial_state, w, h, obs_set)
    if not isinstance(actions, (list, tuple)):
        raise TypeError("actions must be a sequence of symbolic action strings.")
    if len(actions) > MAX_ACTIONS:
        raise ValueError(f"actions length exceeds bound {MAX_ACTIONS}.")

    goal_cell: Optional[Tuple[int, int]] = None
    if goal is not None:
        gx, gy = _validate_cell(goal, "goal")
        if not (0 <= gx < w and 0 <= gy < h):
            raise ValueError(f"goal {[gx, gy]} lies outside {w}x{h} grid.")
        if (gx, gy) in obs_set:
            raise ValueError(f"goal {[gx, gy]} cannot occupy an obstacle cell.")
        goal_cell = (gx, gy)

    curr_state: List[object] = [x0, y0, h0]
    trajectory: List[List[object]] = [list(curr_state)]
    collision_count = 0
    invariants_held = True

    for action in actions:
        step_res = step_grid_robot(curr_state, action, w, h, obstacles=obstacles)
        next_s = step_res["next_state"]
        assert isinstance(next_s, list)
        if step_res["collision"]:
            collision_count += 1
        nx, ny, nh = next_s[0], next_s[1], next_s[2]
        if not (isinstance(nx, int) and isinstance(ny, int) and isinstance(nh, str)):
            invariants_held = False
        elif not (0 <= nx < w and 0 <= ny < h) or (nx, ny) in obs_set or nh not in HEADINGS:
            invariants_held = False
        curr_state = next_s
        trajectory.append(list(curr_state))

    if len(trajectory) != len(actions) + 1:
        invariants_held = False

    reached_goal: Optional[bool] = None
    if goal_cell is not None:
        reached_goal = (curr_state[0] == goal_cell[0] and curr_state[1] == goal_cell[1])

    return {
        "trajectory": trajectory,
        "final_state": curr_state,
        "collision_count": collision_count,
        "steps_executed": len(actions),
        "reached_goal": reached_goal,
        "invariants_held": invariants_held,
    }


def verify_simulation_determinism(
    initial_state: Sequence[object],
    actions: Sequence[str],
    width: int,
    height: int,
    obstacles: Optional[Sequence[Sequence[int]]] = None,
    goal: Optional[Sequence[int]] = None,
) -> bool:
    """Confirm reproducibility by executing two independent runs with identical inputs."""
    run_1 = run_grid_simulation(initial_state, actions, width, height, obstacles=obstacles, goal=goal)
    run_2 = run_grid_simulation(initial_state, actions, width, height, obstacles=obstacles, goal=goal)
    return run_1 == run_2
