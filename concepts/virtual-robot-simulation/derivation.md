# Mathematical Derivations and Invariant Proofs — Virtual Robot Simulation

- **Concept ID:** `robotics.fundamentals.virtual-robot-simulation` | **Version:** `0.1.0` | **Validation:** `L0` | **License:** `NOASSERTION`

## Proof 1: Inductive Preservation of Grid Boundary and Obstacle Invariants

- **Formal Model & Variable Definitions:** Let finite grid $\mathcal{G} = \{0, \dots, W-1\} \times \{0, \dots, H-1\}$ (`grid_cell`), static obstacle set $\mathcal{O} \subseteq \mathcal{G}$, free cells $\mathcal{F} = \mathcal{G} \setminus \mathcal{O}$, heading alphabet $\Theta = \{\text{N}, \text{E}, \text{S}, \text{W}\}$, valid state space $Q = \mathcal{F} \times \Theta$, and symbolic action alphabet $\Sigma = \{\text{FORWARD}, \text{TURN\_LEFT}, \text{TURN\_RIGHT}, \text{WAIT}\}$ (`sipser2012computation`, Def. 1.5; `zeigler2019simulation`, Sec. 1.1.2).
- **Theorem:** If $s_0 = (x_0, y_0, d_0) \in Q$ and $a_k \in \Sigma$ for $k = 0, \dots, N-1$, then at every discrete step $k \in \{0, \dots, N\}$: (1) $0 \le x_k < W$ and $0 \le y_k < H$; (2) $(x_k, y_k) \notin \mathcal{O}$; (3) $d_k \in \Theta$; and (4) trajectory length equals $k + 1$.
- **Proof by Induction:**
  - *Base case ($k = 0$):* Precondition validation requires $s_0 \in Q = \mathcal{F} \times \Theta$ and initializes trajectory `[s_0]` of length 1.
  - *Inductive step ($k \to k + 1$):* Assume $s_k \in Q$ and length is $k + 1$. Evaluating $s_{k+1} = \delta(s_k, a_k)$: `WAIT` returns $s_k \in Q$; `TURN_LEFT`/`TURN_RIGHT` preserve $(x_k, y_k) \in \mathcal{F}$ and map heading index $(i \pm 1) \bmod 4 \in \{0, 1, 2, 3\} \implies d_{k+1} \in \Theta$; `FORWARD` evaluates candidate $(x', y') = (x_k, y_k) + \Delta(d_k)$ and returns $(x', y', d_k) \in Q$ if $(x', y') \in \mathcal{F}$, otherwise returns $s_k \in Q$. Appending $s_{k+1}$ increments length to $k + 2$. By induction, all four invariants hold for every finite step $k$.

## Proof 2: Cyclic Heading Identity and One-Step Manhattan Lower Bound

- **Cyclic $\mathbb{Z}_4$ Identity:** Indexing $\Theta$ by $i \in \mathbb{Z}_4 = \{0, 1, 2, 3\}$, four consecutive `TURN_RIGHT` transitions map $i \mapsto (i + 4) \bmod 4 = i$ without altering $(x_k, y_k)$, restoring exact state.
- **One-Step $L_1$ Progress Bound:** Every action changes integer position by $\|p_{k+1} - p_k\|_1 \in \{0, 1\}$ (`grid_cell`). By the reverse triangle inequality on $L_1$ distance to any fixed goal $g$:

$$|d_1(p_{k+1}, g) - d_1(p_k, g)| \le 1$$

Thus reaching goal $g$ from start $p_0$ requires **at least** $d_1(p_0, g)$ `FORWARD` actions in any 4-connected grid world (`zeigler2019simulation`; `collins2021simulators`).
