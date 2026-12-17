# Mathematical Derivations — Feedback Control

- **Concept ID:** `robotics.fundamentals.feedback-control` | **Version:** `0.1.0` | **Validation:** `L0` | **License:** `NOASSERTION`

## Derivation 1: Closed-Form Solution and Exact Stability Conditions of the Scalar Recurrence

- **Starting Equations & Variables:** Let $x_k \in \mathbb{R}$ (`sim_unit`) evolve under constant reference $r \in \mathbb{R}$ (`sim_unit`), ideal observation $y_k = x_k$, and proportional feedback $u_k = K_p(r - x_k)$ with dimensionless gain $K_p \in \mathbb{R}$: $x_{k+1} = x_k + K_p(r - x_k)$ for $k = 0, 1, 2, \dots$.
- **Assumptions:** Ideal discrete integrator plant, zero delay, zero saturation, zero bias.
- **Intermediate Transformations & Induction:** Define tracking error $e_k = r - x_k$ (`sim_unit`). Subtracting the state update from $r$ yields $e_{k+1} = r - x_{k+1} = (r - x_k) - K_p(r - x_k) = (1 - K_p)e_k$. Setting $a = 1 - K_p$ (`dimensionless`), mathematical induction on $k \ge 0$ gives:

$$e_k = (1 - K_p)^k e_0, \qquad x_k = r + (1 - K_p)^k(x_0 - r)$$

- **Exact Stability Classification:** For any $e_0 \ne 0$, $\lim_{k\to\infty} e_k = 0$ holds **if and only if** $|1 - K_p| < 1 \iff 0 < K_p < 2$:
  - $K_p < 0$ ($a > 1$): monotonic positive-feedback divergence.
  - $K_p = 0$ ($a = 1$): marginal stasis ($e_k = e_0$).
  - $0 < K_p < 1$ ($0 < a < 1$): monotonic asymptotic convergence.
  - $K_p = 1$ ($a = 0$): deadbeat 1-step convergence ($x_1 = r$).
  - $1 < K_p < 2$ ($-1 < a < 0$): damped oscillatory convergence.
  - $K_p = 2$ ($a = -1$): sustained period-2 oscillation ($e_k = (-1)^k e_0$).
  - $K_p > 2$ ($a < -1$): oscillatory divergence (`ogata1995discrete`; `astrom2021feedback`, Ch. 2, 5).

## Derivation 2: Steady-State Equilibrium Shift Under Constant Sensor Bias

- **Starting Model:** Adding constant bias $b \in \mathbb{R}$ (`sim_unit`) gives $y_k = x_k + b$ and $x_{k+1} = x_k + K_p((r - b) - x_k)$.
- **Transformation & Interpretation:** Defining shifted reference $r_{\text{eff}} = r - b$ and repeating Derivation 1 yields $x_k = (r - b) + (1 - K_p)^k(x_0 - (r - b))$. Whenever $0 < K_p < 2$, $x_k \to x^* = r - b$ while $y_k \to r$ and $e_k \to 0$, proving proportional output feedback cannot eliminate constant measurement bias (`astrom2021feedback`, Ch. 2; `jcgm2012vim`, Clause 2.18).
