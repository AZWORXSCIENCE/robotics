# Mathematical Derivations — Coordinate Systems

- **Concept ID:** `robotics.fundamentals.coordinate-systems` | **Version:** `0.1.0` | **Validation:** `L0` | **License:** `NOASSERTION`

## Derivation 1: Two-Dimensional Counterclockwise Rotation Matrix $R(\theta)$

- **Starting Equations & Variable Definitions:** Represent a planar point $P$ in flat Euclidean space $\mathbb{R}^2$ using polar radius $r \ge 0$ (`sim_unit` or `m`) and initial polar angle $\phi \in \mathbb{R}$ (`rad`): $x = r\cos\phi$, $y = r\sin\phi$.
- **Coordinate Conventions & Assumptions:** Right-handed 2D Cartesian frame ($+x$ right, $+y$ up); positive rotation angle $\theta \in \mathbb{R}$ (`rad`) measured counterclockwise about the origin; rigid active rotation preserves radius $r$ and increments angle from $\phi$ to $\phi + \theta$.
- **Intermediate Transformations:** Applying the trigonometric angle-addition identities (`math.trigonometry.right-triangles`):

$$x' = r\cos(\phi + \theta) = (r\cos\phi)\cos\theta - (r\sin\phi)\sin\theta = x\cos\theta - y\sin\theta$$
$$y' = r\sin(\phi + \theta) = (r\cos\phi)\sin\theta + (r\sin\phi)\cos\theta = x\sin\theta + y\cos\theta$$

- **Applicable Units & Final Result:** Both $(x, y)$ and $(x', y')$ carry identical length units (`sim_unit` or `m`), while entries of $R(\theta)$ are `dimensionless`:

$$\begin{bmatrix} x' \\ y' \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = R(\theta)\mathbf{p}$$

- **Scientific Interpretation & Boundary Cases:** The columns of $R(\theta)$ are the rotated unit basis vectors $\hat{\mathbf{e}}_x$ and $\hat{\mathbf{e}}_y$. At $\theta = 0$, $R(0) = I_2$ leaves every vector invariant. At $\theta = 2\pi$, $R(2\pi) = I_2$ analytically, while binary64 floating-point leaves $\sin(2\pi) \approx -2.449 \times 10^{-16}$ (`ieee2019floating`). For $-\theta$, even/odd trigonometric symmetries give $R(-\theta) = R(\theta)^T$, matching both the inverse rotation and the passive coordinate-frame transformation (`craig2018robotics`, Ch. 2; `lynch2017modern`, Sec. 3.2.1).

## Derivation 2: Orthogonality, Distance Preservation, and Exact Inverse Transformation

- **Starting Equations & Variables:** Let $\mathbf{p}_L, \mathbf{q}_L \in \mathbb{R}^2$ (`sim_unit`) be transformed from local frame $\{L\}$ (at origin $\mathbf{t} \in \mathbb{R}^2$, orientation $\theta \in \mathbb{R}$) to global frame $\{G\}$ via $\mathbf{p}_G = R(\theta)\mathbf{p}_L + \mathbf{t}$ and $\mathbf{q}_G = R(\theta)\mathbf{q}_L + \mathbf{t}$.
- **Orthogonality & Determinant Proof:** Multiplying $R(\theta)^T R(\theta)$ directly (`strang2023linear`, Ch. 4):

$$R(\theta)^T R(\theta) = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} = \begin{bmatrix} \cos^2\theta + \sin^2\theta & 0 \\ 0 & \sin^2\theta + \cos^2\theta \end{bmatrix} = I_2$$

Thus $R(\theta)^{-1} = R(\theta)^T$, and $\det(R(\theta)) = \cos^2\theta + \sin^2\theta = +1$.

- **Distance Invariance Proof:** Setting $\mathbf{d}_L = \mathbf{p}_L - \mathbf{q}_L$ (`sim_unit`), the common translation $\mathbf{t}$ cancels in $\mathbf{p}_G - \mathbf{q}_G = R(\theta)\mathbf{d}_L$. Computing squared Euclidean norm via inner product:

$$\|\mathbf{p}_G - \mathbf{q}_G\|_2^2 = (R(\theta)\mathbf{d}_L)^T (R(\theta)\mathbf{d}_L) = \mathbf{d}_L^T \left(R(\theta)^T R(\theta)\right) \mathbf{d}_L = \mathbf{d}_L^T I_2 \mathbf{d}_L = \|\mathbf{p}_L - \mathbf{q}_L\|_2^2$$

Taking the non-negative square root yields $\|\mathbf{p}_G - \mathbf{q}_G\|_2 = \|\mathbf{p}_L - \mathbf{q}_L\|_2$ (`sim_unit`).

- **Exact Inverse Transform:** Subtracting $\mathbf{t}$ from $\mathbf{p}_G = R(\theta)\mathbf{p}_L + \mathbf{t}$ and left-multiplying by $R(\theta)^T$ yields $\mathbf{p}_L = R(\theta)^T(\mathbf{p}_G - \mathbf{t})$.
- **Special Case & Supporting References:** For coincident points ($\mathbf{p}_L = \mathbf{q}_L$), $\mathbf{d}_L = \mathbf{0}$ and both distances evaluate identically to 0. Supported by `lynch2017modern` (Sec. 3.1–3.2.1), `craig2018robotics` (Sec. 2.2–2.4), and `strang2023linear` (Sec. 4.1, 4.4).
