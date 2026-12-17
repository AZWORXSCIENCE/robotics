# Scientific Evidence Record — Feedback Control

- **Concept ID:** `robotics.fundamentals.feedback-control` | **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION` | **Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance

Foundational control-theory and robotics textbooks plus international metrology and floating-point standards were verified directly to establish discrete-time scalar feedback stability, bias equilibrium shifts, and conceptual PID structure within non-operational classroom boundaries.

| Scientific Claim | Citation Key | Verified Source Location | Relationship & Scope |
| --- | --- | --- | --- |
| Open- vs. closed-loop, positive/negative feedback, stability, conceptual PID & windup | `astrom2021feedback` | 2nd ed. (2021): Ch. 1, 2, 5, 11 | Primary control-theory foundation |
| Discrete-time difference equations & unit-circle stability $|a| < 1$ | `ogata1995discrete` | 2nd ed. (1995): Ch. 1 & discrete stability | Direct basis for $0 < K_p < 2$ |
| Error dynamics in robotic control loops | `lynch2017modern` | Ch. 11 Sec. 11.1–11.2 (pp. 404–406) | Robotics context |
| Introductory linear feedback framing | `craig2018robotics` | Ch. 9 (Global Ed. p. 293) | Conceptual background only |
| Measurement bias in observed state $y_k$ | `jcgm2012vim` | JCGM 200:2012 Clause 2.18 | Explains equilibrium shift $r - b$ |
| Binary64 overflow & tolerance rules | `ieee2019floating` | IEEE Std 754-2019 (pp. 1–84) | Numerical validation basis |

## 2. Verified Findings, Proposed Explanations, and Unresolved Claims

- **Verified Findings:** Inductive proof of $e_k = (1 - K_p)^k e_0$, complete 7-regime classification, biased equilibrium $x^* = r - b$, and all rational sequences (`fractions.Fraction`) were verified independently.
- **Proposed Explanations:** Water-glass and jumping-line analogies, Indonesian materials (`learn.id.md`), and classroom Python utilities (`examples.py`) are original L0 drafts.
- **Unresolved Claims & Remaining Uncertainties:** Independent human control-theory and pedagogical review plus formal license reconciliation remain deferred.

## 3. Mathematical and Computational Verification Methods

- **Independent Expected-Value Reasoning:** Every sequence in `test_cases.json` was computed with exact rational fractions prior to executing `examples.py`.
- **Actual Execution Status:** **PASS (Pre-export Python 3.11.8 sandbox):** `ast.parse` and `py_compile` passed (`__future__`, `math`, `typing` only); **13/13** strict RFC-8259 JSON cases + **7/7** stability regime labels + **2/2** direct `NaN`/`Inf` probes passed. Repository CI and official `AZWORXSCIENCE/core/validator.py` CLI are **NOT RUN**.

## 4. Numerical Limitations, Simulation Assumptions, and Physical Distinction

- **Numerical Limitations:** Divergent gains ($|1 - K_p| > 1$) over large step counts overflow binary64 floats (`OverflowError`); bounded to `MAX_STEPS = 500`.
- **Simulation Assumptions:** Ideal first-order discrete integrator with zero delay, constant $r$ and $K_p$, and synchronous discrete updates.
- **Abstract Simulation vs. Physical Robots:** Mathematical convergence of a 1D scalar recurrence does not guarantee real-world reliability or safety; physical systems experience multi-order inertia, transport delays, noise amplification, resonance, and hardware failures. Excludes physical controller tuning, real-time interfaces, vehicle controllers, and safety-critical implementations.

## 5. Governance Disclosures

- **AI-Generated Research Disclosure:** Drafted and sandbox-checked by Gemini Deep Research (2026-12-17) under AZWORXSCIENCE Mission 08 instructions.
- **Pending Independent Human Review & Formal Rights Clearance:** Validation remains `L0` and license remains `NOASSERTION`.
