# Kinematics

## 1. Concept Identity and Version

- **Concept ID:** `robotics.fundamentals.kinematics`
- **Title:** Kinematics | **Domain:** `robotics` | **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (Draft — pending independent human scientific review and formal rights clearance) | **License:** `NOASSERTION`
- **Prerequisites:** `robotics.fundamentals.coordinate-systems`, `physics.mechanics.uniform-motion`

## 2. Introduction

Once coordinate systems let us specify *where* a virtual agent sits and *which way* it faces, the next foundational question in robotics is how that configuration evolves over time. **Kinematics** is the purely geometric study of motion—describing position, displacement, orientation, linear velocity, and angular velocity as functions of time **without considering the forces, torques, or masses that cause motion** (`moebs2016physics`; `craig2018robotics`; `lynch2017modern`).

Bridging planar coordinate frames (`robotics.fundamentals.coordinate-systems`) and classical uniform motion (`physics.mechanics.uniform-motion`), this module models classroom-level abstract 2D particles, virtual grid agents, and 3-DOF virtual poses $\mathbf{q} = (x, y, \theta)$. It examines constant-velocity models, discrete-time forward-Euler approximations, and discretization error while strictly excluding operational motion planning or physical robot controllers.

## 3. Learning Objectives

1. Define kinematics and distinguish purely geometric motion descriptions from dynamics.
2. Calculate two-dimensional position, displacement vector, cumulative path length, velocity vector, scalar speed, and uniform linear and angular motion.
3. Represent a planar virtual pose using three conceptual degrees of freedom $(x, y, \theta)$.
4. Apply discrete-time kinematic updates for particles and virtual grid agents and quantify forward-Euler numerical discretization error.
5. Evaluate the assumptions and limitations of idealized constant-velocity models relative to physical robots.

## 4. Definitions

- **Kinematics:** Geometric description of motion—positions, orientations, velocities, and accelerations over time—independent of forces, torques, and masses (`craig2018robotics`; `siciliano2009robotics`).
- **Dynamics:** Study of how forces, torques, mass, inertia, and energy cause or resist motion (`lynch2017modern`).
- **Position ($\mathbf{p}(t)$) and Displacement ($\Delta\mathbf{p}$):** Instantaneous coordinates $(x(t), y(t))^T$ in a reference frame and net endpoint change $\mathbf{p}(t_2) - \mathbf{p}(t_1)$ (`moebs2016physics`).
- **Path Length ($L$):** Cumulative scalar length traversed along a path; satisfies $L \ge \|\Delta\mathbf{p}\|_2$ and stays strictly positive on closed loops where net displacement is zero.
- **Velocity ($\mathbf{v}$) vs. Speed ($v$):** Velocity $(v_x, v_y)^T$ specifies rate and direction; speed $v = \|\mathbf{v}\|_2 = \sqrt{v_x^2 + v_y^2} \ge 0$ is its non-negative scalar magnitude.
- **Angular Displacement ($\Delta\theta$) and Angular Velocity ($\omega$):** Signed heading change (`rad`) and rate of change (`rad/s`), counterclockwise positive (`bipm2026si`).
- **Degrees of Freedom (DOF):** Minimum number of independent scalar coordinates determining configuration (`lynch2017modern`, Sec. 2.1; `iso2021robotics`, Clause 5.4). An unconstrained 2D point particle has **2 DOF** $(x, y)$; a planar rigid virtual body or virtual grid agent with heading has **3 DOF** $(x, y, \theta)$.
- **Virtual Pose ($\mathbf{q}$):** Ordered triple $\mathbf{q} = (x, y, \theta)$ encoding position and orientation in a global reference frame.

## 5. Mathematical Foundations

### 5.1 Continuous Uniform Motion and Virtual Grid Stepping

When global velocity $\mathbf{v} = (v_x, v_y)^T$ and angular velocity $\omega$ are strictly constant over elapsed time $\Delta t = t - t_0 \ge 0$:

$$x(t) = x_0 + v_x\Delta t, \qquad y(t) = y_0 + v_y\Delta t, \qquad \theta(t) = \theta_0 + \omega\Delta t$$

On a virtual integer grid with unit time step $\Delta t = 1$ and cardinal velocities $(v_x, v_y) \in \{(0,1), (1,0), (0,-1), (-1,0)\}$, this identical update produces exact cell-to-cell grid motion, linking continuous planar kinematics directly to discrete grid agents.

### 5.2 Heading-Aligned Forward-Euler Discretization

When an abstract planar agent specifies forward speed $v$ along its local heading axis $\theta_k$ (`asada2005mitocw`), projecting $(v\cos\theta_k, v\sin\theta_k)$ onto global axes gives the **forward-Euler discrete update** over finite step size $\Delta t > 0$:

$$x_{k+1} = x_k + v\cos(\theta_k)\Delta t, \qquad y_{k+1} = y_k + v\sin(\theta_k)\Delta t, \qquad \theta_{k+1} = \theta_k + \omega\Delta t$$

| Comparison Dimension | Kinematics (This Concept) | Dynamics (Deferred Scope) |
| --- | --- | --- |
| Core Question | *How* does pose $(x, y, \theta)$ move over time? | *Why* does it move (forces, torques, inertia)? |
| Primary Quantities | Position, displacement, velocity, angular rate | Net force, torque, mass, moment of inertia, friction |
| Typical Equation | $\mathbf{p}_{k+1} = \mathbf{p}_k + \mathbf{v}\Delta t$ | $\mathbf{F}_{\text{net}} = m\mathbf{a}$, $\tau = I\alpha$ |
| Velocity Transitions | Instantaneous step changes algebraically valid | Bounded by inertia and finite actuator effort |

## 6. Scientific Principles

1. **Vector Component Independence:** Under fixed global velocity $(v_x, v_y)$, $x$ and $y$ motions decouple cleanly (`moebs2016physics`).
2. **Coordinate-Convention Consistency:** Body-frame forward speed must be rotated by heading $\theta_k$ into the global frame before updating global coordinates.
3. **Discretization Trade-off:** Forward-Euler integration is exact when $\omega = 0$ (straight-line motion), but incurs first-order $O(\Delta t)$ global position error when $\omega \ne 0$ because heading is frozen over each finite interval $[t_k, t_{k+1}]$.

## 7. Relevant Equations

1. Displacement: $\Delta\mathbf{p} = \mathbf{p}(t_2) - \mathbf{p}(t_1)$ (`sim_unit`).
2. Uniform linear motion: $\mathbf{p}(t) = \mathbf{p}_0 + \mathbf{v}(t - t_0)$ (`sim_unit`, `sim_unit/s`, `s`).
3. Speed magnitude: $v = \sqrt{v_x^2 + v_y^2}$ (`sim_unit/s`).
4. Uniform angular motion: $\theta(t) = \theta_0 + \omega(t - t_0)$ (`rad`, `rad/s`, `s`).
5. Forward-Euler planar pose update: $x_{k+1} = x_k + v\cos(\theta_k)\Delta t$, $y_{k+1} = y_k + v\sin(\theta_k)\Delta t$, $\theta_{k+1} = \theta_k + \omega\Delta t$.

## 8. Abstract Computational Models

`examples.py` implements seven bounded (`MAX_SIMULATION_STEPS = 1000`), pure Python 3 functions: `displacement_2d`, `speed_2d`, `uniform_motion_pose`, `step_planar_pose_euler`, `simulate_uniform_trajectory`, `path_length_and_net_displacement`, and `wrap_angle_rad` (mapping angles into $(-\pi, \pi]$). Every function rejects negative time steps, booleans, and non-finite inputs (`ieee2019floating`).

## 9. Worked Examples

1. **Uniform Planar Pose:** Starting from $(1.0, 2.0, 0.0)$ with $(v_x, v_y) = (2.0, -0.5)$ `sim_unit/s` and $\omega = 0.25$ rad/s over $\Delta t = 4.0$ s yields $(9.0, 0.0, 1.0)$ and speed $\sqrt{4.25} \approx 2.06155$ `sim_unit/s`.
2. **Closed 3-4-5 Loop (Path Length vs. Net Displacement):** Traversing $(0,0) \to (3,0) \to (3,4) \to (0,0)$ yields cumulative path length $3 + 4 + 5 = 12.0$ `sim_unit` and net displacement magnitude 0.0 `sim_unit`.
3. **Quarter-Circle Arc Discretization Error ($v = 1.0$ `sim_unit/s`, $\omega = 1.0$ rad/s, $T = \pi/2$ s, exact end $(1.0, 1.0)$):**

| Steps $N$ | Step Size $\Delta t = \pi/(2N)$ (s) | Euler End $(x_N, y_N)$ | Exact End | Position Error (`sim_unit`) |
| --- | --- | --- | --- | --- |
| 1 | 1.5708 | $(1.570796, 0.000000)$ | $(1.0, 1.0)$ | 1.151438 |
| 4 | 0.3927 | $(1.183465, 0.790766)$ | $(1.0, 1.0)$ | 0.278277 |
| 16 | 0.0982 | $(1.048284, 0.950109)$ | $(1.0, 1.0)$ | 0.069429 |
| 100 | 0.0157 | $(1.007833, 0.992125)$ | $(1.0, 1.0)$ | 0.011107 |

Quadrupling $N$ cuts Euler position error by approximately 4x, confirming first-order $O(\Delta t)$ convergence.

## 10. Assumptions

- Rigid 2D point-particle, virtual grid-agent, or 3-DOF virtual pose abstraction.
- Constant translational and angular velocity over each discrete interval.
- Exact, jitter-free discrete clock with $\Delta t > 0$.
- Zero obstacles, collisions, inertia, wheel slip, or drag.

## 11. Common Misconceptions

1. **Confusing constant speed with constant velocity:** Moving along a curve at constant speed still has changing velocity because direction changes continuously.
2. **Equating distance traveled with displacement:** A closed loop produces zero displacement despite positive path length.
3. **Treating forward-Euler steps as exact during turns:** Freezing $\theta_k$ over large $\Delta t$ causes outward spiral drift away from the true circular arc.
4. **Assuming kinematic feasibility guarantees physical realizability:** Instantaneous velocity jumps are algebraically valid in kinematics but impossible under finite mass and actuator torque.

## 12. Limitations and Failure Cases

Repeated binary64 step additions (e.g., adding 0.1 ten times) introduce $O(10^{-16})$ rounding drift (`ieee2019floating`). Large $|\omega\Delta t|$ severely distorts turning trajectories. Real robots exhibit finite acceleration, wheel slip, gear backlash, uneven surfaces, and non-holonomic rolling constraints omitted by idealized planar kinematics (`lynch2017modern`; `siciliano2009robotics`).

## 13. Connections to Mathematics, Physics, and Computer Science

- **Mathematics (`robotics.fundamentals.coordinate-systems`):** Applies trigonometric heading projections, Euclidean norms, vector subtraction, and modular angle wrapping.
- **Physics (`physics.mechanics.uniform-motion`):** Generalizes 1D uniform motion into 2D vector and angular motion with coherent SI units (`moebs2016physics`; `bipm2026si`).
- **Computer Science:** Introduces bounded discrete-time iteration and accuracy-versus-step-count trade-offs.

## 14. Inline Scientific Citation Keys

This document cites `lynch2017modern`, `craig2018robotics`, `siciliano2009robotics`, `moebs2016physics`, `asada2005mitocw`, `iso2021robotics`, `bipm2026si`, and `ieee2019floating`.

## 15. Summary

Kinematics formalizes how planar positions and 3-DOF virtual poses $(x, y, \theta)$ evolve over time via uniform motion and discrete-time Euler updates, distinguishing path length from displacement, quantifying $O(\Delta t)$ discretization error, and separating geometric motion models from physical dynamics.
