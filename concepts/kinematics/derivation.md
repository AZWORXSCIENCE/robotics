# Mathematical Derivations — Kinematics

- **Concept ID:** `robotics.fundamentals.kinematics` | **Version:** `0.1.0` | **Validation:** `L0` | **License:** `NOASSERTION`

## Derivation 1: Uniform Planar Linear and Angular Motion

- **Starting Equations & Variable Definitions:** Let $\mathbf{q}(t) = (x(t), y(t), \theta(t))$ denote a planar virtual pose in a right-handed global Cartesian frame with constant global translational velocity $\mathbf{v} = (v_x, v_y)^T$ (`sim_unit/s`) and constant angular velocity $\omega$ (`rad/s`, CCW positive) over elapsed time $\Delta t = t - t_0 \ge 0$ (`s`).
- **Assumptions:** Strictly constant velocity components and zero acceleration over $[t_0, t]$.
- **Intermediate Transformations:** Under constant velocity, instantaneous velocity equals average velocity (`moebs2016physics`, Sec. 3.1 & 4.1):

$$\frac{\mathbf{p}(t) - \mathbf{p}_0}{t - t_0} = \mathbf{v}, \qquad \frac{\theta(t) - \theta_0}{t - t_0} = \omega$$

Multiplying by $\Delta t = t - t_0$ and isolating $\mathbf{p}(t)$ and $\theta(t)$ yields:

$$\mathbf{p}(t) = \mathbf{p}_0 + \mathbf{v}(t - t_0), \qquad \theta(t) = \theta_0 + \omega(t - t_0)$$

- **Units, Interpretation & Boundary Cases:** `sim_unit + (sim_unit/s) * s = sim_unit` and `rad + (rad/s) * s = rad` (`bipm2026si`). At $\Delta t = 0$, pose equals $\mathbf{q}_0$ identically; at $\mathbf{v} = \mathbf{0}, \omega = 0$, the agent stays fixed at $\mathbf{q}_0$.

## Derivation 2: Forward-Euler Update vs. Exact Constant-Curvature Arc

- **Starting Equations & Conventions:** For a planar pose moving with constant forward speed $v$ (`sim_unit/s`) along heading $\theta(t)$ (`rad`) and constant turn rate $\omega$ (`rad/s`):

$$\dot{x}(t) = v\cos\theta(t), \qquad \dot{y}(t) = v\sin\theta(t), \qquad \dot{\theta}(t) = \omega$$

- **Forward-Euler Approximation:** Replacing time derivatives over finite step $\Delta t > 0$ by forward finite differences evaluated at $\theta_k$ yields $x_{k+1} = x_k + v\cos(\theta_k)\Delta t$, $y_{k+1} = y_k + v\sin(\theta_k)\Delta t$, and $\theta_{k+1} = \theta_k + \omega\Delta t$.
- **Exact Continuous Solution ($\omega \ne 0$) and Discretization Error:** Integrating $\theta(t) = \omega t$ from $(0, 0, 0)$ over $[0, T]$ gives the exact circular arc of radius $R = v/\omega$:

$$x_{\text{exact}}(T) = \frac{v}{\omega}\sin(\omega T), \qquad y_{\text{exact}}(T) = \frac{v}{\omega}\left(1 - \cos(\omega T)\right)$$

Taylor-expanding around $T = \Delta t$ shows $x_{\text{exact}}(\Delta t) = v\Delta t - \frac{v\omega^2}{6}\Delta t^3 + \dots$ and $y_{\text{exact}}(\Delta t) = \frac{v\omega}{2}\Delta t^2 - \frac{v\omega^3}{24}\Delta t^4 + \dots$, whereas one Euler step yields $(v\Delta t, 0)$. Hence local single-step error is $\frac{1}{2}|v\omega|\Delta t^2$ (`sim_unit`) and global error over $N = T/\Delta t$ steps scales as $O(\Delta t)$.
- **Boundary Case & Supporting References:** When $\omega = 0$, all curvature terms vanish and forward Euler is algebraically exact. Supported by `lynch2017modern` (Ch. 3), `asada2005mitocw` (Ch. 4), and `moebs2016physics` (Sec. 3.1, 4.1).
