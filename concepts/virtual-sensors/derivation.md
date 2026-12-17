# Mathematical Derivations — Virtual Sensors

- **Concept ID:** `robotics.fundamentals.virtual-sensors` | **Version:** `0.1.0` | **Validation:** `L0` | **License:** `NOASSERTION`

## Derivation 1: Mean Squared Error (MSE) Decomposition into Bias and Variance

- **Starting Model & Variables:** Let $x \in \mathbb{R}$ (`sim_unit`) be a fixed measurand and $Y = x + b + \varepsilon$ be a scalar virtual observation with constant systematic bias $b \in \mathbb{R}$ (`sim_unit`) and zero-mean random perturbation $\varepsilon$ satisfying $E[\varepsilon] = 0$ and $\operatorname{Var}(\varepsilon) = \sigma^2 \ge 0$ (`sim_unit^2`).
- **Intermediate Transformations:** Since $E[Y] = x + b$ and total error $e = Y - x = b + \varepsilon$:

$$\operatorname{MSE} = E[(Y - x)^2] = E[(b + \varepsilon)^2] = b^2 + 2b\,E[\varepsilon] + E[\varepsilon^2] = b^2 + \sigma^2$$

- **Final Result, Units & Boundary Cases:** $\operatorname{RMSE} = \sqrt{b^2 + \sigma^2}$ (`sim_unit`). When $\sigma = 0$ and $b \ne 0$, precision is perfect yet $\operatorname{RMSE} = |b| > 0$, proving rigorously why high precision does not imply high accuracy (`jcgm2012vim`, Clauses 2.13, 2.15).

## Derivation 2: Standard Uncertainty of Uniform Digital Quantization (GUM Rectangular Model)

- **Starting Equations & Assumptions:** Uniform mid-tread quantization $y_q = \Delta\cdot\operatorname{round}(y/\Delta)$ with $\Delta > 0$ (`sim_unit`) bounds quantization error $e_q = y_q - y$ inside $[-a, +a]$ where half-width $a = \Delta/2$. Following JCGM 100:2008 (`jcgm2008gum`, Clause 4.3.7 & Annex F.2.2.1), when no sub-bin position information is available, $e_q$ is modeled by a continuous uniform (rectangular) density $f(e_q) = 1/(2a) = 1/\Delta$ on $[-a, a]$ and 0 elsewhere.
- **Intermediate Integration:** By symmetry $E[e_q] = \int_{-a}^{a} \frac{e_q}{2a}\,de_q = 0$. The variance $u_q^2 = E[e_q^2]$ integrates to:

$$u_q^2 = \int_{-a}^{a} \frac{e_q^2}{2a}\,de_q = \frac{1}{2a}\left[\frac{e_q^3}{3}\right]_{-a}^{a} = \frac{a^2}{3} = \frac{\Delta^2}{12}$$

- **Final Result, Units & Limitations:** Taking the positive square root yields $u_q = \frac{a}{\sqrt{3}} = \frac{\Delta}{2\sqrt{3}}$ (`sim_unit`). For $\Delta = 0.6$, $u_q = 0.1\sqrt{3} \approx 0.173205080756888$. **Boundary limitation:** For a static constant true value $x$, $e_q$ acts as a fixed deterministic offset rather than a random variable (`jcgm2008gum`, Annex F.2.2.1).
