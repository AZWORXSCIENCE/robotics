# Virtual Robot Simulation

## 1. Concept Identity and Version

- **Concept ID:** `robotics.fundamentals.virtual-robot-simulation`
- **Title:** Virtual Robot Simulation | **Domain:** `robotics` | **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (Draft — pending independent human scientific review and formal rights clearance) | **License:** `NOASSERTION`
- **Prerequisites:** `robotics.fundamentals.kinematics`, `robotics.fundamentals.feedback-control`, `computer-science.algorithms.algorithm-design`

## 2. Introduction

**Robotic simulation** is the computational execution of an abstract mathematical model of an agent and its environment over discrete or continuous steps (`zeigler2019simulation`; `collins2021simulators`). In robotics education and research, offline simulation lets learners inspect internal states, verify invariants, test boundary conditions, and reproduce exact trajectories safely, cheaply, and with instant resetability (`craig2018robotics`, Ch. 13; `collins2021simulators`, Sec. I).

As the capstone of Mission 08 Robotics Fundamentals, this concept synthesizes coordinate axes, discrete pose updates, virtual observations, bounded symbolic actions, and algorithmic state iteration inside a small, offline, bounded 2D **finite grid world**. Physical robot operation, real-world navigation, autonomous vehicles, drones, targeting, and operational deployment are strictly excluded.

## 3. Learning Objectives

1. Define robotic simulation, articulate its scientific purpose, and separate source system, abstract mathematical model, and executable simulator.
2. Represent a finite 2D grid world, initial conditions, discrete simulation steps, virtual state $(x, y, d)$, symbolic action alphabet, and virtual observation function as a deterministic finite-state transition system.
3. Prove and test core simulation invariants (domain boundedness, obstacle non-occupancy, heading validity, trajectory length, and bit-identical reproducibility).
4. Contrast **numerical verification** (floating-point tolerance checks in continuous models) with **logical verification** (exact transition traces, boundary guards, and cyclic identities in discrete automata).
5. Distinguish software **verification** from empirical **validation** and explain the **simulation-to-reality (sim-to-real) gap**.

## 4. Definitions

- **Model Abstraction:** Deliberate omission of secondary physical details to isolate core transition rules in a tractable specification (`zeigler2019simulation`, Ch. 1).
- **Finite Grid World:** Bounded discrete 2D lattice $\mathcal{G} = \{0, \dots, W-1\} \times \{0, \dots, H-1\}$ partitioned into static obstacles $\mathcal{O} \subseteq \mathcal{G}$ and navigable free cells $\mathcal{F} = \mathcal{G} \setminus \mathcal{O}$.
- **State Representation ($s_k$) and Initial Condition ($s_0$):** Complete configuration $s_k = (x_k, y_k, d_k) \in \mathcal{F} \times \{\text{N}, \text{E}, \text{S}, \text{W}\}$ at discrete step index $k \in \{0, 1, \dots, N\}$, initialized from a validated start state $s_0 \in Q$.
- **Symbolic Action Alphabet ($\Sigma$):** Finite command set $\Sigma = \{\text{FORWARD}, \text{TURN\_LEFT}, \text{TURN\_RIGHT}, \text{WAIT}\}$.
- **Deterministic Finite-State Machine (Local Primer):** Formally a 5-tuple $M = (Q, \Sigma, \delta, q_0, F)$ with finite states $Q$, finite alphabet $\Sigma$, deterministic transition function $\delta: Q \times \Sigma \to Q$, start state $q_0 \in Q$, and optional target/accepting set $F \subseteq Q$ (`sipser2012computation`, Def. 1.5); corresponds to a **Discrete Time System Specification (DTSS)** in systems modeling (`zeigler2019simulation`, Sec. 1.1.2).
- **Virtual Observation ($o_k = h(s_k)$):** Structured observable readout (coordinates, heading, `front_blocked`, `at_goal`, Manhattan distance) computed deterministically from internal state (`thrun2005probabilistic`, Ch. 2).
- **Simulation Invariant and Reproducibility:** A property holding at $k = 0$ and preserved by every transition $s_k \to s_{k+1}$, together with the guarantee that identical inputs always reproduce bit-identical outputs.

## 5. Mathematical Foundations

Consistent with `coordinate-systems`, $+x$ points East (right) and $+y$ points North (up) with `(0, 0)` at the bottom-left corner of the $W \times H$ grid. Headings cycle modulo 4 through $\Theta = (\text{N}, \text{E}, \text{S}, \text{W})$ with unit step vectors $\Delta(\text{N}) = (0, 1)$, $\Delta(\text{E}) = (1, 0)$, $\Delta(\text{S}) = (0, -1)$, and $\Delta(\text{W}) = (-1, 0)$:

| Symbolic Action $a_k$ | Transition Rule $\delta((x, y, \Theta_i), a_k)$ | Movement & Collision Outcome |
| --- | --- | --- |
| `WAIT` | $(x, y, \Theta_i)$ | `moved=False, collision=False` |
| `TURN_LEFT` | $(x, y, \Theta_{(i-1) \bmod 4})$ | `moved=False, collision=False` |
| `TURN_RIGHT` | $(x, y, \Theta_{(i+1) \bmod 4})$ | `moved=False, collision=False` |
| `FORWARD` | $(x, y) + \Delta(\Theta_i)$ if inside $\mathcal{F}$; else $(x, y, \Theta_i)$ | `moved=True` if free; `collision=True` if wall or obstacle |

## 6. Scientific Principles

1. **Inductive Invariant Closure:** Because `FORWARD` commits a move only when candidate $(x', y') \in \mathcal{F}$, any valid initial state $s_0 \in Q$ stays strictly inside $Q = \mathcal{F} \times \Theta$ at every step $k \ge 0$.
2. **Numerical vs. Logical Verification:** Continuous kinematic and feedback models require **numerical verification** against binary64 tolerances (10⁻¹²; `ieee2019floating`), whereas discrete grid FSMs admit **logical verification** with exact zero tolerance across states, collision counts, and invariants.
3. **Verification vs. Validation and the Sim-to-Real Gap (`zeigler2019simulation`; `collins2021simulators`):** **Verification** confirms the simulator matches its mathematical specification; **validation** assesses fidelity to physical reality. Real robots face continuous contact friction, wheel slip, sensor noise, deformable obstacles, and asynchronous delays deliberately omitted from finite-grid abstractions.

## 7. Relevant Equations

1. Deterministic FSM/DTSS state transition: $s_{k+1} = \delta(s_k, a_k)$ (`dimensionless`).
2. Virtual observation mapping: $o_k = h(s_k)$ (`dimensionless`).
3. Valid free state-space cardinality: $|Q_{\text{grid}}| = (W \cdot H - |\mathcal{O}|) \cdot |\Theta|$ (`dimensionless`, `grid_cell`).
4. Manhattan ($L_1$) grid distance: $d_1(p, g) = |x - x_g| + |y - y_g|$ (`grid_cell`).

## 8. Abstract Computational Models

`examples.py` implements five bounded (`MAX_GRID_DIM = 100`, `MAX_ACTIONS = 500`), zero-randomness pure Python 3 functions: `manhattan_distance`, `step_grid_robot`, `observe_grid_state`, `run_grid_simulation`, and `verify_simulation_determinism`.

## 9. Worked Examples

On a $5 \times 5$ empty grid starting at $s_0 = (0, 0, \text{E})$ with goal $g = (2, 1)$ and predetermined sequence `["FORWARD", "FORWARD", "TURN_LEFT", "FORWARD"]`:

| Step $k$ | Action $a_k$ | Resulting State $s_{k+1}$ | Moved? | Collision? | $d_1$ to $(2, 1)$ |
| --- | --- | --- | --- | --- | --- |
| 0 (init) | — | `(0, 0, 'E')` | — | — | 3 |
| 1 | `FORWARD` | `(1, 0, 'E')` | Yes | No | 2 |
| 2 | `FORWARD` | `(2, 0, 'E')` | Yes | No | 1 |
| 3 | `TURN_LEFT` | `(2, 0, 'N')` | No | No | 1 |
| 4 | `FORWARD` | `(2, 1, 'N')` | Yes | No | 0 (`reached_goal=True`) |

In a $5 \times 5$ grid containing 2 static obstacles and 4 cardinal headings, $|Q_{\text{grid}}| = (25 - 2) \times 4 = 92$ valid states. Issuing `FORWARD` from `(0, 2, 'W')` evaluates candidate `(-1, 2)` outside grid bounds, triggering the boundary guard (`next_state=[0, 2, 'W']`, `collision=True`).

## 10. Assumptions

Finite static integer grid $W \times H$, four exact cardinal headings, instantaneous synchronous discrete steps, strict determinism, and bounded dimensions/sequence lengths.

## 11. Common Misconceptions

1. **Believing passing simulator tests certifies real-world deployment:** Unit tests confirm internal logical verification, not physical sim-to-real transfer (`collins2021simulators`; `zeigler2019simulation`).
2. **Confusing wall collisions with invalid input exceptions:** Stepping toward a wall is a valid runtime event handled by the boundary guard (`collision=True`), whereas spawning on an obstacle or issuing an undefined symbol `"JUMP"` violates preconditions (`ValueError`).
3. **Equating 4-heading grid cells with continuous Euclidean poses:** Diagonal headings or arbitrary turning radii cannot be represented directly in a 4-connected grid FSM (`lynch2017modern`).

## 12. Limitations and Failure Cases

Grid dimensions outside [1, 100], action lists exceeding 500 steps, out-of-bounds obstacles, initial states or goals overlapping obstacles, and unknown actions raise explicit exceptions. Discrete grid transitions omit continuous collision impulses, dynamic obstacles, stochastic sensing, and real-world navigation (`collins2021simulators`).

## 13. Connections to Mathematics, Physics, and Computer Science

- **Mathematics (`coordinate-systems`):** Applies 2D Cartesian axes, cyclic group $\mathbb{Z}_4$ turns, and $L_1$ metric bounds.
- **Robotics (`kinematics`, `feedback-control`):** Unifies discrete pose stepping, virtual observations, bounded symbolic actions, and state verification.
- **Computer Science (`computer-science.algorithms.algorithm-design`):** Realizes formal deterministic finite automata (`sipser2012computation`), DTSS modeling (`zeigler2019simulation`), precondition/invariant verification, and reproducible execution.

## 14. Inline Scientific Citation Keys

This document cites `zeigler2019simulation`, `collins2021simulators`, `sipser2012computation`, `craig2018robotics`, `thrun2005probabilistic`, `lynch2017modern`, and `ieee2019floating`.

## 15. Summary

Virtual robot simulation unifies foundational robotics principles inside a bounded, offline, deterministic finite-state grid world. Proving boundary and obstacle invariants by induction, verifying exact reproducibility, and distinguishing logical verification from physical validation complete the beginner Robotics curriculum safely and reproducibly.
