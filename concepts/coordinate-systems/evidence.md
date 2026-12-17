# Scientific Evidence Record — Coordinate Systems

- **Concept ID:** `robotics.fundamentals.coordinate-systems` | **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION` | **Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance

Primary robotics, linear algebra, metrology, and floating-point standards were directly verified prior to authoring original educational theory, mathematical derivations, Indonesian learning notes, and pure-Python examples. No copyrighted textbook text, diagrams, or code were reproduced.

| Scientific Claim | Citation Key | Verified Source Location | Relationship & Scope |
| --- | --- | --- | --- |
| 2D rigid-body motions, SO(2) proper rotation matrices, orthogonality, SE(2) transforms | `lynch2017modern` | Ch. 3 Sec. 3.1 (p. 62), Sec. 3.2.1 (p. 68) | Direct mathematical basis for planar frame transforms |
| Frame descriptions vs. passive mappings vs. active geometric operators | `craig2018robotics` | Ch. 2 Sec. 2.2–2.4 (Global Ed. p. 29 ff.) | Active vs. passive sign conventions |
| 2x2 matrix multiplication, orthogonal matrices $Q^T Q = I$, length/dot-product preservation | `strang2023linear` | Ch. 1 (Sec. 1.2, 1.4), Ch. 4 (Sec. 4.1, 4.4), Ch. 8 | Local linear-algebra primer and isometry proof |
| Radian as coherent SI derived unit of plane angle (dimension one) | `bipm2026si` | Sec. 2.3.4, Sec. 5.4.7 (9th ed. v4.01, June 2026) | Authoritative unit classification |
| Standardized right-handed robotics coordinate terminology | `iso2021robotics` | ISO 8373:2021 Vocabulary | International vocabulary alignment |
| Binary64 floating-point precision, $\cos(\pi/2)$ residuals, finite input validation | `ieee2019floating` | IEEE Std 754-2019 (pp. 1–84) | Justifies 10⁻¹² tolerances and NaN/Inf guards |

## 2. Verified Findings, Proposed Explanations, and Unresolved Claims

- **Verified Findings:** 2D rotation matrix derivation, orthogonality ($R^T R = I_2, \det R = +1$), Euclidean distance invariance, exact inverse transform, and SE(2) non-commutativity were proven analytically and cross-checked to 50 decimal digits.
- **Proposed Explanations:** Original spatial prose tables, notebook-on-desk analogy, Indonesian pedagogical phrasing (`learn.id.md`), and classroom Python API signatures (`examples.py`) are newly authored L0 drafts.
- **Unresolved Claims & Remaining Uncertainties:** Pedagogical suitability for Indonesian learners, formal third-party rights status reconciliation, and extension to 3D `SO(3)` remain unverified by independent human reviewers.

## 3. Mathematical and Computational Verification Methods

- **Independent Expected-Value Reasoning:** All 14 test cases in `test_cases.json` use analytically derived expectations (special angles 0, ±π/2, π, 2π, exact 3-4-5 vectors, exact orthogonality invariants) computed independently of `examples.py`.
- **Actual Execution Status:** **PASS (Pre-export Python 3.11.8 sandbox):** `ast.parse` and `py_compile` passed (`__future__`, `math`, `typing` only); **14/14** strict RFC-8259 JSON cases + **2/2** direct `NaN`/`Inf` probes passed. Repository CI and official `AZWORXSCIENCE/core/validator.py` CLI are **NOT RUN**.

## 4. Numerical Limitations, Simulation Assumptions, and Physical Distinction

- **Numerical Limitations:** Irrational constants ($\pi$, $\sqrt{3}$) leave $O(10^{-16})$ trigonometric residuals in binary64 arithmetic.
- **Simulation Assumptions:** Flat 2D Euclidean space, massless rigid virtual frames, right-handed CCW positive angles, and exact finite coordinates.
- **Abstract Simulation vs. Physical Robots:** Physical robotic frames experience machining tolerances, sensor mounting misalignments, structural compliance, thermal expansion, and 3D rotational non-commutativity omitted here.

## 5. Governance Disclosures

- **AI-Generated Research Disclosure:** Drafted and sandbox-checked by Gemini Deep Research (2026-12-17) under AZWORXSCIENCE Mission 08 instructions.
- **Pending Independent Human Review:** Required prior to upgrading beyond validation level `L0`; software tests alone do not confer L3/L4 scientific validation.
- **Pending Formal Rights Clearance:** License remains `NOASSERTION` and validation remains `L0`.
