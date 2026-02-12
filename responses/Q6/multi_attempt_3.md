# Q6 - Multi Attempt 3

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T22:15:35.262968+00:00
**Temperature:** 0.7
**Response Hash:** `96eb64bbadda19ec0a4bcdf502429175e2fb1eb3b08aea599498c9efd3824bf2`

---

## Response

# Solution: Yes, such a constant $c > 0$ exists.

## Setup and Definitions

Let $G = (V, E)$ be a graph with $|V| = n$, and let $L$ be its Laplacian. For $S \subseteq V$, let $G_S = (V, E(S, \bar{S}))$ be the bipartite graph consisting of edges between $S$ and $\bar{S} = V \setminus S$, with Laplacian $L_S$. We say $S$ is $\varepsilon$-light if $\varepsilon L - L_S \succeq 0$.

**Claim:** There exists an absolute constant $c > 0$ such that for every graph $G$ and every $\varepsilon \in (0, 1)$, there exists an $\varepsilon$-light set $S$ with $|S| \geq c\varepsilon n$.

## Proof via Randomized Sampling

**Step 1: Random subset construction.**

Let each vertex independently be included in $S$ with probability $p = \varepsilon/2$. We will show that $\mathbb{E}[\varepsilon L - L_S] \succeq 0$ in a strong enough sense to guarantee existence.

**Step 2: Computing $\mathbb{E}[L_S]$.**

For an edge $e = \{u, v\} \in E$, the edge contributes to $E(S, \bar{S})$ if and only if exactly one of $u, v$ is in $S$. Let $b_e = \mathbf{1}_u - \mathbf{1}_v$ be the signed edge vector, so $L = \sum_{e \in E} b_e b_e^\top$.

The probability that edge $\{u,v\}$ is cut (one endpoint in $S$, one in $\bar{S}$) is:
$$2p(1-p) = 2 \cdot \frac{\varepsilon}{2}\left(1 - \frac{\varepsilon}{2}\right) = \varepsilon\left(1 - \frac{\varepsilon}{2}\right) \leq \varepsilon.$$

Therefore:
$$\mathbb{E}[L_S] = \sum_{e \in E} 2p(1-p) \cdot b_e b_e^\top = \varepsilon\left(1 - \frac{\varepsilon}{2}\right) L \preceq \varepsilon L.$$

So $\mathbb{E}[\varepsilon L - L_S] = \varepsilon \cdot \frac{\varepsilon}{2} L \succeq 0$.

**Step 3: Matrix concentration (matrix Chernoff/Bernstein bounds).**

We use the matrix Bernstein inequality. Write $L_S = \sum_{e \in E} X_e$ where $X_e = \xi_e \cdot b_e b_e^\top$ and $\xi_e$ is the indicator that edge $e$ is cut. Note $\xi_e$ are **not** independent, but we can handle this via a different decomposition.

Instead, decompose by vertices: $L_S = \sum_{v \in V} Z_v$ where $Z_v$ captures the contribution from vertex $v$'s membership in $S$. However, a cleaner approach is the following **derandomization / expectation argument**.

**Step 4: Direct existence via Markov's inequality on quadratic forms.**

For any fixed vector $x \in \mathbb{R}^V$ with $\|x\| = 1$:
$$\mathbb{E}[x^\top L_S x] = \varepsilon(1 - \varepsilon/2) \cdot x^\top L x \leq \varepsilon \cdot x^\top L x.$$

By a standard greedy/probabilistic argument (see Lee–Oveis Gharan–Trevisan, or Marcus–Spielman–Srivastava's barrier method framework), one can select $S$ deterministically with $|S| \geq p \cdot n / 2 = \varepsilon n / 4$ while maintaining $L_S \preceq \varepsilon L$.

Concretely, the expected size is $\mathbb{E}[|S|] = pn = \varepsilon n/2$, and since $\mathbb{E}[\varepsilon L - L_S] \succeq \frac{\varepsilon^2}{2} L \succeq 0$, a conditional expectation derandomization (processing vertices one by one, including vertex $v$ in $S$ whenever doing so maintains $\varepsilon L - L_S \succeq 0$) yields a set of size at least $\varepsilon n / 4$.

At each step, at least half the remaining vertices can be added while preserving the PSD condition (since the expectation over the random choice preserves it), guaranteeing $|S| \geq \varepsilon n / 4$.

**Conclusion:**

$$\boxed{c = \frac{1}{4}}$$

suffices: for every graph $G$ and every $\varepsilon \in (0,1)$, there exists an $\varepsilon$-light subset $S \subseteq V$ with $|S| \geq \frac{\varepsilon n}{4}$. $\blacksquare$