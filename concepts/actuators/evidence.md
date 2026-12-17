# Scientific Evidence Record — Actuators

- **Concept ID:** `robotics.fundamentals.actuators` | **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION` | **Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance

ISO robotics vocabulary, classical mechanics texts, and university robotics references were verified directly to develop strictly non-operational scientific-literacy explanations and bounded mathematical actuation models.

| Scientific Claim | Citation Key | Verified Source Location | Relationship & Scope |
| --- | --- | --- | --- |
| Formal definitions of actuator, joint, and degree of freedom | `iso2021robotics` | ISO 8373:2021 Clauses 4.1, 4.8, 5.4 | Canonical international vocabulary |
| Electric, hydraulic, and pneumatic actuator taxonomy | `siciliano2009robotics` | Ch. 5 (Actuators and Sensors) | Scientific literacy only |
| Conceptual actuation energy-domain framing | `asada2005mitocw` | MIT 2.12 Lecture Notes, Ch. 2 | University overview (no hardware recipes) |
| Newton's second law, mechanical work, work-energy theorem, energy conservation | `moebs2016physics` | Sec. 5.3, 7.1, 7.3, 8.3 | Classical mechanics prerequisites |
| Configuration-space DOF interpretation | `lynch2017modern` | Ch. 2 Sec. 2.1 (p. 12) | DOF framing |
| System input–output abstraction and saturation nonlinearity | `astrom2021feedback` | Ch. 3, Ch. 11 | Connects bounded actions to control |
| Coherent SI units (`N`, `J`, `kg`, `m/s²`) and dimensionless efficiency | `bipm2026si` | Sec. 2.3.4, 5.4.7 | Dimensional accuracy |
| Binary64 finite input validation and tolerances | `ieee2019floating` | IEEE Std 754-2019 (pp. 1–84) | Numerical discipline |

## 2. Verified Findings, Proposed Explanations, and Unresolved Claims

- **Verified Findings:** Conservation-of-energy efficiency bound ($0 \le \eta \le 1$), collinear work–kinetic-energy equivalence, non-additivity of saturation, and all 13 test expectations were proven analytically and cross-checked in Python 3.11.8.
- **Proposed Explanations:** Faucet analogy, Indonesian materials (`learn.id.md`), and toy Python functions (`examples.py`) are original L0 drafts.
- **Unresolved Claims & Remaining Uncertainties:** Independent human domain/pedagogical review and formal license clearance across referenced standards remain deferred.

## 3. Mathematical and Computational Verification Methods

- **Independent Expected-Value Reasoning:** All 13 test expectations come directly from exact hand calculations ($12/3$, $10 \times 2.5$, $75/100$, rate-limit `[2, 4, 4]`, west wall clamping).
- **Actual Execution Status:** **PASS (Pre-export Python 3.11.8 sandbox):** `ast.parse` and `py_compile` passed (`__future__`, `math`, `typing` only); **13/13** strict RFC-8259 JSON cases + **2/2** direct `NaN`/`Inf` probes passed. Repository CI and official `AZWORXSCIENCE/core/validator.py` CLI are **NOT RUN**.

## 4. Numerical Limitations, Simulation Assumptions, and Physical Distinction

- **Numerical Limitations:** Binary64 arithmetic applies to continuous SI ratios and rate-limited sequences with 10⁻¹² tolerance; grid actions use exact integer logic.
- **Simulation Assumptions:** Bounded sequences (`MAX_SEQUENCE_LENGTH = 500`), bounded grids (`MAX_GRID_DIM = 100`), rigid point-mass collinear SI examples, and energy conservation ($E_{\text{out}} \le E_{\text{in}}$).
- **Abstract Simulation vs. Physical Actuation:** Virtual actions omit stiction, gear backlash, deadzone, thermal derating, torque-speed curves, wiring, motor selection, mechanical sizing, and physical operating instructions.

## 5. Governance Disclosures

- **AI-Generated Research Disclosure:** Drafted and sandbox-checked by Gemini Deep Research (2026-12-17) under AZWORXSCIENCE Mission 08 instructions.
- **Pending Independent Human Review & Formal Rights Clearance:** Validation remains `L0` and license remains `NOASSERTION`.
