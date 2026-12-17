# Feedback Control

## 1. Concept Identity and Version

- **Concept ID:** `robotics.fundamentals.feedback-control`
- **Title:** Feedback Control | **Domain:** `robotics` | **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (Draft — pending independent human scientific review and formal rights clearance) | **License:** `NOASSERTION`
- **Prerequisites:** `robotics.fundamentals.virtual-sensors`, `robotics.fundamentals.actuators`, `math.functions.linear-functions`

## 2. Introduction

**Feedback** is the mechanism by which a system compares an **observed state** $y_k$ against a desired **reference value** $r$ and uses the resulting **mathematical error** $e_k = r - y_k$ to determine its next corrective action $u_k$ (`astrom2021feedback`, Ch. 1–2). Feedback unites `virtual-sensors` and `actuators` into a **closed loop** analyzed via elementary linear functions (`math.functions.linear-functions`). All examples here use a transparent scalar discrete-time recurrence and bounded 1D virtual grid states; physical controller tuning, real-time equipment interfaces, vehicle controllers, and safety-critical control implementations are strictly excluded.

## 3. Learning Objectives

1. Define feedback and contrast open-loop versus closed-loop mathematical architectures.
2. Formulate and solve a first-order scalar discrete-time proportional feedback recurrence relation locally.
3. Derive exact gain conditions separating positive-feedback divergence, marginal stasis, monotonic convergence, deadbeat convergence, damped oscillation, sustained oscillation, and oscillatory divergence.
4. Explain the conceptual mathematical roles of proportional (P), integral (I), and derivative (D) terms alongside measurement uncertainty (bias and noise) and command saturation.
5. Distinguish mathematical convergence of an abstract recurrence from the reliability and safety of physical systems.

## 4. Definitions

- **Open-Loop vs. Closed-Loop System:** An open-loop system applies predetermined actions without inspecting resulting states; a closed-loop (feedback) system computes action $u_k$ from observed output $y_k$ (`astrom2021feedback`, Ch. 1; `lynch2017modern`, Sec. 11.1).
- **Reference Value ($r$), Observed State ($y_k$), and Mathematical Error ($e_k = r - y_k$):** Desired target, virtual sensor readout (`jcgm2012vim`), and signed tracking discrepancy.
- **Discrete-Time Recurrence Relation (Local Primer):** An iterative rule expressing $x_{k+1}$ as a function of $x_k$ (and inputs), generating a sequence $\{x_0, x_1, x_2, \dots\}$ (`ogata1995discrete`).
- **Negative vs. Positive Feedback:** Negative feedback ($K_p > 0$) opposes current error to pull state toward $r$; positive feedback ($K_p < 0$) reinforces error, pushing state monotonically away from $r$ (`astrom2021feedback`, Ch. 2).
- **Equilibrium ($x^*$) and Elementary Stability:** A fixed point $x_{k+1} = x_k = x^*$ is asymptotically stable when trajectories converge to $x^*$, marginally stable when error remains bounded without decaying (e.g., period-2 oscillation), and unstable when $|e_k| \to \infty$ (`astrom2021feedback`, Ch. 5; `ogata1995discrete`).

## 5. Mathematical Foundations

### 5.1 Closed-Loop Cycle and Complete Stability Regimes

At discrete step $k$, one closed-loop iteration executes four ordered equations: (1) virtual observation $y_k = x_k + b + \varepsilon_k$; (2) tracking error $e_k = r - y_k$; (3) proportional law $u_k = K_p e_k$; and (4) bounded virtual actuation $x_{k+1} = x_k + \operatorname{sat}(u_k;\; -u_{\max}, u_{\max})$. For the ideal unbiased, unsaturated scalar recurrence $x_{k+1} = x_k + K_p(r - x_k)$, setting multiplier $a = 1 - K_p$ yields $e_k = a^k e_0$ (`ogata1995discrete`; `lynch2017modern`, Sec. 11.2):

| Gain Regime ($K_p$) | Multiplier $a = 1 - K_p$ | Qualitative Behavior | Stability Classification |
| --- | --- | --- | --- |
| $K_p < 0$ | $a > 1$ | Positive feedback; monotonic error growth | **Unstable (Monotonic Divergence)** |
| $K_p = 0$ | $a = 1$ | Zero correction ($x_k = x_0$) | **Marginal Stasis** |
| $0 < K_p < 1$ | $0 < a < 1$ | Smooth monotonic decay without overshoot | **Asymptotically Stable (Monotonic)** |
| $K_p = 1$ | $a = 0$ | Exact target reached in 1 step | **Asymptotically Stable (Deadbeat)** |
| $1 < K_p < 2$ | $-1 < a < 0$ | Alternating decaying overshoot/undershoot | **Asymptotically Stable (Damped Oscillation)** |
| $K_p = 2$ | $a = -1$ | Undamped period-2 oscillation around $r$ | **Marginally Stable (Sustained Oscillation)** |
| $K_p > 2$ | $a < -1$ | Alternating exponential blowup | **Unstable (Oscillatory Divergence)** |

### 5.2 Conceptual Overview of P, I, and D Terms and Measurement Uncertainty

In introductory control theory (`astrom2021feedback`, Ch. 11; `craig2018robotics`, Ch. 9), three mathematical error terms serve complementary roles: **Proportional (P)** ($K_p e_k$) responds to present error; **Integral (I)** ($K_i \sum_{j=0}^{k} e_j\Delta t$) accumulates persistent past error—but risks **integrator windup** under saturation; and **Derivative (D)** ($K_d(e_k - e_{k-1})/\Delta t$) anticipates error trends—but amplifies high-frequency measurement noise (`jcgm2012vim`). Under measurement uncertainty, constant sensor bias $b$ silently shifts true steady state to $x^* = r - b$, while random or quantized measurement jitter prevents exact rest and injects perpetual fluctuations around equilibrium.

## 6. Scientific Principles

1. **Contraction Condition ($|1 - K_p| < 1$):** Discrete asymptotic convergence requires strictly $0 < K_p < 2$ (`ogata1995discrete`).
2. **Bias Invisibility to Output Feedback:** Because the controller only observes $y_k = x_k + b$, driving observed error $r - y_k \to 0$ locks the latent state to $x^* = r - b$.
3. **Saturation Nonlinearity:** Clamping $|u_k| \le u_{\max}$ creates constant-rate slew segments when $|K_p e_k| > u_{\max}$ before entering exponential convergence near $r$.

## 7. Relevant Equations

1. Tracking error: $e_k = r - y_k$ (`sim_unit`).
2. Proportional law: $u_k = K_p e_k$ (`sim_unit`, `dimensionless`).
3. Closed-loop recurrence: $x_{k+1} = (1 - K_p)x_k + K_p r$ (`sim_unit`).
4. Closed-form error: $e_k = (1 - K_p)^k e_0$ (`sim_unit`).
5. Conceptual discrete PID sum: $u_k = K_p e_k + K_i\sum_{j=0}^{k} e_j\Delta t + K_d(e_k - e_{k-1})/\Delta t$.
6. Biased equilibrium: $x^* = r - b$ (`sim_unit`).

## 8. Abstract Computational Models

`examples.py` provides six deterministic, bounded (`MAX_STEPS = 500`), pure Python 3 functions: `compute_error`, `classify_scalar_feedback_regime`, `simulate_scalar_feedback`, `analytical_scalar_feedback_state`, `conceptual_discrete_pid_terms`, and `simulate_bounded_grid_feedback_1d`.

## 9. Worked Examples (Independently Verified Numerical Sequences)

| Scenario | Parameters ($x_0, r, K_p$, modifiers) | Exact State Sequence $[x_0, x_1, \dots]$ | Observed Behavior |
| --- | --- | --- | --- |
| Monotonic convergence | $x_0=0, r=10, K_p=0.5$ | `[0.0, 5.0, 7.5, 8.75, 9.375]` | Halves error each step |
| Deadbeat convergence | $x_0=2, r=10, K_p=1.0$ | `[2.0, 10.0, 10.0, 10.0]` | Exact equilibrium in 1 step |
| Damped oscillation | $x_0=0, r=8, K_p=1.5$ | `[0.0, 12.0, 6.0, 9.0, 7.5]` | Alternating decay ($a = -0.5$) |
| Sustained oscillation | $x_0=0, r=10, K_p=2.0$ | `[0.0, 20.0, 0.0, 20.0, 0.0]` | Period-2 boundary ($a = -1$) |
| Oscillatory divergence | $x_0=0, r=4, K_p=2.5$ | `[0.0, 10.0, -5.0, 17.5]` | Exponential blowup ($a = -1.5$) |
| Positive feedback | $x_0=0, r=4, K_p=-0.5$ | `[0.0, -2.0, -5.0, -9.5]` | Monotonic divergence ($a = 1.5$) |
| Biased sensor equilibrium | $x_0=0, r=10, K_p=1.0, b=2.0$ | `[0.0, 8.0, 8.0]` | Settles at $r - b = 8.0$ |
| Saturated proportional | $x_0=0, r=10, K_p=0.5, u_{\max}=3.0$ | `[0.0, 3.0, 6.0, 8.0, 9.0]` | Clamped steps 1–2, linear 3–4 |
| Bounded 1D integer grid | start 0, target 5, grid [0, 10], max step 2 | `[0, 2, 4, 5, 5, 5]` | Bounded integer grid convergence |

## 10. Assumptions

Ideal first-order discrete integrator plant with zero transport delay, constant $r$ and $K_p$, synchronous step index $k$, and strictly classroom educational scope.

## 11. Common Misconceptions

1. **Believing higher $K_p$ always improves tracking:** In discrete time, $K_p > 1$ introduces overshoot and $K_p \ge 2$ destroys asymptotic stability.
2. **Believing closed-loop feedback automatically fixes sensor bias:** Feedback trusts $y_k$ and settles at $x^* = r - b$.
3. **Equating mathematical convergence with real-world reliability:** Physical systems exhibit inertia, delays, unmodeled resonances, noise, and hardware failures that can destabilize loops predicted to converge by a 1D recurrence.

## 12. Limitations and Failure Cases

Unstable gains over many steps overflow binary64 floats (`OverflowError`; `ieee2019floating`); negative step counts or $\Delta t \le 0$ in PID division raise `ValueError`. Real robotic systems are multi-order, nonlinear, coupled, and time-delayed (`astrom2021feedback`, Ch. 5; `lynch2017modern`, Ch. 11).

## 13. Connections to Mathematics, Physics, and Computer Science

- **Mathematics (`math.functions.linear-functions`):** Connects affine recurrences $x_{k+1} = ax_k + c$ and geometric progressions directly to discrete stability.
- **Robotics (`virtual-sensors`, `actuators`):** Closes the perception–action loop while revealing bias and saturation effects.
- **Computer Science:** Implements deterministic discrete-time iteration and bounded integer state stepping.

## 14. Inline Scientific Citation Keys

This document cites `astrom2021feedback`, `ogata1995discrete`, `lynch2017modern`, `craig2018robotics`, `jcgm2012vim`, and `ieee2019floating`.

## 15. Summary

Feedback control iteratively reduces discrepancy $e_k = r - y_k$ toward reference $r$. Exact analysis of $x_{k+1} = x_k + K_p(r - x_k)$ proves convergence if and only if $0 < K_p < 2$ and exposes how sensor bias shifts equilibrium to $r - b$ and saturation bounds transients—building sound conceptual intuition strictly separated from operational controller deployment.
