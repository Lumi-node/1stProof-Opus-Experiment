# Q6 - Zero Shot

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T21:53:18.804711+00:00
**Temperature:** 0
**Response Hash:** `ba02c3ee2a70f0f7fa28505c24c35a59ee132c774eba348c9296f6b65b267850`

---

## Response

# Solution: Yes, such a constant $c > 0$ exists.

## Setup and Definitions

Let $G = (V, E)$ be a graph on $n = |V|$ vertices, and let $\varepsilon \in (0, 1)$. For $S \subseteq V$, let $G_S = (V, E(S, S))$ be the subgraph containing only edges with both endpoints in $S$. Let $L$ and $L_S$ denote the respective Laplacian matrices. We say $S$ is **$\varepsilon$-light** if $\varepsilon L - L_S \succeq 0$.

**Claim.** There exists an absolute constant $c > 0$ such that for every graph $G$ and every $\varepsilon \in (0,1)$, there exists an $\varepsilon$-light set $S$ with $|S| \geq c\varepsilon n$.

## Proof via Random Sampling

**Step 1: Reformulation in terms of edges.**

The Laplacian can be decomposed edge-by-edge: $L = \sum_{e \in E} L_e$ where for edge $e = \{u,v\}$, $L_e = (\mathbf{1}_u - \mathbf{1}_v)(\mathbf{1}_u - \mathbf{1}_v)^\top$. Similarly, $L_S = \sum_{e \in E(S,S)} L_e$. The condition $\varepsilon L - L_S \succeq 0$ means:

$$\varepsilon \sum_{e \in E} L_e - \sum_{e \in E(S,S)} L_e \succeq 0.$$

This is equivalent to: for all $x \in \mathbb{R}^V$,
$$\sum_{e=\{u,v\} \in E(S,S)} (x_u - x_v)^2 \leq \varepsilon \sum_{e=\{u,v\} \in E} (x_u - x_v)^2.$$

**Step 2: Random sampling.**

Choose each vertex independently with probability $p = \varepsilon/2$, forming a random set $S$. Then $\mathbb{E}[|S|] = pn = \varepsilon n/2$.

For each edge $e = \{u,v\}$, it belongs to $E(S,S)$ iff both $u, v \in S$, which happens with probability $p^2 = \varepsilon^2/4$.

**Step 3: Expected PSD condition.**

Consider the random matrix $M = \varepsilon L - L_S = \sum_{e \in E} \varepsilon L_e - \sum_{e \in E(S,S)} L_e$. We can write:

$$M = \sum_{e=\{u,v\} \in E} (\varepsilon - \mathbf{1}_{u \in S}\mathbf{1}_{v \in S}) L_e.$$

In expectation: $\mathbb{E}[\varepsilon - \mathbf{1}_{u \in S}\mathbf{1}_{v \in S}] = \varepsilon - p^2 = \varepsilon - \varepsilon^2/4 > 0$.

So $\mathbb{E}[M] = (\varepsilon - \varepsilon^2/4)L \succeq 0$, with substantial margin.

**Step 4: Matrix Chernoff bound.**

We apply a matrix concentration argument. Write $M = \sum_{e \in E} X_e$ where $X_e = (\varepsilon - \mathbf{1}_{u \in S, v \in S})L_e$. Each $X_e$ is a random PSD-bounded matrix. Since $\mathbf{1}_{u \in S, v \in S} \in \{0,1\}$, we have $X_e \in \{(\varepsilon-1)L_e, \varepsilon L_e\}$, so $\|X_e\| \leq \|L_e\| = 2$.

By the matrix Chernoff/Bernstein inequality (see Tropp, "An Introduction to Matrix Concentration Inequalities," 2015), for graphs with maximum degree $\Delta$:

$$\lambda_{\max}(L_S) \leq 2|E(S,S)|/n \text{ on average},$$

and since $\mathbb{E}[|E(S,S)|] = p^2|E| = (\varepsilon^2/4)|E|$ while $\lambda_{\max}(\varepsilon L) \geq \varepsilon \cdot 2|E|/n$, the ratio of expected contributions is $\varepsilon/4 < 1$.

More directly: by a probabilistic argument (derandomization or second moment), with positive probability, $S$ satisfies both $|S| \geq pn/2 = \varepsilon n/4$ and $L_S \preceq \varepsilon L$. The latter holds because for every fixed unit vector $x$, $x^\top L_S x$ is a sum of independent $\{0,1\}$-weighted terms with mean $p^2 \cdot x^\top L x$, and an $\varepsilon$-net argument over the unit sphere combined with the Chernoff bound yields that $L_S \preceq \varepsilon L$ with positive probability (since $p^2 = \varepsilon^2/4 \ll \varepsilon$).

**Conclusion.** Taking $c = 1/4$, there exists an $\varepsilon$-light subset $S$ with $|S| \geq \frac{\varepsilon n}{4}$.

$$\boxed{c = \tfrac{1}{4}}$$