# Coordinate Systems

## 1. Concept Identity and Version

- **Concept ID:** `robotics.fundamentals.coordinate-systems`
- **Title:** Coordinate Systems | **Domain:** `robotics` | **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (Draft — pending independent human scientific review and formal rights clearance) | **License:** `NOASSERTION`
- **Prerequisites:** `math.geometry.vectors-2d`, `math.trigonometry.right-triangles`

## 2. Introduction

Every quantitative statement in robotics—where a virtual agent sits, which direction it faces, or where a landmark lies—remains ambiguous until a **reference frame** is declared. Saying a virtual robot is "two units ahead" is meaningless unless we specify *ahead of which origin* and *along which forward axis*. **Coordinate systems** provide the geometric grammar that assigns exact numerical coordinates to points and orientations in space (`lynch2017modern`; `craig2018robotics`).

In foundational robotics education, two-dimensional (2D) Cartesian reference frames introduce every mathematical structure needed for higher-dimensional spatial modeling: origins, orthogonal axes, position vectors, angular conventions, translation, rotation matrices, frame-to-frame mappings, transformation composition, exact inverses, and geometric invariants. All examples here operate strictly on abstract classroom points and virtual frames, maintaining a clean separation between exact Euclidean geometry and physical robot calibration.

## 3. Learning Objectives

1. Define Cartesian coordinate systems, origins, reference frames, position vectors, and two-dimensional orientation using degrees and radians.
2. Construct two-dimensional proper rotation matrices and apply 2x2 matrix-vector multiplication locally.
3. Distinguish **active** point transformations from **passive** frame rotations while maintaining consistent right-handed sign conventions.
4. Transform points between local and global frames, compute exact inverse transformations, and compose chained rigid-body transformations.
5. Verify orthogonality ($R^T R = I_2$, $\det R = 1$) and Euclidean distance invariance, and diagnose zero-rotation, full-rotation, negative-angle, coincident-point, and floating-point precision cases.

## 4. Definitions

- **Cartesian Coordinate System (2D):** A planar coordinate space defined by an origin $O = (0, 0)$ and two mutually perpendicular unit basis vectors $\hat{\mathbf{e}}_x = (1, 0)^T$ and $\hat{\mathbf{e}}_y = (0, 1)^T$ obeying the right-handed convention ($\hat{\mathbf{e}}_y$ sits +90° counterclockwise from $\hat{\mathbf{e}}_x$) (`craig2018robotics`; `iso2021robotics`).
- **Coordinate Origin:** The distinguished zero reference point $(0, 0)$ of a coordinate frame.
- **Reference Frame ($\{A\}$):** A coordinate origin together with an ordered orthonormal axis pair attached either to a stationary virtual world (**global frame** $\{G\}$) or to a moving virtual object (**local frame** $\{L\}$) (`lynch2017modern`).
- **Position Vector ($\mathbf{p}_A$):** The ordered pair $(x_A, y_A)^T \in \mathbb{R}^2$ specifying displacement from the origin of $\{A\}$ to point $P$, expressed along $\{A\}$'s axes.
- **Two-Dimensional Orientation ($\theta$):** The signed plane angle from global $+\hat{\mathbf{x}}_G$ to local $+\hat{\mathbf{x}}_L$, positive counterclockwise.
- **Radian (`rad`):** The coherent SI derived unit of plane angle, defined as arc length divided by radius (`m/m = 1`, a quantity of dimension one with special name `rad`); one full turn equals $2\pi$ rad = 360° (`bipm2026si`).
- **Translation ($\mathbf{t}$):** A rigid displacement shifting every point by the same constant vector without changing orientation.
- **Rotation ($R(\theta) \in \mathrm{SO}(2)$):** A length- and handedness-preserving linear transformation about the origin (`lynch2017modern`; `strang2023linear`).
- **Orthogonal Matrix:** A square matrix $Q$ whose columns are mutually perpendicular unit vectors, satisfying $Q^T Q = Q Q^T = I$ (`strang2023linear`).
- **Rigid-Body Transformation (Euclidean Isometry):** A combined rotation and translation belonging to $\mathrm{SE}(2)$ that preserves all inter-point distances and angles.

## 5. Mathematical Foundations

### 5.1 Local Primer: 2x2 Matrix Multiplication, Transpose, and Determinant

Because linear algebra is not a separate Mission 08 prerequisite ID, 2x2 matrix operations are defined locally (`strang2023linear`). Multiplying a $2 \times 2$ matrix $A$ by a 2D column vector $\mathbf{v}$ forms a linear combination of the columns of $A$:

$$A\mathbf{v} = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix} \begin{bmatrix} v_x \\ v_y \end{bmatrix} = v_x \begin{bmatrix} a_{11} \\ a_{21} \end{bmatrix} + v_y \begin{bmatrix} a_{12} \\ a_{22} \end{bmatrix} = \begin{bmatrix} a_{11} v_x + a_{12} v_y \\ a_{21} v_x + a_{22} v_y \end{bmatrix}$$

The **transpose** $A^T$ swaps rows and columns ($(A^T)_{ij} = A_{ji}$), the **determinant** is $\det(A) = a_{11}a_{22} - a_{12}a_{21}$, and the **identity matrix** is $I_2 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$.

### 5.2 Accessible Geometric Description of Global Frame $\{G\}$ and Local Frame $\{L\}$

Imagine a flat map table representing global frame $\{G\}$ with origin $O_G = (0, 0)$ at the bottom-left, $+\hat{\mathbf{x}}_G$ pointing East (right), and $+\hat{\mathbf{y}}_G$ pointing North (up). Place a smaller transparent coordinate grid representing local frame $\{L\}$ on the table so that its origin $O_L$ sits at global coordinates $\mathbf{t} = (t_x, t_y)$ and its forward axis $+\hat{\mathbf{x}}_L$ is rotated counterclockwise by angle $+\theta$ relative to $+\hat{\mathbf{x}}_G$, carrying $+\hat{\mathbf{y}}_L$ perpendicular to $+\hat{\mathbf{x}}_L$ at angle $\theta + \pi/2$. To find global coordinates $\mathbf{p}_G$ of a point marked at local coordinates $\mathbf{p}_L = (x_L, y_L)^T$, start at $O_G$, walk to $O_L$ along $\mathbf{t}$, step $x_L$ units along the rotated axis $(\cos\theta, \sin\theta)^T$, and step $y_L$ units along $(-\sin\theta, \cos\theta)^T$:

| Geometric Feature | Global Frame $\{G\}$ | Local Frame $\{L\}$ Expressed in $\{G\}$ |
| --- | --- | --- |
| Frame origin | $(0, 0)$ | $\mathbf{t} = (t_x, t_y)$ |
| Forward axis unit vector | $\hat{\mathbf{x}}_G = (1, 0)^T$ | $\hat{\mathbf{x}}_L = (\cos\theta, \sin\theta)^T$ |
| Left/lateral axis unit vector | $\hat{\mathbf{y}}_G = (0, 1)^T$ | $\hat{\mathbf{y}}_L = (-\sin\theta, \cos\theta)^T$ |
| Point coordinate mapping | $\mathbf{p}_G = R(\theta)\mathbf{p}_L + \mathbf{t}$ | $\mathbf{p}_L = R(\theta)^T(\mathbf{p}_G - \mathbf{t})$ |

### 5.3 Active versus Passive Transformations and Sign Conventions

One of the most frequent sources of sign errors in robotics is conflating **active** and **passive** interpretations of a rotation by $+\theta$ (`craig2018robotics`; `lynch2017modern`):

| Interpretation | Geometric Action | Matrix Applied | Effect on $\mathbf{p} = (1, 0)^T$ at $\theta = +\pi/2$ |
| --- | --- | --- | --- |
| **Active (Operator)** | Coordinate frame stays fixed; point rotates CCW by $+\theta$ | $\mathbf{p}' = R(\theta)\mathbf{p}$ | $(1, 0)^T \mapsto (0, 1)^T$ |
| **Passive (Mapping)** | Point stays fixed; coordinate axes rotate CCW by $+\theta$ | $\mathbf{p}_{\text{new}} = R(\theta)^T\mathbf{p} = R(-\theta)\mathbf{p}$ | $(1, 0)^T \mapsto (0, -1)^T$ |

When converting from a rotated local frame $\{L\}$ (oriented at $+\theta$ relative to $\{G\}$) into $\{G\}$, the columns of $R(\theta)$ express $\{L\}$'s axes in $\{G\}$, so $\mathbf{p}_G = R(\theta)\mathbf{p}_L + \mathbf{t}$. Conversely, mapping from $\{G\}$ into $\{L\}$ subtracts the origin shift first and projects onto $\{L\}$'s axes via $R(\theta)^T$. Mixing clockwise-positive display conventions with counterclockwise-positive mathematical conventions flips the sign of $\sin\theta$ and invalidates every downstream calculation.

## 6. Scientific Principles

1. **Metric Invariance (Isometry):** Rigid transformations neither stretch nor shear space; for any two points $P$ and $Q$, Euclidean distance $\|\mathbf{p}_G - \mathbf{q}_G\|_2 = \|\mathbf{p}_L - \mathbf{q}_L\|_2$, vector lengths, and dot products are strictly invariant (`strang2023linear`).
2. **Orientation Preservation:** Because $\det(R(\theta)) = \cos^2\theta + \sin^2\theta = +1$, proper rotations preserve right-handedness and exclude mirror reflections ($\det = -1$).
3. **Homogeneous Composition and Non-Commutativity:** Writing a 2D rigid transform as a $3 \times 3$ homogeneous matrix lets chained frames compose cleanly via $T_{AC} = T_{AB} T_{BC}$ (`lynch2017modern`, Sec. 3.1):

$$T_{AB} = \begin{bmatrix} R(\theta_{AB}) & \mathbf{t}_{AB} \\ \mathbf{0}^T & 1 \end{bmatrix}, \qquad T_{AC} = T_{AB} T_{BC} = \begin{bmatrix} R(\theta_{AB} + \theta_{BC}) & R(\theta_{AB})\mathbf{t}_{BC} + \mathbf{t}_{AB} \\ \mathbf{0}^T & 1 \end{bmatrix}$$

While pure 2D rotations commute ($R(\alpha)R(\beta) = R(\beta)R(\alpha) = R(\alpha + \beta)$), full rigid transformations combining translation and rotation **do not commute** ($T_{AB} T_{BC} \ne T_{BC} T_{AB}$ in general).

## 7. Relevant Equations

1. Angle conversion: $\theta_{\text{rad}} = \theta_{\text{deg}} \cdot \frac{\pi}{180}$ (`rad` from `deg`, dimensionless factor $\pi/180$).
2. 2D proper rotation matrix: $R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ (`dimensionless`).
3. Orthogonality and determinant: $R(\theta)^T R(\theta) = I_2$ and $\det(R(\theta)) = 1$ (`dimensionless`).
4. Local-to-global rigid transformation: $\mathbf{p}_G = R(\theta)\mathbf{p}_L + \mathbf{t}$ (`sim_unit` or `m`).
5. Exact inverse global-to-local transformation: $\mathbf{p}_L = R(\theta)^T(\mathbf{p}_G - \mathbf{t})$ (`sim_unit` or `m`).
6. Euclidean distance: $d(\mathbf{p}, \mathbf{q}) = \sqrt{(q_x - p_x)^2 + (q_y - p_y)^2}$ (`sim_unit` or `m`).

## 8. Abstract Computational Models

`examples.py` implements nine pure, deterministic Python 3 standard-library functions operating on finite IEEE 754 binary64 coordinates (`ieee2019floating`): `degrees_to_radians`, `radians_to_degrees`, `rotation_matrix_2d`, `rotate_point_2d` (explicitly parameterized by `mode="active"` or `"passive"`), `local_to_global_2d`, `global_to_local_2d`, `compose_transforms_2d`, `euclidean_distance_2d`, and `check_orthogonality_2d`. Every function validates input types, dimensions, and finiteness before computation.

## 9. Worked Examples

1. **Active 30° ($\pi/6$ rad) Rotation and Norm Invariance:** Let $\mathbf{p} = (2, 1)^T$ `sim_unit` and $\theta = \pi/6$ rad ($\cos(\pi/6) = \sqrt{3}/2$, $\sin(\pi/6) = 1/2$). Then $x' = 2(\sqrt{3}/2) - 1(1/2) = \sqrt{3} - 0.5 \approx 1.2320508076$ and $y' = 2(1/2) + 1(\sqrt{3}/2) = 1 + \sqrt{3}/2 \approx 1.8660254038$. Both $\|\mathbf{p}\|_2$ and $\|\mathbf{p}'\|_2$ equal exactly $\sqrt{5} \approx 2.2360679775$ `sim_unit`.
2. **Local-to-Global Mapping and Inverse Recovery:** A local frame sits at $\mathbf{t} = (3, 4)^T$ with $\theta = +90° = \pi/2$ rad, and a local target sits at $\mathbf{p}_L = (2, 0)^T$. Forward mapping yields $\mathbf{p}_G = (0, 2)^T + (3, 4)^T = (3, 6)^T$. Inverse mapping yields $\mathbf{p}_L = R(\pi/2)^T((3, 6)^T - (3, 4)^T) = R(\pi/2)^T(0, 2)^T = (2, 0)^T$.
3. **Non-Commutativity of SE(2) Composition:** Let $T_{AB}$ have $\mathbf{t}_{AB} = (1, 0)^T, \theta_{AB} = \pi/2$ and $T_{BC}$ have $\mathbf{t}_{BC} = (2, 0)^T, \theta_{BC} = \pi/2$. Then $T_{AB}T_{BC}$ produces origin $R(\pi/2)(2, 0)^T + (1, 0)^T = (1, 2)^T$ ($\theta = \pi$), whereas $T_{BC}T_{AB}$ produces origin $R(\pi/2)(1, 0)^T + (2, 0)^T = (2, 1)^T \ne (1, 2)^T$.

## 10. Assumptions

- Flat 2D Euclidean space $\mathbb{R}^2$ with zero curvature.
- Idealized rigid, massless coordinate frames with exact known origins and headings.
- Consistent right-handed Cartesian axes using radians inside trigonometric functions.
- Finite IEEE 754 binary64 floating-point arithmetic (`ieee2019floating`).

## 11. Common Misconceptions

1. **Passing degrees into standard trigonometric functions:** Python's `math.sin` and `math.cos` expect radians; `math.sin(90)` evaluates $\sin(90\text{ rad}) \approx 0.894$, not 1.0.
2. **Swapping active and passive rotation signs:** Rotating axes by $+\theta$ changes a fixed point's coordinates by $R(\theta)^T = R(-\theta)$, not $R(+\theta)$ (`craig2018robotics`).
3. **Forgetting to rotate the inverse translation:** Inverting $\mathbf{p}_G = R\mathbf{p}_L + \mathbf{t}$ gives $\mathbf{p}_L = R^T(\mathbf{p}_G - \mathbf{t})$, so the inverse origin is $-R^T\mathbf{t}$, not $-\mathbf{t}$.
4. **Testing exact floating-point equality (`== 0.0`):** Because $\pi$ is irrational, binary64 arithmetic produces $\cos(\pi/2) \approx 6.123 \times 10^{-17}$ and $\sin(2\pi) \approx -2.449 \times 10^{-16}$ (`ieee2019floating`).

## 12. Limitations and Failure Cases

- **Boundary & Precision Cases:** Zero rotation ($\theta = 0$) reduces to identity $I_2$; full rotation ($\theta = 2\pi$) leaves $O(10^{-16})$ trigonometric residuals; negative angles ($-\pi/2$) rotate clockwise; coincident points produce $d = 0$, leaving unit-direction normalization undefined.
- **Virtual vs. Physical Reality:** Real robotic frames mounted on physical links suffer machining tolerances, mounting misalignments, mechanical flexure, thermal expansion, and calibration drift. Furthermore, 3D rotations in $\mathrm{SO}(3)$ do not commute even without translation and require $3 \times 3$ rotation matrices, axis-angle parameters, or unit quaternions (`lynch2017modern`).

## 13. Connections to Mathematics, Physics, and Computer Science

- **Mathematics (`math.geometry.vectors-2d`, `math.trigonometry.right-triangles`):** Extends 2D vectors and right-triangle trigonometry into 2x2 linear transformations, orthogonal matrices, and isometry invariants (`strang2023linear`).
- **Physics:** Establishes spatial reference frames and SI-coherent angular units (`bipm2026si`) required for mechanics and kinematics.
- **Computer Science:** Connects algebraic geometry to IEEE 754 floating-point tolerances, strict type/finiteness guards, and deterministic transformation routines (`ieee2019floating`).

## 14. Inline Scientific Citation Keys

This document cites `lynch2017modern`, `craig2018robotics`, `strang2023linear`, `bipm2026si`, `iso2021robotics`, and `ieee2019floating`. Full metadata appears in `references.bib` and `SOURCE_REGISTRY.json`.

## 15. Summary

Two-dimensional Cartesian coordinate systems, orthogonal rotation matrices $R(\theta) \in \mathrm{SO}(2)$, and rigid transformations $\mathbf{p}_G = R(\theta)\mathbf{p}_L + \mathbf{t}$ form the spatial backbone of robotics. Enforcing explicit active/passive conventions, radian measure, exact inverses, metric invariants, and binary64 tolerances equips learners for virtual kinematics, sensing, and simulation while clearly separating abstract geometry from physical hardware calibration.
