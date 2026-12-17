# Mathematical Derivations and Conceptual Reasoning — Actuators

- **Concept ID:** `robotics.fundamentals.actuators` | **Version:** `0.1.0` | **Validation:** `L0` | **License:** `NOASSERTION`

## Derivation 1: Conservation-of-Energy Bound on Idealized Efficiency

- **Starting Equation & Variables:** Under conservation of energy (`moebs2016physics`, Sec. 8.3), total input energy $E_{\text{in}} > 0$ (`J`) equals useful mechanical work output $E_{\text{out}} \ge 0$ (`J`) plus irreversible dissipative losses $E_{\text{loss}} \ge 0$ (`J`): $E_{\text{in}} = E_{\text{out}} + E_{\text{loss}}$.
- **Intermediate Transformation & Units:** Dividing by $E_{\text{in}} > 0$ gives $1 = \eta + E_{\text{loss}}/E_{\text{in}}$, or $\eta = 1 - E_{\text{loss}}/E_{\text{in}}$ (`dimensionless`, `bipm2026si`).
- **Interpretation & Boundary Cases:** Non-negativity of $E_{\text{out}}$ and $E_{\text{loss}}$ strictly enforces $0 \le \eta \le 1$. Lossless idealization ($E_{\text{loss}} = 0$) gives $\eta = 1$; stalled operation ($E_{\text{out}} = 0$, e.g., zero displacement) yields $\eta = 0$ and $E_{\text{loss}} = E_{\text{in}}$; $E_{\text{out}} > E_{\text{in}}$ implies unphysical energy creation and raises `ValueError` in `examples.py`.

## Derivation 2: Work–Kinetic-Energy Link Under Constant Collinear Force

- **Starting Equations & Assumptions:** For a rigid point mass $m > 0$ (`kg`) accelerating along a line from speed $v_0$ to $v_1$ (`m/s`) under constant net collinear force $F_{\text{net}} = ma$ (`N`) over displacement $\Delta s$ (`m`) (`moebs2016physics`, Sec. 5.3, 7.1, 7.3), constant-acceleration kinematics gives $\Delta s = (v_1^2 - v_0^2)/(2a)$.
- **Transformation & Units:** Substituting into $W_{\text{net}} = F_{\text{net}}\Delta s$:

$$W_{\text{net}} = (ma)\left(\frac{v_1^2 - v_0^2}{2a}\right) = \frac{1}{2}mv_1^2 - \frac{1}{2}mv_0^2 = \Delta K$$

confirming dimensional coherence (`N * m = kg * m^2 / s^2 = J`).

## Structured Conceptual Reasoning 3: Why Saturation Breaks Linear Superposition

Formal electrical winding and hydraulic fluid-circuit derivations are intentionally omitted because hardware engineering lies outside this non-operational beginner module. Instead, we prove mathematically that $\operatorname{sat}(u;\; -u_{\max}, u_{\max})$ is **nonlinear** for every $u_{\max} > 0$: taking $u_1 = u_2 = 0.75 u_{\max}$ gives $\operatorname{sat}(u_1) + \operatorname{sat}(u_2) = 1.5 u_{\max}$, whereas $\operatorname{sat}(u_1 + u_2) = \operatorname{sat}(1.5 u_{\max}) = 1.0 u_{\max} \ne 1.5 u_{\max}$. Failure of additivity demonstrates why linear feedback models must be revisited whenever commands clip against actuator bounds (`astrom2021feedback`, Ch. 11).
