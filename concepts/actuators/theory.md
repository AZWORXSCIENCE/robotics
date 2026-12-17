# Actuators

## 1. Concept Identity and Version

- **Concept ID:** `robotics.fundamentals.actuators`
- **Title:** Actuators | **Domain:** `robotics` | **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (Draft — pending independent human scientific review and formal rights clearance) | **License:** `NOASSERTION`
- **Prerequisites:** `physics.mechanics.newtons-second-law`, `physics.mechanics.energy-conservation`

## 2. Introduction

If virtual sensors model how a system acquires information about its state, **actuators** represent the complementary mechanism by which a system **changes** its state in response to commands. ISO 8373:2021 (`iso2021robotics`, Clause 4.1) defines a physical robot actuator as a power mechanism converting supplied electrical, hydraulic, pneumatic, or other energy into mechanical motion or force. In abstract mathematical systems, actuation is modeled as a **bounded input-to-state transition operator** (`astrom2021feedback`; `siciliano2009robotics`).

This module links introductory classical mechanics (`physics.mechanics.newtons-second-law`, `physics.mechanics.energy-conservation`) with bounded virtual state-change operations strictly for scientific literacy and classroom simulation. Electrical wiring, motor selection, hardware construction, mechanical sizing, power-system specifications, and physical equipment operating instructions are strictly excluded.

## 3. Learning Objectives

1. Define actuation conceptually and contrast acting (command $\to$ state change) with sensing (state $\to$ observation) as dual input–output operations.
2. Connect physical actuation at an introductory level to Newton's second law, mechanical work, conservation of energy, conversion efficiency, and degrees of freedom.
3. Classify major physical actuator energy domains strictly for non-operational scientific literacy.
4. Formulate discrete virtual actions, amplitude saturation, and slew-rate limiting mathematically.
5. Distinguish idealized virtual actions from physical actuation behavior and real hardware limitations.

## 4. Definitions

- **Actuation / Actuator:** In physical robotics, a power mechanism converting supplied energy into motion or force (`iso2021robotics`, Clause 4.1; `siciliano2009robotics`, Ch. 5). In mathematical models, a bounded operator mapping current state $x_k$ and command $u_k$ to updated state $x_{k+1}$.
- **Sensing vs. Acting:** Sensing maps underlying state to an observation ($x \mapsto y$); acting maps commands and state to a new state ($(x, u) \mapsto x'$).
- **Inputs ($u$) and Outputs ($x$ or $y$) in Mathematical Systems:** An input is an exogenous command applied to the system, while an output is the resulting state or observable response (`astrom2021feedback`, Ch. 3).
- **Mechanical Work ($W$) and Energy Conservation:** Constant collinear force $F$ acting through displacement $\Delta s$ performs work $W = F\Delta s$ (`J`), bounded by total supplied input energy $E_{\text{in}} = E_{\text{out}} + E_{\text{loss}}$ (`moebs2016physics`, Sec. 7.1, 8.3).
- **Conversion Efficiency ($\eta$):** Dimensionless ratio $\eta = E_{\text{out}}/E_{\text{in}} \in [0, 1]$ (`bipm2026si`, Sec. 5.4.7).
- **Actuated Degree of Freedom:** An independent motion coordinate—such as linear sliding along a prismatic joint or rotation about a revolute joint (`iso2021robotics`, Clauses 4.8, 5.4; `lynch2017modern`, Sec. 2.1).
- **Saturation ($\operatorname{sat}$) and Slew-Rate Limiting:** Clamping command amplitude to $[u_{\min}, u_{\max}]$ and bounding per-step output changes by $|u_k^{\text{eff}} - u_{k-1}^{\text{eff}}| \le \Delta u_{\max}$ (`astrom2021feedback`, Ch. 11).

## 5. Mathematical Foundations

### 5.1 Piecewise-Linear Saturation and Rate-Limited Updates

The scalar saturation operator restricts any requested command $u \in \mathbb{R}$ to $[u_{\min}, u_{\max}]$ ($u_{\min} \le u_{\max}$):

$$\operatorname{sat}(u;\; u_{\min}, u_{\max}) = \min\!\left(u_{\max},\; \max(u_{\min},\; u)\right)$$

For symmetric bounds $[-u_{\max}, +u_{\max}]$ with $u_{\max} \ge 0$, a 1D bounded virtual update obeys $x_{k+1} = x_k + \operatorname{sat}(u_k;\; -u_{\max}, u_{\max})$. Adding per-step slew-rate limiting gives $u_k^{\text{eff}} = \operatorname{sat}\!\left(u_{k-1}^{\text{eff}} + \operatorname{sat}(u_k - u_{k-1}^{\text{eff}};\; -\Delta u_{\max}, \Delta u_{\max});\; u_{\min}, u_{\max}\right)$.

### 5.2 Non-Operational Scientific Literacy Overview of Physical Actuator Categories

| Actuator Category | Primary Input Energy | Mechanical Output | Conceptual Physical Principle (Literacy Only) |
| --- | --- | --- | --- |
| **Electric / Electromagnetic** | Electrical energy | Rotary torque or linear force | Electromagnetic field interaction converting electrical energy to motion (`siciliano2009robotics`, Ch. 5; `asada2005mitocw`, Ch. 2) |
| **Hydraulic** | Pressurized liquid | High linear force or torque | Fluid pressure transmission across piston or vane (`siciliano2009robotics`, Ch. 5) |
| **Pneumatic** | Compressed gas | Compliant linear/rotary motion | Pressurized gas expansion inside cylinder or soft actuator (`siciliano2009robotics`, Ch. 5) |
| **Thermal / Piezoelectric** | Thermal or electric field | Micro-displacement precision strain | Crystal lattice deformation or solid-state phase change |

## 6. Scientific Principles

1. **Inertia Bounds Acceleration:** By Newton's second law $F_{\text{net}} = ma$ (`moebs2016physics`, Sec. 5.3), any body with positive mass resists instantaneous velocity jumps; finite force limits imply finite acceleration limits.
2. **Conservation of Energy Bounds Efficiency:** Because energy is transformed rather than created (`moebs2016physics`, Sec. 8.3), every physical actuator obeys $E_{\text{out}} + E_{\text{loss}} = E_{\text{in}}$ with $E_{\text{loss}} \ge 0$, enforcing $0 \le \eta \le 1$.
3. **Boundedness Breaks Linearity:** Actuator saturation is inherently nonlinear whenever $|u| > u_{\max}$, causing deviations from idealized linear system predictions (`astrom2021feedback`, Ch. 11).

## 7. Relevant Equations

1. Newton's second law (1D conceptual): $F_{\text{net}} = ma$ (`N`, `kg`, `m/s²`).
2. Collinear mechanical work: $W = F\Delta s$ (`J`, `N`, `m`).
3. Energy efficiency and loss: $\eta = E_{\text{out}}/E_{\text{in}}$, $E_{\text{loss}} = E_{\text{in}} - E_{\text{out}}$ (`dimensionless`, `J`).
4. Saturation operator: $\operatorname{sat}(u;\; u_{\min}, u_{\max}) = \min(u_{\max}, \max(u_{\min}, u))$ (`sim_unit`).
5. Bounded virtual 1D state update: $x_{k+1} = x_k + \operatorname{sat}(u_k;\; -u_{\max}, u_{\max})$ (`sim_unit`).

## 8. Abstract Computational Models

`examples.py` implements seven deterministic, bounded (`MAX_SEQUENCE_LENGTH = 500`, `MAX_GRID_DIM = 100`), pure Python 3 functions: `saturate_command`, `apply_bounded_action_1d`, `apply_discrete_grid_action` (`STAY`, `UP`, `DOWN`, `LEFT`, `RIGHT` with wall guards), `apply_rate_limited_sequence`, `conceptual_acceleration`, `conceptual_constant_force_work`, and `conceptual_energy_efficiency`.

## 9. Worked Examples

1. **Bounded Virtual State Update:** At $x_0 = 2.0$ `sim_unit` with $u_{\max} = 2.0$, requesting $u = 1.5$ applies 1.5 (`saturated=False`, $x_1 = 3.5$), while requesting $u = 6.0$ clamps to +2.0 (`saturated=True`, $x_1 = 4.0$).
2. **Rate-Limited & Amplitude-Saturated Sequence:** Starting from 0.0 with $\Delta u_{\max} = 2.0$ and bounds [−4.0, +4.0], constant command requests `[5.0, 5.0, 5.0]` yield `[2.0, 4.0, 4.0]`.
3. **Conceptual Force, Work, and Efficiency:** Net force 12.0 N on 3.0 kg yields $a = 4.0$ m/s²; constant 10.0 N over 2.5 m performs $W = 25.0$ J; converting 100.0 J input into 75.0 J useful work yields $\eta = 0.75$ and $E_{\text{loss}} = 25.0$ J.

## 10. Assumptions

- Deterministic instantaneous discrete virtual step updates unless explicitly calculating conceptual SI acceleration $a = F_{\text{net}}/m$.
- Rigid point masses and constant collinear forces in inertial frames for conceptual SI examples.
- Conservation-compliant energy accounting ($E_{\text{in}} > 0$, $0 \le E_{\text{out}} \le E_{\text{in}}$).

## 11. Common Misconceptions

1. **Confusing sensors and actuators:** Sensors read state; actuators alter state.
2. **Believing a valid command guarantees motion:** Saturation, grid walls, or physical load limits can block or clip commanded changes.
3. **Assuming efficiency can exceed 100%:** Violates conservation of energy (`moebs2016physics`).
4. **Assuming zero work implies zero energy consumption:** A stalled actuator holding a load against gravity performs zero mechanical work ($\Delta s = 0 \implies W = 0, \eta = 0$) while still dissipating supplied energy as heat.

## 12. Limitations and Failure Cases

Invalid inputs ($m \le 0$, $E_{\text{in}} \le 0$, $E_{\text{out}} > E_{\text{in}}$, $u_{\min} > u_{\max}$, negative step limits, unknown grid symbols, `NaN`/`Inf`) raise explicit errors (`ieee2019floating`). Simulated actions omit physical static friction, gear backlash, deadzones, thermal derating, fluid compressibility, wear, and torque-speed trade-offs (`siciliano2009robotics`, Ch. 5; `asada2005mitocw`, Ch. 2).

## 13. Connections to Mathematics, Physics, and Computer Science

- **Mathematics:** Introduces piecewise-linear nonlinear saturation operators and bounded interval mappings.
- **Physics (`physics.mechanics.newtons-second-law`, `physics.mechanics.energy-conservation`):** Grounds physical actuation in Newtonian force–mass–acceleration, SI units (`bipm2026si`), mechanical work, and energy conservation (`moebs2016physics`).
- **Computer Science:** Encodes symbolic grid actions (`UP`, `DOWN`, `LEFT`, `RIGHT`, `STAY`) with defensive boundary guards.

## 14. Inline Scientific Citation Keys

This document cites `siciliano2009robotics`, `iso2021robotics`, `asada2005mitocw`, `moebs2016physics`, `lynch2017modern`, `astrom2021feedback`, `bipm2026si`, and `ieee2019floating`.

## 15. Summary

Actuators model how commands—and, physically, energy—produce bounded state transitions. Combining Newtonian force/work principles, conservation-bounded efficiency ($0 \le \eta \le 1$), and mathematical saturation builds solid scientific literacy safely separated from physical hardware engineering.
