# Scientific Evidence Record — Virtual Sensors

- **Concept ID:** `robotics.fundamentals.virtual-sensors` | **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION` | **Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance

International metrology guidance (BIPM SI, JCGM VIM, JCGM GUM) and academic robotics and digital-control references were verified directly to create strictly non-operational synthetic measurement models.

| Scientific Claim | Citation Key | Verified Source Location | Relationship & Scope |
| --- | --- | --- | --- |
| Canonical definitions of measurand, accuracy, precision, error, bias, uncertainty, sensor, resolution | `jcgm2012vim` | JCGM 200:2012 Clauses 1.1, 2.1–2.26, 3.8, 4.14–4.20 | Primary metrological vocabulary |
| Rectangular quantization standard uncertainty $u_q = \Delta/(2\sqrt{3})$ | `jcgm2008gum` | JCGM 100:2008 Clauses 4.3.7, 5.1.2, Annex F.2.2.1 | Primary derivation basis |
| Coherent SI unit consistency across additive measurement terms | `bipm2026si` | Sec. 2.3.1, 2.3.4, 5.4.7 (9th ed. v4.01, June 2026) | Unit coherence |
| Latent states $x_t$ vs. noisy/partial observations $z_t$ | `thrun2005probabilistic` | Ch. 2, Ch. 6 Sec. 6.1–6.3 | Robotics perception abstraction |
| Proprioceptive vs. exteroceptive sensor classification | `siciliano2009robotics` | Ch. 5 (Actuators and Sensors) | Scientific literacy taxonomy |
| Sampled-data vs. amplitude-quantized digital signals | `ogata1995discrete` | Ch. 1 Sec. 1-1 | Sampling & quantization distinction |
| Round-half-to-even tie rule and finite input validation | `ieee2019floating` | IEEE Std 754-2019 (pp. 1–84) | Explains `round(2.5) == 2.0` |

## 2. Verified Findings, Proposed Explanations, and Unresolved Claims

- **Verified Findings:** Bias–variance MSE decomposition, GUM rectangular quantization integral, exact Series A/B statistics, and local-PRNG seeded determinism were derived analytically and cross-checked in Python 3.11.8.
- **Proposed Explanations:** Archery analogy, Indonesian learning notes (`learn.id.md`), and pure-Python measurement utilities (`examples.py`) are original L0 drafts.
- **Unresolved Claims & Remaining Uncertainties:** Independent human metrology review, pedagogical review of Indonesian terminology, and formal rights clearance for JCGM/IEEE secondary references remain deferred.

## 3. Mathematical and Computational Verification Methods

- **Independent Expected-Value Reasoning:** All 13 test expectations derive from closed-form algebra and exact rational arithmetic independently of `examples.py`.
- **Actual Execution Status:** **PASS (Pre-export Python 3.11.8 sandbox):** `ast.parse` and `py_compile` passed (`__future__`, `math`, `random`, `typing` only); **13/13** strict RFC-8259 JSON cases + seeded Gaussian determinism + **2/2** direct `NaN`/`Inf` probes passed. Repository CI and official `AZWORXSCIENCE/core/validator.py` CLI are **NOT RUN**.

## 4. Numerical Limitations, Simulation Assumptions, and Physical Distinction

- **Numerical Limitations:** Binary64 arithmetic incurs $O(10^{-16})$ rounding during quantization division/multiplication (`val / res * res`); tie-to-even rounding applies to exact half-integers.
- **Simulation Assumptions:** Additive error structure, i.i.d. zero-mean Gaussian noise via local `random.Random(seed)`, bounded sample count (`MAX_SAMPLES = 500`), explicit `None` dropouts.
- **Abstract Simulation vs. Physical Instruments:** Physical transducers suffer thermal drift, hysteresis, nonlinear gain saturation, cross-axis coupling, and occlusion omitted here. Real sensor interfaces, surveillance, identification, and target tracking are excluded.

## 5. Governance Disclosures

- **AI-Generated Research Disclosure:** Drafted and sandbox-checked by Gemini Deep Research (2026-12-17) under AZWORXSCIENCE Mission 08 instructions.
- **Pending Independent Human Review & Formal Rights Clearance:** Validation remains `L0` and license remains `NOASSERTION`.
