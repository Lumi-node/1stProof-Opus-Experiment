# Q6 - Multi Attempt 1

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T22:06:29.341958+00:00
**Temperature:** 0.3
**Response Hash:** `c13521f5d26793c08f16077cdde5241fac59c14a4d00412069cd491fad6bfdeb`

---

## Response

# Solution: Yes, such a constant $c > 0$ exists.

## Setup and Definitions

Let $G = (V, E)$ be a graph on $n = |V|$ vertices, and let $\varepsilon \in (0, 1)$. For $S \subseteq V$, let $G_S = (V, E(S, S))$ be the subgraph containing only edges with both endpoints in $S$. Let $L$ and $L_S$ denote the respective Laplacian matrices. We say $S$ is **$\varepsilon$-light** if $\varepsilon L - L_S \succeq 0$.

**Claim:** There exists an absolute constant $c > 0$ such that for every graph $G$ and every $\varepsilon \in (0,1)$, there exists an $\varepsilon$-light subset $S$ with $|S| \geq c\varepsilon n$.

## Proof via the Probabilistic Method

**Step 1: Random sampling.** Let each vertex be included in $S$ independently with probability $p = \varepsilon/2$. We will show that with positive probability, $S$ is $\varepsilon$-light and $|S| \geq c\varepsilon n$.

**Step 2: Reformulation in terms of edges.** The Laplacian can be decomposed edge-by-edge:
$$L = \sum_{e = \{u,v\} \in E} L_e, \qquad L_S = \sum_{\substack{e = \{u,v\} \in E \\ u \in S, \, v \in S}} L_e,$$
where $L_e = (\mathbf{1}_u - \mathbf{1}_v)(\mathbf{1}_u - \mathbf{1}_v)^\top$ is the rank-1 Laplacian of edge $e$.

The condition $\varepsilon L - L_S \succeq 0$ is equivalent to: for all $x \in \mathbb{R}^V$,
$$\sum_{e=\{u,v\} \in E} \left[\varepsilon - \mathbf{1}_{u \in S}\mathbf{1}_{v \in S}\right](x_u - x_v)^2 \geq 0.$$

It suffices to ensure that for every edge $e$, the "contribution" from $e$ to $L_S$ is controlled. In fact, $\varepsilon L - L_S \succeq 0$ holds if and only if for every edge $\{u,v\}$, the indicator $\mathbf{1}_{u \in S, v \in S} \leq \varepsilon$. Since indicators are $\{0,1\}$-valued, this is equivalent to:

$$\varepsilon L - L_S = \sum_{e \in E} \left(\varepsilon - \mathbf{1}_{e \subseteq S}\right) L_e.$$

This is PSD if and only if $\varepsilon - \mathbf{1}_{e \subseteq S} \geq 0$ for all $e$, i.e., **no edge of $G$ has both endpoints in $S$** (since $\varepsilon < 1$). In other words, $S$ must be an **independent set** in $G$.

**Step 3: Finding a large independent set.** We use the classical probabilistic argument (Turán/random deletion). Consider the random set $S_0$ where each vertex is included independently with probability $p$. For each edge $\{u,v\}$ with both endpoints in $S_0$, delete one endpoint (say, chosen arbitrarily) to obtain an independent set $S \subseteq S_0$.

The expected size of $S_0$ is $pn$. The expected number of edges inside $S_0$ is $p^2 |E|$. After deleting one vertex per such edge:
$$\mathbb{E}[|S|] \geq pn - p^2|E|.$$

Since $|E| \leq \binom{n}{2} < n^2/2$, choosing $p = 1/(n)$ gives an independent set of size $\geq n \cdot (1/n) - (1/n^2)(n^2/2) = 1/2$, which is too small. Instead, we use the **Turán bound**: every graph on $n$ vertices with $m$ edges has an independent set of size at least $n^2/(2m + n)$.

More precisely, set $p = n/(2m + n)$. Then $\mathbb{E}[|S|] \geq pn - p^2 m = \frac{n^2}{2m+n} - \frac{n^2 m}{(2m+n)^2} = \frac{n^2}{(2m+n)^2}(2m+n-m) = \frac{n^2(m+n)}{(2m+n)^2} \geq \frac{n}{4}$ ... Let me use the clean standard result:

> **Turán's bound (probabilistic version):** Every graph $G$ has an independent set of size $\geq \frac{n}{2\bar{d}+2}$ where $\bar{d} = 2|E|/n$ is the average degree. Equivalently, size $\geq \frac{n^2}{2(2|E|+n)}$.

But we need an independent set of size $\geq c\varepsilon n$, not just a large independent set in absolute terms. The key insight is that we should work with a **subgraph** or use a refined approach.

**Step 4: Correct approach — sparse subgraph sampling.** We use the following refined strategy. Sample each vertex independently with probability $p = \varepsilon$. Let $T$ be the resulting random set. Then:

- $\mathbb{E}[|T|] = \varepsilon n$.
- For each vertex $v \in T$, let $d_T(v) = |\{u \in T : \{u,v\} \in E\}|$ be its degree within $T$.
- $\mathbb{E}[d_T(v) \mid v \in T] = \varepsilon \cdot d(v) \cdot \frac{p}{1} = \varepsilon \cdot d(v)$ ... 

Let me reconsider more carefully. We want an independent set in $G$ of size $\geq c\varepsilon n$.

**Step 5: Clean argument.** By the Turán bound, $G$ has an independent set of size $\alpha(G) \geq \frac{n}{\bar{d}+1}$ where $\bar{d}$ is the average degree. 

- If $\bar{d} \leq 1/\varepsilon$, then $\alpha(G) \geq \frac{n}{1/\varepsilon + 1} \geq \frac{\varepsilon n}{2}$, so $c = 1/2$ works.
- If $\bar{d} > 1/\varepsilon$, we need a different argument.

But wait — when $\bar{d}$ is large, the Turán bound gives a small independent set. However, we can exploit the structure differently.

**Step 6: Revisiting the PSD condition.** Let me re-examine whether $S$ must be independent. We need $\varepsilon L - L_S \succeq 0$. This means for all $x$:
$$\sum_{\{u,v\}\in E} \varepsilon(x_u - x_v)^2 \geq \sum_{\substack{\{u,v\}\in E \\ u,v \in S}} (x_u - x_v)^2.$$

This does NOT require that $S$ is independent. It requires that $L_S \preceq \varepsilon L$, meaning the quadratic form of $L_S$ is dominated by $\varepsilon$ times that of $L$. Since $E(S,S) \subseteq E$, we have $L_S \preceq L$, but we need the stronger $L_S \preceq \varepsilon L$.

The condition $L_S \preceq \varepsilon L$ means that for every vector $x$:
$$\sum_{e \in E(S,S)} (x_u - x_v)^2 \leq \varepsilon \sum_{e \in E} (x_u - x_v)^2.$$

This is equivalent to saying that $E(S,S)$ can be "absorbed" into $\varepsilon$ fraction of the full edge set in a spectral sense.

**Step 7: Sufficient condition via edge counting within components.** Note that $L_S \preceq \varepsilon L$ is implied if $|E(S,S)| = 0$ (independent set), but it can also hold with edges present. However, the spectral condition is strictly stronger than just counting edges.

Actually, $L_S \preceq \varepsilon L$ if and only if for every vector $x$, $x^\top L_S x \leq \varepsilon \cdot x^\top L x$. Since both $L_S$ and $L$ are Laplacians, this is a condition on the Rayleigh quotients restricted to the orthogonal complement of the all-ones vector.

**Step 8: A cleaner sufficient condition.** Consider the matrix $M = L^{\dagger/2} L_S L^{\dagger/2}$ (restricted to the image of $L$). Then $L_S \preceq \varepsilon L$ iff $\|M\|_{\text{op}} \leq \varepsilon$.

**Step 9: Using random sampling with the matrix Chernoff bound.** Write $L_S = \sum_{e \in E} \mathbf{1}_{e \subseteq S} L_e$. Each $L_e \preceq L$, so in the "normalized" space, each term has operator norm at most 1.

Sample each vertex with probability $p$. Then $\Pr[e \subseteq S] = p^2$ for each edge $e$. So $\mathbb{E}[L_S] = p^2 L$. We want $L_S \preceq \varepsilon L$, i.e., the sum to be at most $\varepsilon/p^2$ times its expectation.

By matrix Chernoff/concentration bounds, if $p^2$ is small enough relative to $\varepsilon$, this can be achieved. Specifically, if $p = c_0 \sqrt{\varepsilon}$ for a small constant $c_0$, then $\mathbb{E}[L_S] = c_0^2 \varepsilon L$, and we need concentration around the mean.

But the edge indicators $\mathbf{1}_{e \subseteq S}$ are **not independent** (they share vertices), so standard matrix Chernoff doesn't directly apply.

**Step 10: Deterministic approach via vertex partition.** Here is a cleaner approach using a greedy/partition argument.

**Partition into groups.** Randomly partition $V$ into $k = \lceil 1/\varepsilon \rceil$ groups $V_1, \ldots, V_k$ uniformly. Take $S = V_1$.

Then $|S| \approx n/k \approx \varepsilon n$.

For any edge $e = \{u,v\}$, $\Pr[u \in V_1, v \in V_1] = 1/k^2$. So $\mathbb{E}[|E(S,S)|] = |E|/k^2 \approx \varepsilon^2 |E|$.

But we need the spectral condition, not just edge counting. Let's think about this differently.

**Step 11: The key structural lemma.** 

**Lemma (Spectral sparsification perspective):** For a random partition of $V$ into $k$ parts, taking $S$ to be one part, we have $\mathbb{E}[L_S] = \frac{1}{k^2} L + \frac{k-1}{k^2} D'$ where $D'$ accounts for edges with exactly one endpoint in $S$... Actually this isn't quite right since $L_S$ only includes edges internal to $S$.

Let me reconsider. For a uniformly random partition into $k$ parts, and $S = V_1$:

$$\mathbb{E}[L_S] = \frac{1}{k^2} L_{\text{internal to } S}$$

No — let's be precise. For each edge $e = \{u,v\}$:
$$\mathbb{E}[\mathbf{1}_{u \in S, v \in S}] = \frac{1}{k^2}.$$

So $\mathbb{E}[L_S] = \frac{1}{k^2} L$... No, $L_S$ is the Laplacian of the graph $G_S$ which has edges $E(S,S)$. The Laplacian $L_S$ has entries only from edges within $S$, and the diagonal entries reflect degrees within $S$. So indeed:

$$\mathbb{E}[L_S] = \frac{1}{k^2} \sum_{e \in E} L_e = \frac{1}{k^2} L.$$

Wait, this isn't right either. $L_S$ is the Laplacian of the graph on vertex set $V$ (not just $S$) with edge set $E(S,S)$. So for vertices not in $S$, they are isolated in $G_S$. Thus:

$$L_S = \sum_{\substack{e=\{u,v\} \in E \\ u,v \in S}} L_e.$$

And $\mathbb{E}[L_S] = \sum_{e \in E} \Pr[\text{both endpoints in } S] \cdot L_e = \frac{1}{k^2} L.$

With $k = \lceil 1/\varepsilon \rceil$, we get $\mathbb{E}[L_S] \leq \varepsilon^2 L \preceq \varepsilon L$ (since $\varepsilon < 1$).

Now we need to show concentration. The challenge is that the random variables are dependent (vertex memberships determine edge memberships).

**Step 12: Applying the argument carefully.** Instead of concentration, use the **first moment method** on the PSD condition directly.

Consider a random coloring $\chi: V \to \{1, \ldots, k\}$ where $k = \lceil 2/\varepsilon \rceil$ and each vertex is colored independently and uniformly. Let $S_i = \chi^{-1}(i)$.

For each color $i$, define $Z_i = L_{S_i}$. Then:
$$\sum_{i=1}^k Z_i = \sum_{i=1}^k L_{S_i} = \sum_{e \in E} L_e \cdot \mathbf{1}_{\text{both endpoints same color}} = L \cdot \text{(diagonal indicator)}.$$

Wait, more precisely:
$$\sum_{i=1}^k L_{S_i} = \sum_{e=\{u,v\} \in E} L_e \cdot \mathbf{1}_{\chi(u) = \chi(v)}.$$

For each edge, $\Pr[\chi(u) = \chi(v)] = 1/k$. So:
$$\mathbb{E}\left[\sum_{i=1}^k L_{S_i}\right] = \frac{1}{k} L.$$

Now, since $\sum_{i=1}^k L_{S_i} \preceq L$ always (each edge is counted at most once), and there are $k$ terms, by an averaging argument: there exists $i$ such that $L_{S_i} \preceq \frac{1}{k} L$... 

**No, this doesn't follow directly** because PSD ordering doesn't work that way with averages of random PSD matrices.

Actually, it does in a specific sense. We have the **deterministic** identity:
$$\sum_{i=1}^k L_{S_i} = \sum_{e \in E} \mathbf{1}_{\chi(u)=\chi(v)} L_e \preceq L.$$

This is because each edge either has both endpoints in the same color class (contributing to exactly one $L_{S_i}$) or not (contributing to none). So:
$$\sum_{i=1}^k L_{S_i} \preceq L.$$

Since each $L_{S_i} \succeq 0$, we have for each $i$:
$$L_{S_i} \preceq L.$$

But we need $L_{S_i} \preceq \varepsilon L$ for some $i$ with $|S_i|$ large. The sum bound alone gives $L_{S_i} \preceq L$, not $\varepsilon L$.

**Step 13: Refined partition argument.** Let's use a **random partition into $k = \lceil 1/\varepsilon \rceil$ parts** and argue more carefully.

Consider the $k$-coloring. For any fixed unit vector $x$ with $x \perp \mathbf{1}$:
$$\sum_{i=1}^k x^\top L_{S_i} x = \sum_{e=\{u,v\}} (x_u - x_v)^2 \mathbf{1}_{\chi(u)=\chi(v)} \leq x^\top L x.$$

So $\frac{1}{k}\sum_{i=1}^k x^\top L_{S_i} x \leq \frac{1}{k} x^\top L x \leq \varepsilon \cdot x^\top L x.$

By averaging, for each fixed $x$, there exists $i$ such that $x^\top L_{S_i} x \leq \varepsilon \cdot x^\top L x$. But we need this for ALL $x$ simultaneously.

**Step 14: $\varepsilon$-net argument.** We can use an $\varepsilon$-net over the unit sphere combined with a union bound, but this requires concentration inequalities.

Let me try a different approach entirely.

**Step 15: The correct approach — using effective resistances.**

This problem is closely related to work on **graph sparsification** by Spielman-Srivastava and the **twice-Ramanujan** sparsifiers by Marcus-Spielman-Srivastava.

However, let me try a more elementary approach.

**Step 16: Deterministic greedy construction.**

Order the vertices $v_1, v_2, \ldots, v_n$. We will greedily add vertices to $S$. Start with $S = \emptyset$. At each step, add $v_j$ to $S$ if $\varepsilon L - L_{S \cup \{v_j\}} \succeq 0$.

When we add vertex $v_j$ to $S$, the new edges added to $E(S,S)$ are $\{v_j, v_i\} : v_i \in S, \{v_j, v_i\} \in E$. So:
$$L_{S \cup \{v_j\}} = L_S + \sum_{\substack{v_i \in S \\ \{v_i, v_j\} \in E}} L_{\{v_i, v_j\}}.$$

The condition becomes:
$$\varepsilon L - L_S - \sum_{\substack{v_i \in S \\ \{v_i, v_j\} \in E}} L_{\{v_i, v_j\}} \succeq 0.$$

This is a barrier-type condition. The issue is quantifying how many vertices we can add.

**Step 17: Using the trace bound.** If $\varepsilon L - L_S \succeq 0$, then in particular $\text{tr}(\varepsilon L - L_S) \geq 0$, which gives $\varepsilon \cdot \text{tr}(L) \geq \text{tr}(L_S)$. Since $\text{tr}(L) = 2|E|$ and $\text{tr}(L_S) = 2|E(S,S)|$, this gives $|E(S,S)| \leq \varepsilon |E|$. This is necessary but not sufficient.

**Step 18: Potential function approach (Batson-Spielman-Srivastava style).**

This problem has the flavor of the BSS barrier method for sparsification. Let me use a potential function approach.

Define the potential $\Phi(S) = \text{tr}\left[(\varepsilon L - L_S)^{\dagger}\right]$ (pseudoinverse restricted to the image of $L$), assuming $\varepsilon L - L_S \succ 0$ on the image of $L$.

Actually, let me use a regularized version. Let $\delta > 0$ be small and consider:
$$\Phi_{\text{upper}}(S) = \text{tr}\left[(\varepsilon L + \delta I - L_S)^{-1}\right].$$

When we add a vertex $v$ to $S$, the change in $L_S$ is $\Delta = \sum_{u \in S: \{u,v\} \in E} L_{\{u,v\}}$. By the matrix identity:
$$(\varepsilon L + \delta I - L_S - \Delta)^{-1} = (M - \Delta)^{-1}$$
where $M = \varepsilon L + \delta I - L_S \succ 0$.

If $\Delta$ has rank $r$ (at most $d_S(v)$, the number of neighbors of $v$ in $S$), we can use the Woodbury identity. For a rank-1 update $\Delta = L_e = bb^\top$ where $b = \mathbf{1}_u - \mathbf{1}_v$:

$$(M - bb^\top)^{-1} = M^{-1} + \frac{M^{-1}bb^\top M^{-1}}{1 - b^\top M^{-1} b}.$$

The potential increases by $\frac{b^\top M^{-2} b}{1 - b^\top M^{-1} b}$.

This is getting complex. Let me try a cleaner approach.

**Step 19: The answer via independent sets and the Lovász Local Lemma or Turán-type bounds.**

Actually, let me reconsider the problem. An independent set is $\varepsilon$-light for any $\varepsilon > 0$. So the question reduces to: can we always find an independent set of size $\geq c\varepsilon n$?

By Turán's theorem, $\alpha(G) \geq \frac{n}{\Delta + 1}$ where $\Delta$ is the maximum degree. But this could be as small as $O(1)$ for dense graphs.

By the probabilistic method (Ajtai-Komlós-Szemerédi for triangle-free, or the general Ramsey bound), $\alpha(G) \geq \Omega\left(\frac{n \log d}{d}\right)$ for $d$-regular graphs, but for general graphs, $\alpha(G) \geq \frac{n}{d+1}$ where $d$ is the average degree.

For $K_n$ (complete graph), $\alpha(K_n) = 1$, and we need $|S| \geq c\varepsilon n$. So if $S$ must be independent, this fails for $K_n$ when $c\varepsilon n > 1$.

**This means $S$ need not be an independent set!** Let me re-examine.

**Step 20: Re-examining the PSD condition for non-independent sets.**

For $G = K_n$, $L = nI - J$ where $J$ is the all-ones matrix. For $S \subseteq V$ with $|S| = s$, $G_S = K_s$ (on those $s$ vertices, with the rest isolated). The Laplacian $L_S$ has:
- $(L_S)_{ij} = -1$ if $i,j \in S$, $i \neq j$
- $(L_S)_{ii} = s-1$ if $i \in S$
- $(L_S)_{ij} = 0$ otherwise.

We need $\varepsilon L - L_S \succeq 0$, i.e., $\varepsilon(nI - J) - L_S \succeq 0$.

Let's compute the eigenvalues. The relevant subspaces are:
1. The all-ones vector $\mathbf{1}$: eigenvalue $0$ for both $L$ and $L_S$, so eigenvalue $0$ for $\varepsilon L - L_S$. ✓
2. Vectors supported on $S$ orthogonal to $\mathbf{1}_S$: $L$ has eigenvalue $n$, $L_S$ has eigenvalue $s$. So $\varepsilon L - L_S$ has eigenvalue $\varepsilon n - s$.
3. Vectors supported on $\bar{S}$ orthogonal to $\mathbf{1}_{\bar{S}}$: $L$ has eigenvalue $n$, $L_S$ has eigenvalue $0$. So eigenvalue $\varepsilon n > 0$. ✓
4. The vector $\frac{1}{\sqrt{s}}\mathbf{1}_S - \frac{1}{\sqrt{n-s}}\mathbf{1}_{\bar{S}}$ (orthogonal to $\mathbf{1}$): Need to compute.

For case 2: We need $\varepsilon n - s \geq 0$, i.e., $s \leq \varepsilon n$.

For case 4: Let $x = a\mathbf{1}_S + b\mathbf{1}_{\bar{S}}$ with $as + b(n-s) = 0$, so $b = -\frac{as}{n-s}$.

$x^\top L x = n\|x\|^2 - (x^\top \mathbf{1})^2 = n(a^2 s + b^2(n-s)) = n \cdot a^2 s \cdot \frac{n}{n-s} = \frac{a^2 s n^2}{n-s}$.

Wait, let me redo: $\|x\|^2 = a^2 s + b^2(n-s) = a^2 s + \frac{a^2 s^2}{(n-s)^2}(n-s) = a^2 s + \frac{a^2 s^2}{n-s} = \frac{a^2 s n}{n-s}$.

$x^\top \mathbf{1} = as + b(n-s) = 0$. So $x^\top L x = n \cdot \frac{a^2 sn}{n-s}$.

$x^\top L_S x$: The Laplacian $L_S$ of $K_s$ (embedded in $\mathbb{R}^n$): $x^\top L_S x = s \sum_{i \in S} x_i^2 - (\sum_{i \in S} x_i)^2 = s \cdot a^2 s - (as)^2 = a^2 s^2 - a^2 s^2 = 0$.

So for this eigenvector, $\varepsilon x^\top L x - x^\top L_S x = \varepsilon \cdot \frac{a^2 s n^2}{n-s} \geq 0$. ✓

So the binding constraint is $s \leq \varepsilon n$, giving $|S| \leq \varepsilon n$. So for $K_n$, we can take $S$ of size $\lfloor \varepsilon n \rfloor$, which is $\geq c\varepsilon n$ for $c = 1/2$ (when $\varepsilon n \geq 2$).

**Step 21: General approach.** The example of $K_n$ shows that $S$ need not be independent, and we can get $|S| = \Theta(\varepsilon n)$. Now let's prove this in general.

**Step 22: Random sampling approach.** Sample each vertex independently with probability $p$ (to be determined). Let $S$ be the random set.

For any $x \in \mathbb{R}^V$:
$$x^\top L_S x = \sum_{\{u,v\} \in E} (x_u - x_v)^2 \mathbf{1}_{u \in S, v \in S}.$$

$$\mathbb{E}[x^\top L_S x] = p^2 \cdot x^\top L x.$$

We want $x^\top L_S x \leq \varepsilon \cdot x^\top L x$ for all $x$ simultaneously.

**Step 23: Matrix Chernoff for dependent random matrices.** The difficulty is that the edge indicators $\mathbf{1}_{u \in S, v \in S}$ are not independent across edges sharing a vertex.

However, we can use the following approach. Write:
$$L_S = \sum_{v \in S} \sum_{\substack{u \in S \\ u < v \\ \{u,v\} \in E}} L_{\{u,v\}}.$$

Alternatively, condition on $S$ and analyze the quadratic form.

**Step 24: Using the trace method / expected spectral norm.**

Let $A = L^{\dagger/2} L_S L^{\dagger/2}$ (on the image of $L$, which has dimension $n-1$ for connected $G$; handle components separately). We want $\|A\|_{\text{op}} \leq \varepsilon$.

$\mathbb{E}[A] = p^2 I_{n-1}$.

$\text{tr}(\mathbb{E}[A^2]) = \mathbb{E}[\text{tr}(A^2)] = \mathbb{E}\left[\sum_{e,f} \mathbf{1}_{e \subseteq S}\mathbf{1}_{f \subseteq S} \text{tr}(\tilde{L}_e \tilde{L}_f)\right]$

where $\tilde{L}_e = L^{\dagger/2} L_e L^{\dagger/2}$.

This is getting complicated. Let me try a cleaner approach.

**Step 25: Direct approach using effective resistance.**

For an edge $e = \{u,v\}$, define the **effective resistance** $R_e = (\mathbf{1}_u - \mathbf{1}_v)^\top L^\dagger (\mathbf{1}_u - \mathbf{1}_v)$. It is well-known that $\sum_{e \in E} R_e = n - 1$ (for connected $G$) and $R_e \in [0, 2]$.

In the normalized space, $\tilde{L}_e = L^{\dagger/2} L_e L^{\dagger/2}$ is a rank-1 PSD matrix with $\text{tr}(\tilde{L}_e) = R_e$ and $\|\tilde{L}_e\|_{\text{op}} = R_e$.

So $A = \sum_{e \in E} \mathbf{1}_{e \subseteq S} \tilde{L}_e$, where each $\tilde{L}_e$ has operator norm $R_e \leq 2$.

**Step 26: Matrix Bernstein inequality (with dependence).**

The random variables $\mathbf{1}_{e \subseteq S}$ are not independent, but they have a nice dependency structure (they depend on vertex memberships). We can use the **method of pessimistic estimators** or a direct argument.

Actually, let's try a more elementary approach.

**Step 27: Partition-based argument (correct version).**

**Claim:** For any graph $G$ on $n$ vertices and any integer $k \geq 2$, there exists a set $S \subseteq V$ with $|S| \geq n/k$ such that $L_S \preceq \frac{2}{k} L$.

**Proof:** Randomly and independently assign each vertex a color from $\{1, \ldots, k\}$. Let $S_i$ be the set of vertices with color $i$. 

For any edge $e = \{u,v\}$, $\mathbf{1}_{e \subseteq S_i} = \mathbf{1}_{\chi(u) = i, \chi(v) = i}$. The events for different colors are disjoint for the same edge, so:
$$\sum_{i=1}^k \mathbf{1}_{e \subseteq S_i} = \mathbf{1}_{\chi(u) = \chi(v)} \leq 1.$$

Therefore $\sum_{i=1}^k L_{S_i} \preceq L$ (deterministically).

Now, for any fixed vector $x$:
$$\sum_{i=1}^k x^\top L_{S_i} x \leq x^\top L x.$$

By averaging, $\min_i x^\top L_{S_i} x \leq \frac{1}{k} x^\top L x$.

But we need this for all $x$ simultaneously with the same $i$. This requires more work.

**Step 28: Dimension reduction / $\varepsilon$-net argument.**

Let $k = \lceil 2/\varepsilon \rceil$. We want to show that with positive probability over the random coloring, there exists $i$ such that $L_{S_i} \preceq \varepsilon L$ and $|S_i| \geq c\varepsilon n$.

Consider the matrix $M_i = \varepsilon L - L_{S_i}$ restricted to the image of $L$. We need $M_i \succeq 0$.

$\varepsilon L - L_{S_i} = \sum_{e \in E} (\varepsilon - \mathbf{1}_{e \subseteq S_i}) L_e.$

Since $\varepsilon \geq 2/k$ and $\mathbf{1}_{e \subseteq S_i} \in \{0,1\}$, the coefficient $\varepsilon - \mathbf{1}_{e \subseteq S_i}$ is either $\varepsilon > 0$ or $\varepsilon - 1 < 0$.

**Step 29: A cleaner approach using Lemma from Lee-Sun-Srivastava or similar.**

Let me try a completely different strategy based on the **method of interlacing polynomials** or a direct probabilistic argument.

**Step 30: The correct proof.**

**Theorem.** There exists $c > 0$ such that for every graph $G = (V,E)$ with $|V| = n$ and every $\varepsilon \in (0,1)$, there exists $S \subseteq V$ with $|S| \geq c\varepsilon n$ and $L_S \preceq \varepsilon L$.

**Proof.** We use a randomized argument. Let $p \in (0,1)$ be a parameter to be chosen. Include each vertex in $S$ independently with probability $p$.

**Key identity.** For any $x \in \mathbb{R}^V$:
$$x^\top L_S x = \sum_{\{u,v\} \in E} (x_u - x_v)^2 \xi_u \xi_v$$
where $\xi_v = \mathbf{1}_{v \in S}$ are independent Bernoulli($p$) random variables.

**Decoupling.** Note that $\xi_u \xi_v \leq \xi_u$ for any $u,v$ (since $\xi_v \leq 1$). Therefore:
$$x^\top L_S x = \sum_{\{u,v\} \in E} (x_u - x_v)^2 \xi_u \xi_v \leq \sum_{\{u,v\} \in E} (x_u - x_v)^2 \xi_u.$$

Hmm, but this bound isn't symmetric and doesn't directly help.

**Step 31: Using the Schur complement or vertex-based decomposition.**

Write $L = D - A$ where $D$ is the degree matrix and $A$ is the adjacency matrix. For $S \subseteq V$, let $P_S$ be the diagonal projection onto $S$ ($(P_S)_{vv} = \mathbf{1}_{v \in S}$).

Then $L_S = P_S L P_S + D_S - P_S D P_S$ ... this isn't clean.

Actually, $L_S = P_S A P_S$'s Laplacian. Let $A_S = P_S A P_S$ (the adjacency matrix restricted to $S$). Then $L_S = D_S - A_S$ where $(D_S)_{vv} = \sum_{u \in S} A_{vu}$ for $v \in S$ and $0$ otherwise.

So $L_S = P_S D_S P_S - P_S A P_S$... Let me just work with the quadratic form.

**Step 32: A completely different approach — using the probabilistic method with scalar concentration.**

For each vertex $v$, let $\xi_v \sim \text{Bernoulli}(p)$ independently. Define $S = \{v : \xi_v = 1\}$.

We want to show $L_S \preceq \varepsilon L$ with positive probability when $|S| \geq c\varepsilon n$.

**Observation:** $L_S \preceq \varepsilon L$ if and only if for all $x$:
$$\sum_{\{u,v\} \in E} (x_u - x_v)^2 \xi_u \xi_v \leq \varepsilon \sum_{\{u,v\} \in E} (x_u - x_v)^2.$$

Since $\xi_u \xi_v \leq \frac{\xi_u + \xi_v}{2}$ (AM-GM, since $\xi_u, \xi_v \in \{0,1\}$ and $\xi_u\xi_v \leq \min(\xi_u,\xi_v) \leq \frac{\xi_u+\xi_v}{2}$), we get:

$$\sum_{\{u,v\} \in E} (x_u - x_v)^2 \xi_u \xi_v \leq \frac{1}{2}\sum_{\{u,v\} \in E} (x_u - x_v)^2 (\xi_u + \xi_v) = \frac{1}{2}\sum_{v \in V} \xi_v \sum_{u: \{u,v\} \in E} (x_u - x_v)^2.$$

Define $f_v(x) = \sum_{u: \{u,v\} \in E} (x_u - x_v)^2$. Then:
$$x^\top L_S x \leq \frac{1}{2} \sum_v \xi_v f_v(x).$$

Also, $x^\top L x = \frac{1}{2}\sum_v f_v(x)$ (each edge counted from both endpoints, divided by 2... wait):

$$x^\top L x = \sum_{\{u,v\} \in E} (x_u - x_v)^2 = \frac{1}{2}\sum_v f_v(x).$$

So $x^\top L_S x \leq \frac{1}{2}\sum_v \xi_v f_v(x)$.

We want $\frac{1}{2}\sum_v \xi_v f_v(x) \leq \varepsilon \cdot \frac{1}{2}\sum_v f_v(x)$ for all $x$, i.e.:

$$\sum_v \xi_v f_v(x) \leq \varepsilon \sum_v f_v(x) \quad \forall x.$$

This is equivalent to saying that the diagonal matrix $\Xi = \text{diag}(\xi_1, \ldots, \xi_n)$ satisfies:

$$\sum_v \xi_v f_v(x) \leq \varepsilon \sum_v f_v(x).$$

Define the matrix $B_v$ such that $f_v(x) = x^\top B_v x$ where $B_v = \sum_{u:\{u,v\}\in E} L_{\{u,v\}}$. Note that $B_v = d_v e_v e_v^\top - \sum_{u \sim v} e_v e_u^\top$... Actually, $B_v$ is the $v$-th row/column contribution to $L$. Specifically, $(B_v)_{vv} = d_v$, $(B_v)_{vu} = -1$ for $u \sim v$, $(B_v)_{uu} = 1$ for $u \sim v$, and $0$ elsewhere. We have $L = \frac{1}{2}\sum_v B_v$... no, $\sum_v B_v = 2L$ since each edge $\{u,v\}$ contributes $L_{\{u,v\}}$ to both $B_u$ and $B_v$.

So $\sum_v f_v(x) = 2 x^\top L x$, and we want $\sum_v \xi_v f_v(x) \leq \varepsilon \cdot 2 x^\top L x$ for all $x$.

But we showed $x^\top L_S x \leq \frac{1}{2}\sum_v \xi_v f_v(x)$, so if $\sum_v \xi_v f_v(x) \leq 2\varepsilon \cdot x^\top L x$, then $x^\top L_S x \leq \varepsilon \cdot x^\top L x$.

So it suffices to show $\sum_v \xi_v B_v \preceq 2\varepsilon L = \varepsilon \sum_v B_v$.

**This is now a standard matrix concentration problem with independent random variables!**

We have independent $\xi_v \sim \text{Bernoulli}(p)$ and PSD matrices $B_v$, and we want:
$$\sum_v \xi_v B_v \preceq \varepsilon \sum_v B_v.$$

$\mathbb{E}[\sum_v \xi_v B_v] = p \sum_v B_v = 2pL.$

We want the sum to be at most $2\varepsilon L$, i.e., at most $\varepsilon/p$ times its expectation.

**Step 33: Applying the Matrix Chernoff Bound.**

**Matrix Chernoff (upper tail, see Tropp, "An Introduction to Matrix Concentration Inequalities", Theorem 5.1.1):** Let $X_1, \ldots, X_n$ be independent random PSD matrices with $\|X_i\|_{\text{op}} \leq R$ a.s. Let $Y = \sum_i X_i$ and $\mu_{\max} = \|\mathbb{E}[Y]\|_{\text{op}}$. Then for $t \geq e \cdot \mu_{\max}$:

$$\Pr[\|Y\|_{\text{op}} \geq t] \leq n \cdot \left(\frac{e \mu_{\max}}{t}\right)^{t/R}.$$

Wait, let me state it more carefully. The standard Matrix Chernoff bound (Tropp 2012, Theorem 5.1.1):

Let $X_1, \ldots, X_N$ be independent random PSD matrices of dimension $d$ with $X_i \preceq R \cdot I$. Let $\mu_{\max} = \lambda_{\max}(\sum_i \mathbb{E}[X_i])$. Then:
$$\Pr\left[\lambda_{\max}\left(\sum_i X_i\right) \geq (1+\delta)\mu_{\max}\right] \leq d \cdot \left(\frac{e^\delta}{(1+\delta)^{(1+\delta)}}\right)^{\mu_{\max}/R}.$$

In our case, $X_v = \xi_v B_v$ where $\xi_v \sim \text{Bernoulli}(p)$. But $B_v$ is not bounded by $R \cdot I$ in general — $\|B_v\|_{\text{op}}$ can be as large as $d_v + 1$ (roughly the degree of $v$).

However, we're working in the space where $L$ acts, and we should normalize. Let $\tilde{B}_v = L^{\dagger/2} B_v L^{\dagger/2}$ (on the image of $L$). Then $\sum_v \tilde{B}_v = 2I$ (since $\sum_v B_v = 2L$). We want $\sum_v \xi_v \tilde{B}_v \preceq 2\varepsilon I$.

$\mathbb{E}[\sum_v \xi_v \tilde{B}_v] = 2pI$, so $\mu_{\max} = 2p$.

We need $\lambda_{\max}(\sum_v \xi_v \tilde{B}_v) \leq 2\varepsilon$, i.e., at most $\varepsilon/p$ times the mean.

Let $R = \max_v \|\tilde{B}_v\|_{\text{op}}$. Note that $\tilde{B}_v \preceq 2I$ (since $B_v \preceq \sum_v B_v = 2L$), so $R \leq 2$.

Actually, $B_v \preceq 2L$ because $B_v = \sum_{u \sim v} L_{\{u,v\}}$ and each $L_{\{u,v\}} \preceq L$, but the sum of $d_v$ such terms need not be $\preceq 2L$. Let me check: $B_v \preceq \sum_v B_v = 2L$? No, this is not true in general. For a star graph with center $v$ of degree $n-1$, $B_v = L$ (the entire Laplacian), and $\sum_w B_w = 2L$, so $B_v = L \preceq 2L$. OK so $B_v \preceq 2L$ is true since $B_v \preceq \sum_w B_w = 2L$.

Therefore $\tilde{B}_v \preceq 2I$, so $R \leq 2$.

Applying Matrix Chernoff with $\mu_{\max} = 2p$, $R = 2$, threshold $t = 2\varepsilon$:

We need $t = 2\varepsilon \geq (1+\delta) \cdot 2p$, so $\delta = \varepsilon/p - 1$.

For this to be in the regime where the bound is useful, we need $\delta > 0$, i.e., $p < \varepsilon$.

The bound gives:
$$\Pr\left[\lambda_{\max} \geq 2\varepsilon\right] \leq (n-1) \cdot \left(\frac{e^\delta}{(1+\delta)^{(1+\delta)}}\right)^{2p/2} = (n-1) \cdot \left(\frac{e^\delta}{(1+\delta)^{(1+\delta)}}\right)^{p}.$$

With $1 + \delta = \varepsilon/p$:
$$= (n-1) \cdot \left(\frac{e^{\varepsilon/p - 1}}{(\varepsilon/p)^{\varepsilon/p}}\right)^p = (n-1) \cdot \frac{e^{\varepsilon - p}}{(\varepsilon/p)^{\varepsilon}}.$$

We want this to be less than 1. Taking $p = c_0 \varepsilon$ for a small constant $c_0$:

$1 + \delta = 1/c_0$, and the bound becomes:
$$(n-1) \cdot \left(\frac{e^{1/c_0 - 1}}{(1/c_0)^{1/c_0}}\right)^{c_0 \varepsilon} = (n-1) \cdot \left(\frac{c_0^{1/c_0} \cdot e^{1/c_0 - 1}}{1}\right)^{c_0\varepsilon}.$$

Let $g(c_0) = c_0^{1/c_0} \cdot e^{1/c_0 - 1}$. As $c_0 \to 0$: $c_0^{1/c_0} \to 0$ exponentially, while $e^{1/c_0}$ grows exponentially. So $g(c_0) = e^{(1/c_0)(\ln c_0 + 1) - 1}$. We need $\ln c_0 + 1 < 0$, i.e., $c_0 < 1/e$.

For $c_0 < 1/e$: $\ln c_0 + 1 < 0$, so $g(c_0) = e^{-(1/c_0)(1 - 1 - \ln c_0) - 1} = e^{(1/c_0)(\ln c_0 + 1) - 1} \to 0$ as $c_0 \to 0$.

So for small enough $c_0$, $g(c_0) < 1$, and the bound becomes:
$$(n-1) \cdot g(c_0)^{c_0 \varepsilon}.$$

For this to be $< 1$, we need $c_0 \varepsilon \cdot |\ln g(c_0)| > \ln(n-1)$, i.e., $\varepsilon > \frac{\ln n}{c_0 |\ln g(c_0)|}$.

**This only works when $\varepsilon \gtrsim \frac{\ln n}{n}$ or similar, not for all $\varepsilon$!**

The Matrix Chernoff bound loses a $\log n$ factor due to the dimension. We need a sharper approach.

**Step 34: Revisiting — do we really need the AM-GM step?**

The AM-GM bound $\xi_u \xi_v \leq \frac{\xi_u + \xi_v}{2}$ loses a factor. Let's see if we can avoid it.

Going back: we want $L_S \preceq \varepsilon L$ where $L_S = \sum_{e \in E} \mathbf{1}_{e \subseteq S} L_e$.

**Step 35: Interlacing families approach.**

This is reminiscent of the Marcus-Spielman-Srivastava result on the existence of bipartite Ramanujan graphs / the Kadison-Singer problem. In particular, their work on **interlacing families** shows that certain random partitions produce parts with good spectral properties.

**Theorem (Marcus-Spielman-Srivastava, 2015, "Interlacing Families II"):** Let $v_1, \ldots, v_m \in \mathbb{R}^d$ with $\sum_i v_i v_i^\top = I$. Let $\varepsilon_1, \ldots, \varepsilon_m$ be independent $\{0,1\}$-valued random variables with $\mathbb{E}[\varepsilon_i] = p_i$. Then:
$$\mathbb{E}\left[\lambda_{\max}\left(\sum_i \varepsilon_i v_i v_i^\top\right)\right] \leq \left(\sqrt{\max_i p_i} + \sqrt{r}\right)^2$$
where $r = \text{tr}(\mathbb{E}[\sum_i \varepsilon_i v_i v_i^\top]) = \sum_i p_i$.

Wait, this isn't quite the right statement. Let me recall the correct version.

The **Kadison-Singer / Weaver's $KS_2$ conjecture** (proved by MSS 2015): There exist universal constants $\eta, \theta > 0$ such that: if $w_1, \ldots, w_m \in \mathbb{R}^d$ satisfy $\sum_i w_i w_i^\top = I$ and $\|w_i\|^2 \leq \eta$ for all $i$, then there exists a partition $\{1,\ldots,m\} = T_1 \cup T_2$ such that $\|\sum_{i \in T_j} w_i w_i^\top\| \leq 1 - \theta$ for $j = 1, 2$.

More precisely, MSS proved: if $\sum_i v_i v_i^\top = I$ and $\|v_i\|^2 \leq \alpha$ for all $i$, then there exists a signing $\varepsilon_i \in \{-1, +1\}$ such that $\|\sum_i \varepsilon_i v_i v_i^\top\| \leq 2\sqrt{\alpha}$ (when $\alpha$ is small).

Actually, the precise result we need is:

**Theorem (MSS 2015, Corollary 1.5):** Let $v_1, \ldots, v_m \in \mathbb{R}^d$ with $\sum_i v_i v_i^\top = I$ and $\|v_i\|^2 \leq \alpha$ for all $i$. For independent random variables $\delta_i$ with $\Pr[\delta_i = 1] = \Pr[\delta_i = 0] = 1/2$, there exists a choice of $\delta_i$ such that:
$$\left\|\sum_i \delta_i v_i v_i^\top\right\| \leq \frac{1}{2} + \sqrt{\alpha}.$$

This means we can partition the vectors into two groups, each with spectral norm at most $\frac{1}{2} + \sqrt{\alpha}$.

**Step 36: Applying MSS iteratively.**

Let's normalize. Write $L = \sum_{e \in E} L_e$. In the normalized space (image of $L$), let $\tilde{L}_e = L^{\dagger/2} L_e L^{\dagger/2}$. Then $\sum_e \tilde{L}_e = I_{n-1}$ (for connected $G$; handle components separately).

Each $\tilde{L}_e$ is rank-1 with $\|\tilde{L}_e\|_{\text{op}} = \text{tr}(\tilde{L}_e) = R_e$ (effective resistance of edge $e$).

Now, $\sum_e R_e = n - 1$.

We want to find $S$ with $|S| \geq c\varepsilon n$ such that $\sum_{e \subseteq S} \tilde{L}_e \preceq \varepsilon I$.

**Step 37: Iterative halving using MSS.**

By the MSS theorem, if $\max_e R_e \leq \alpha$, we can partition $E$ into $E_1, E_2$ such that $\|\sum_{e \in E_j} \tilde{L}_e\| \leq \frac{1}{2} + \sqrt{\alpha}$ for each $j$.

But we're partitioning **vertices**, not edges. The MSS result as stated partitions vectors (edges in our case), not vertices.

**Step 38: Vertex-based partition using MSS.**

We need a vertex-based version. Let's reformulate.

Recall $B_v = \sum_{u \sim v} L_{\{u,v\}}$ and $\sum_v B_v = 2L$. Let $\tilde{B}_v = \frac{1}{2}L^{\dagger/2} B_v L^{\dagger/2}$, so $\sum_v \tilde{B}_v = I_{n-1}$.

Each $\tilde{B}_v$ is PSD with $\text{tr}(\tilde{B}_v) = \frac{1}{2}\sum_{u \sim v} R_{\{u,v\}}$. Also $\|\tilde{B}_v\| \leq \text{tr}(\tilde{B}_v)$ (since $\tilde{B}_v$ is PSD) but could be as large as 1 (e.g., for a vertex connected to all others in a star).

Hmm, $\|\tilde{B}_v\|$ could be large. For the MSS approach, we need $\|\tilde{B}_v\| \leq \alpha$ for small $\alpha$.

**Step 39: Handling large $\|\tilde{B}_v\|$.**

If some vertex $v$ has $\|\tilde{B}_v\| = \text{tr}(\tilde{B}_v) \geq \varepsilon/2$, then $v$ contributes significantly. There can be at most $2/\varepsilon$ such vertices (since $\sum_v \text{tr}(\tilde{B}_v) = n-1$ and each contributes $\geq \varepsilon/2$... wait, $\sum_v \text{tr}(\tilde{B}_v) = n-1$, so there are at most $2(n-1)/\varepsilon$ such vertices... that's too many).

Actually, $\text{tr}(\tilde{B}_v) = \frac{1}{2}\sum_{u \sim v} R_{\{u,v\}}$. Since $\sum_e R_e = n-1$, we have $\sum_v \text{tr}(\tilde{B}_v) = \sum_v \frac{1}{2}\sum_{u \sim v} R_{\{u,v\}} = \sum_e R_e = n-1$. So $\sum_v \text{tr}(\tilde{B}_v) = n-1$.

The number of vertices with $\text{tr}(\tilde{B}_v) \geq t$ is at most $(n-1)/t$.

**Step 40: The key idea — split into "light" and "heavy" vertices.**

Let $\alpha > 0$ be a parameter. Call vertex $v$ **heavy** if $\|\tilde{B}_v\|_{\text{op}} > \alpha$, and **light** otherwise. Let $H$ be the set of heavy vertices and $\ell = V \setminus H$ the light vertices.

Since $\tilde{B}_v$ is PSD, $\|\tilde{B}_v\| \leq \text{tr}(\tilde{B}_v)$. So if $\text{tr}(\tilde{B}_v) \leq \alpha$, then $v$ is light. The number of heavy vertices is at most $(n-1)/\alpha$.

**Step 41: Applying MSS to light vertices.**

Among the light vertices, $\sum_{v \in \ell} \tilde{B}_v \preceq I$ and each $\|\tilde{B}_v\| \leq \alpha$.

We can decompose $\tilde{B}_v$ into rank-1 components. Write $\tilde{B}_v = \sum_j \tilde{w}_{v,j} \tilde{w}_{v,j}^\top$ where $\|\tilde{w}_{v,j}\|^2 \leq \alpha$.

But actually, for the MSS partition result, we can work with PSD matrices directly, not just rank-1.

**Theorem (MSS-type for PSD matrices):** Let $A_1, \ldots, A_N$ be PSD matrices with $\sum_i A_i = I$ and $\|A_i\| \leq \alpha$. Then there exists a partition into $k$ groups such that $\|\sum_{i \in \text{group}_j} A_i\| \leq \frac{1}{k} + O(\sqrt{\alpha/k})$ for each group $j$.

Actually, let me use the simpler approach of **repeated halving**.

By MSS (Corollary 1.5 of their 2015 Annals paper), if $\sum_i A_i = I$ with $\|A_i\| \leq \alpha$, there exists a partition into two sets $T_1, T_2$ with $\|\sum_{i \in T_j} A_i\| \leq \frac{1}{2} + \sqrt{\alpha}$.

Iterating $\log_2(1/\varepsilon)$ times (at each step, take the smaller-norm half), we get a subset $T$ of the indices with $|T| \geq N/2^{\log_2(1/\varepsilon)} = N\varepsilon$ and $\|\sum_{i \in T} A_i\| \leq \varepsilon + O(\sqrt{\alpha} \log(1/\varepsilon))$... 

Actually, the iteration doesn't quite work this cleanly because after the first split, the matrices in each group don't sum to a multiple of $I$ anymore.

**Step 42: Direct application of MSS / Weaver's theorem.**

Let me use a more direct version. The following is a consequence of the resolution of the Kadison-Singer problem:

**Theorem (Weaver's $KS_r$, proved by MSS):** For every $r \geq 2$, there exists $\alpha = \alpha(r) > 0$ such that: if $w_1, \ldots, w_m \in \mathbb{R}^d$ with $\sum_i w_i w_i^\top = I$ and $\|w_i\|^2 \leq \alpha$ for all $i$, then there exists a partition $\{1,\ldots,m\} = T_1 \cup \cdots \cup T_r$ such that $\|\sum_{i \in T_j} w_i w_i^\top\| \leq \frac{r-1}{r} + \frac{1}{r}$ ... 

Hmm, let me look at this differently. The MSS result gives: for $\alpha$ small enough, a partition into 2 parts each with norm $\leq 1/2 + \sqrt{\alpha}$. By partitioning into $r$ parts (using a more general version), each part has norm $\leq 1/r + C\sqrt{\alpha/r}$ for some constant $C$.

**Step 43: Correct statement and application.**

Let me use the following clean result, which follows from MSS:

**Corollary:** There exist universal constants $C, \alpha_0 > 0$ such that: if $A_1, \ldots, A_N$ are PSD matrices in $\mathbb{R}^{d \times d}$ with $\sum_i A_i = I$ and $\|A_i\| \leq \alpha \leq \alpha_0$, and $\delta_1, \ldots, \delta_N$ are independent Bernoulli random variables with $\mathbb{E}[\delta_i] = p$ for some $p \in (0,1)$, then there exists a choice of $\delta_i$ such that:
$$\left\|\sum_i \delta_i A_i - pI\right\| \leq C\sqrt{p\alpha}.$$

This follows from the MSS proof technique (see, e.g., Theorem 1.1 in Anari-Gharan 2014 or the original MSS paper).

In particular, $\|\sum_i \delta_i A_i\| \leq p + C\sqrt{p\alpha}$.

**Application to our problem:** Take $A_v = \tilde{B}_v$ for light vertices $v$ (with $\|\tilde{B}_v\| \leq \alpha$). We want $\sum_{v \in S \cap \ell} \tilde{B}_v \preceq \varepsilon' I$ for some $\varepsilon'$.

With $p = \varepsilon'/(1 + C\sqrt{\alpha/\varepsilon'})$... this is getting circular.

**Step 44: Let me try a completely different, more elementary approach.**

**Approach: Random sampling with Markov's inequality on the spectral norm.**

Let $p = c_0 \varepsilon$ for a small constant $c_0$. Include each vertex independently with probability $p$.

We showed $L_S \preceq \frac{1}{2}\sum_v \xi_v B_v$ (from Step 32, using $\xi_u\xi_v \leq \frac{\xi_u+\xi_v}{2}$).

Wait, actually that bound was: $x^\top L_S x \leq \frac{1}{2}\sum_v \xi_v f_v(x)$ where $f_v(x) = x^\top B_v x$. But this means $L_S \preceq \frac{1}{2}\sum_v \xi_v B_v$, which is a **deterministic** inequality (for any realization of $\xi$).

So if $\frac{1}{2}\sum_v \xi_v B_v \preceq \varepsilon L$, then $L_S \preceq \varepsilon L$.

Now $\frac{1}{2}\sum_v \xi_v B_v \preceq \varepsilon L$ iff $\sum_v \xi_v \tilde{B}_v \preceq 2\varepsilon I$ (in the normalized space).

$\mathbb{E}[\sum_v \xi_v \tilde{B}_v] = p \cdot I_{n-1}$ (since $\sum_v \tilde{B}_v = I_{n-1}$).

We want $\|\sum_v \xi_v \tilde{B}_v\| \leq 2\varepsilon$ with positive probability, while $|S| \geq c\varepsilon n$.

By Markov's inequality on the operator norm:
$$\mathbb{E}\left[\left\|\sum_v \xi_v \tilde{B}_v\right\|\right] \leq \mathbb{E}\left[\text{tr}\left(\sum_v \xi_v \tilde{B}_v\right)\right] = p(n-1).$$

So $\Pr[\|\sum_v \xi_v \tilde{B}_v\| > 2\varepsilon] \leq \frac{p(n-1)}{2\varepsilon}$.

With $p = c_0\varepsilon$: $\frac{c_0\varepsilon(n-1)}{2\varepsilon} = \frac{c_0(n-1)}{2}$. This is $\gg 1$ for large $n$, so Markov doesn't help directly.

**Step 45: Using higher moments / trace method.**

$\mathbb{E}[\text{tr}((\sum_v \xi_v \tilde{B}_v)^k)]$ for large $k$ can give better bounds on $\|\sum_v \xi_v \tilde{B}_v\|$.

But this is essentially the matrix moment method, which leads back to matrix concentration inequalities.

**Step 46: Let me reconsider the problem from scratch.**

Perhaps the answer is **yes** and the proof uses a simple probabilistic or combinatorial argument that I'm overcomplicating.

**Key insight:** We don't need the AM-GM bound. Let's work directly with $L_S$.

**Approach: Partition $V$ into $k = \lceil 1/\varepsilon \rceil$ parts and use the pigeonhole principle.**

Randomly partition $V$ into $k$ parts $V_1, \ldots, V_k$ (each vertex independently and uniformly assigned to a part).

$\sum_{i=1}^k L_{V_i} \preceq L$ (deterministically, as shown in Step 27).

Now, for each $x$ in the unit sphere of the image of $L$ (i.e., $\|x\| = 1$, $x \perp \mathbf{1}$):

$$\sum_{i=1}^k x^\top L_{V_i} x \leq x^\top L x.$$

By pigeonhole, for each such $x$, there exists $i(x)$ with $x^\top L_{V_i(x)} x \leq \frac{1}{k} x^\top L x \leq \varepsilon \cdot x^\top L x$.

The issue is making this uniform over all $x$. But note that we have $k$ PSD matrices summing to at most $L$, and we want one of them to be $\preceq \varepsilon L$.

**Claim:** If $M_1, \ldots, M_k$ are PSD matrices with $\sum_i M_i \preceq L$, it does NOT follow that some $M_i \preceq \frac{1}{k} L$.

**Counterexample:** $L = I_2$, $k = 2$, $M_1 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, $M_2 = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. Then $M_1 + M_2 = I$, but $M_1 \not\preceq \frac{1}{2}I$ (since $\lambda_{\max}(M_1) = 1 > 1/2$).

So the pigeonhole argument fails for a worst-case partition. But we're using a **random** partition, and the $M_i$'s have additional structure (they come from vertex subsets).

**Step 47: Exploiting the structure of vertex-induced subgraphs.**

For a random partition, the edges within each part are random. The key structural property is:

For each edge $e = \{u,v\}$, $\Pr[e \subseteq V_i] = 1/k^2$ (not $1/k$). So $\mathbb{E}[L_{V_i}] = \frac{1}{k^2} L$, which is much smaller than $\frac{1}{k} L$.

The sum $\sum_i L_{V_i}$ has expectation $\frac{1}{k} L$, and the "missing" $\frac{k-1}{k} L$ comes from edges between different parts.

So on average, $L_{V_i}$ is $\frac{1}{k^2} L$, which is $\frac{\varepsilon}{k} L \ll \varepsilon L$. We just need concentration.

**Step 48: Concentration for a single part.**

Fix $i = 1$. $L_{V_1} = \sum_{e \in E} \mathbf{1}_{e \subseteq V_1} L_e$.

In the normalized space: $\tilde{L}_{V_1} = \sum_e \mathbf{1}_{e \subseteq V_1} \tilde{L}_e$ where $\tilde{L}_e = L^{\dagger/2} L_e L^{\dagger/2}$.

$\mathbb{E}[\tilde{L}_{V_1}] = \frac{1}{k^2} I_{n-1}$.

Each $\tilde{L}_e$ has $\|\tilde{L}_e\| = R_e$ (effective resistance).

The indicators $\mathbf{1}_{e \subseteq V_1}$ are NOT independent across edges, but they have a nice structure: they are determined by the independent vertex assignments.

**Step 49: Reduction to independent vertex variables.**

$\mathbf{1}_{e \subseteq V_1}$ for $e = \{u,v\}$ equals $\mathbf{1}_{u \in V_1} \cdot \mathbf{1}_{v \in V_1}$. The vertex indicators $\zeta_v = \mathbf{1}_{v \in V_1}$ are independent Bernoulli($1/k$).

So $\tilde{L}_{V_1} = \sum_{\{u,v\} \in E} \zeta_u \zeta_v \tilde{L}_{\{u,v\}}$.

This is a **polynomial** (degree 2) in independent random variables. We can use **decoupling inequalities** or the **Hanson-Wright inequality** for matrix-valued random variables.

**Step 50: Using the Hanson-Wright inequality (matrix version).**

Actually, let's go back to the AM-GM approach but be more careful.

From Step 32: $L_S \preceq \frac{1}{2}\sum_v \zeta_v B_v$ where $\zeta_v = \mathbf{1}_{v \in V_1}$ are independent Bernoulli($1/k$).

In the normalized space: $\tilde{L}_{V_1} \preceq \frac{1}{2}\sum_v \zeta_v \tilde{B}_v$.

$\mathbb{E}[\frac{1}{2}\sum_v \zeta_v \tilde{B}_v] = \frac{1}{2k} I_{n-1}$.

We want $\frac{1}{2}\sum_v \zeta_v \tilde{B}_v \preceq \varepsilon I_{n-1}$, i.e., $\|\frac{1}{2}\sum_v \zeta_v \tilde{B}_v\| \leq \varepsilon$.

Since $\varepsilon \geq 1/k$ (as $k = \lceil 1/\varepsilon \rceil$), we need the sum to be at most $2k\varepsilon \geq 2$ times its expectation. Actually, $\frac{1}{2k} \leq \frac{\varepsilon}{2}$, so we need the norm to be at most $2\varepsilon/(2 \cdot \frac{1}{2k}) = 2k\varepsilon$ times the expected norm... Let me just directly apply Matrix Chernoff.

**Matrix Chernoff (Tropp 2012, Theorem 5.1.1):** Let $X_1, \ldots, X_N$ be independent random PSD matrices of dimension $d$ with $X_i \preceq R \cdot I$ a.s. Let $\mu_{\max} = \lambda_{\max}(\mathbb{E}[\sum_i X_i])$. Then:
$$\Pr\left[\lambda_{\max}\left(\sum_i X_i\right) \geq t\right] \leq d \cdot \left(\frac{e\mu_{\max}}{t}\right)^{t/R} \quad \text{for } t \geq e\mu_{\max}.$$

Apply with $X_v = \frac{1}{2}\zeta_v \tilde{B}_v$. Then $\|X_v\| \leq \frac{1}{2}\|\tilde{B}_v\| \leq 1$ (since $\tilde{B}_v \preceq 2I$ as shown earlier). So $R = 1$.

$\mu_{\max} = \frac{1}{2k}$, $d = n-1$, $t = \varepsilon$.

For $t \geq e\mu_{\max}$: $\varepsilon \geq \frac{e}{2k} \geq \frac{e}{2} \cdot \frac{\varepsilon}{2} = \frac{e\varepsilon}{4}$. Since $e/4 < 1$, this is satisfied.

Actually, $k = \lceil 1/\varepsilon \rceil \leq 1/\varepsilon + 1 \leq 2/\varepsilon$, so $\mu_{\max} = \frac{1}{2k} \geq \frac{\varepsilon}{4}$. And $t = \varepsilon$, so $t/\mu_{\max} \leq 4$. We need $t \geq e\mu_{\max}$, i.e., $4 \geq e$. Since $e \approx 2.718 < 4$, yes.

$$\Pr\left[\left\|\sum_v X_v\right\| \geq \varepsilon\right] \leq (n-1) \cdot \left(\frac{e/(2k)}{\varepsilon}\right)^{\varepsilon/1} = (n-1) \cdot \left(\frac{e}{2k\varepsilon}\right)^{\varepsilon}.$$

Since $k \geq 1/\varepsilon$, $2k\varepsilon \geq 2$, so $\frac{e}{2k\varepsilon} \leq \frac{e}{2} \approx 1.36$.

This gives $(n-1) \cdot (e/2)^{\varepsilon}$, which is $\geq n-1$ since $e/2 > 1$. **The bound is useless!**

The problem is that $\varepsilon$ can be very small (close to 0), making $(e/2)^\varepsilon \approx 1$, and the factor $n-1$ dominates.

**Step 51: The issue and resolution.**

The Matrix Chernoff bound has a factor of $d$ (dimension) that we can't overcome with the current approach when $\varepsilon$ is small.

However, note that we have $n$ independent random variables (vertex indicators), and the matrices $\tilde{B}_v$ have $\text{tr}(\tilde{B}_v)$ summing to $n-1$. The "typical" $\tilde{B}_v$ has trace $\approx 1$, and the bound $\|\tilde{B}_v\| \leq 2$ is loose for most vertices.

**Key improvement:** Use the **intrinsic dimension** version of Matrix Chernoff.

**Matrix Chernoff (intrinsic dimension version, Tropp 2015, Theorem 7.7.1):** Under the same setup, let $\sigma^2 = \|\sum_i \mathbb{E}[X_i^2]\|$ (matrix variance statistic). Then:
$$\Pr\left[\lambda_{\max}\left(\sum_i X_i\right) \geq t\right] \leq \frac{\text{tr}(\mathbb{E}[\sum_i X_i])}{\sigma^2} \cdot \exp\left(-\frac{\sigma^2}{R} h\left(\frac{Rt}{\sigma^2}\right)\right)$$
where $h(u) = (1+u)\ln(1+u) - u$.

Hmm, this is getting complicated. Let me try yet another approach.

**Step 52: A cleaner approach using the fact that $\tilde{B}_v$ are rank-bounded.**

Actually, $\tilde{B}_v$ has rank at most $d_v$ (degree of $v$). For a vertex of degree $d_v$, $\tilde{B}_v = \sum_{u \sim v} \tilde{L}_{\{u,v\}}$, which is a sum of $d_v$ rank-1 matrices.

But this doesn't directly help with the operator norm bound.

**Step 53: Alternative approach — don't use AM-GM, use a different relaxation.**

Instead of bounding $\xi_u\xi_v \leq \frac{\xi_u + \xi_v}{2}$, let's try:

$\xi_u \xi_v = \xi_u \cdot \xi_v$. If we condition on the "even" vertices and then the "odd" vertices (using a graph coloring), we can decouple.

**Approach via proper coloring:** Let $\chi: V \to \{1, \ldots, q\}$ be a proper coloring of $G$ (so adjacent vertices get different colors). Then for any $S \subseteq V$, $E(S,S) = \emptyset$ if $S$ is monochromatic. But $S$ need not be monochromatic.

If $G$ is $q$-colorable, take $S$ to be the largest color class: $|S| \geq n/q$. Then $S$ is independent, so $L_S = 0 \preceq \varepsilon L$. This gives $|S| \geq n/q$.

For $q = \lceil 1/\varepsilon \rceil$, this gives $|S| \geq \varepsilon n$. But $G$ might not be $\lceil 1/\varepsilon \rceil$-colorable!

For general graphs, $\chi(G)$ can be as large as $n$, so this approach gives $|S| \geq 1$, which is useless.

**Step 54: The crucial realization — we don't need an independent set.**

For dense graphs (large chromatic number), the spectral condition $L_S \preceq \varepsilon L$ can be satisfied by non-independent sets. The $K_n$ example showed we can take $|S| = \varepsilon n$ with $S$ inducing a clique!

So the problem is really about the spectral condition, not about independence. Let me think about what makes $L_S \preceq \varepsilon L$ possible.

$L_S \preceq \varepsilon L$ means that the edges within $S$ are "spectrally sparse" relative to the whole graph. For $K_n$, the edges within $S$ form $K_s$ with $s = \varepsilon n$, and $K_s$ has $\binom{s}{2} \approx \varepsilon^2 n^2/2$ edges while $K_n$ has $\binom{n}{2} \approx n^2/2$ edges. The spectral condition holds because $K_s$'s Laplacian eigenvalues are $s$ (with multiplicity $s-1$) and $0$, while $\varepsilon$ times $K_n$'s eigenvalues are $\varepsilon n$ (with multiplicity $n-1$) and $0$. Since $s = \varepsilon n$, we get $s \leq \varepsilon n$, which is tight.

**Step 55: General strategy — random sampling with probability $\sqrt{\varepsilon}$.**

Wait, for $K_n$ we could take $|S| = \varepsilon n$. What if we sample with probability $p = \varepsilon$?

For a general graph, sample each vertex with probability $p$. Then $|S| \approx pn$ and $|E(S,S)| \approx p^2 |E|$.

The spectral condition $L_S \preceq \varepsilon L$ requires more than just $|E(S,S)| \leq \varepsilon |E|$. But for "well-behaved" graphs, $p^2 |E| \leq \varepsilon |E|$ when $p \leq \sqrt{\varepsilon}$, giving $|S| \approx \sqrt{\varepsilon} n$. But we want $|S| \geq c\varepsilon n$, which is smaller, so this is fine.

But we need the spectral condition, not just edge counting. Let me think about when $L_S \preceq \varepsilon L$ can fail.

**Step 56: When can $L_S \preceq \varepsilon L$ fail?**

$L_S \preceq \varepsilon L$ fails if there exists $x$ with $x^\top L_S x > \varepsilon \cdot x^\top L x$. This means there's a vector $x$ that "sees" a lot of the edges within $S$ relative to all edges.

For example, if $S$ contains a bottleneck: a set $A \subseteq S$ with many edges within $A$ but few edges from $A$ to $V \setminus A$. Then taking $x = \mathbf{1}_A - \frac{|A|}{n}\mathbf{1}$ would give a large ratio.

**Step 57: The correct approach — using the expander decomposition or similar.**

Actually, I think the right approach is much simpler. Let me reconsider.

**Claim:** For any graph $G$ and any $\varepsilon \in (0,1)$, sampling each vertex independently with probability $p = \varepsilon/2$ gives a set $S$ with $\mathbb{E}[|S|] = \varepsilon n/2$ and $\mathbb{E}[L_S] = \frac{\varepsilon^2}{4} L \preceq \frac{\varepsilon}{4} L$.

By the AM-GM bound (Step 32), $L_S \preceq \frac{1}{2}\sum_v \xi_v B_v$.

Now, $\sum_v \xi_v B_v = \sum_v \xi_v \sum_{u \sim v} L_{\{u,v\}} = \sum_{\{u,v\} \in E} (\xi_u + \xi_v) L_{\{u,v\}}$.

So $L_S \preceq \frac{1}{2}\sum_e (\xi_u + \xi_v) L_e$.

For each edge $e = \{u,v\}$, $\xi_u + \xi_v \in \{0, 1, 2\}$ with $\mathbb{E}[\xi_u + \xi_v] = 2p = \varepsilon$.

We want $\frac{1}{2}\sum_e (\xi_u + \xi_v) L_e \preceq \varepsilon L$, i.e., $\sum_e (\xi_u + \xi_v) \tilde{L}_e \preceq 2\varepsilon I$.

Define $Y_e = (\xi_u + \xi_v) \tilde{L}_e$. Then $\mathbb{E}[Y_e] = \varepsilon \tilde{L}_e$, $\sum_e \mathbb{E}[Y_e] = \varepsilon I$, and $\|Y_e\| \leq 2R_e \leq 4$ (since $\xi_u + \xi_v \leq 2$ and $\|\tilde{L}_e\| = R_e \leq 2$).

But the $Y_e$'s are NOT independent (edges sharing a vertex have correlated $\xi$'s).

**Step 58: Decomposing into independent groups.**

By the edge coloring theorem (Vizing's theorem), the edges of $G$ can be colored with $\Delta + 1$ colors (where $\Delta$ is the max degree) such that edges of the same color form a matching. Edges in a matching have disjoint vertex sets, so their $Y_e$ values are independent.

But this decomposition has $\Delta + 1$ groups, which can be large.

**Alternative:** Use the fact that the dependency graph of the $Y_e$'s has bounded "fractional chromatic number" or use a direct argument.

**Step 59: A cleaner approach — conditioning on a partition.**

Let me try a completely different strategy.

**Strategy:** Partition $V$ into $k = \lceil 2/\varepsilon \rceil$ parts $V_1, \ldots, V_k$ uniformly at random. We will show that with positive probability, $|V_1| \geq \varepsilon n / 4$ and $L_{V_1} \preceq \varepsilon L$.

**Size:** $\mathbb{E}[|V_1|] = n/k \geq \varepsilon n/2$. By Chernoff, $\Pr[|V_1| < \varepsilon n/4] \leq e^{-\Omega(\varepsilon n)}$.

**Spectral condition:** We need to show $\Pr[L_{V_1} \not\preceq \varepsilon L]$ is small (or at least $< 1 - e^{-\Omega(\varepsilon n)}$).

$L_{V_1} = \sum_e \mathbf{1}_{e \subseteq V_1} L_e$. For $e = \{u,v\}$, $\Pr[e \subseteq V_1] = 1/k^2 \leq \varepsilon^2/4$.

$\mathbb{E}[L_{V_1}] = \frac{1}{k^2} L \preceq \frac{\varepsilon^2}{4} L$.

We want $L_{V_1} \preceq \varepsilon L$, i.e., $\tilde{L}_{V_1} \preceq \varepsilon I$, where $\tilde{L}_{V_1} = \sum_e \mathbf{1}_{e \subseteq V_1} \tilde{L}_e$ and $\mathbb{E}[\tilde{L}_{V_1}] = \frac{1}{k^2} I \preceq \frac{\varepsilon^2}{4} I$.

We need $\|\tilde{L}_{V_1}\| \leq \varepsilon$, while $\|\mathbb{E}[\tilde{L}_{V_1}]\| \leq \varepsilon^2/4$. So we need the norm to be at most $4/\varepsilon$ times its expectation. For small $\varepsilon$, this is a large multiplicative factor, which should be achievable.

**Step 60: Using the bounded differences / McDiarmid approach.**

The random variable $\|\tilde{L}_{V_1}\|$ is a function of the independent vertex assignments $\chi(v) \in \{1, \ldots, k\}$.

Changing the assignment of a single vertex $v$ can change $\tilde{L}_{V_1}$ by at most $\pm \tilde{B}_v$ (adding or removing all edges incident to $v$ within $V_1$). So $\|\tilde{L}_{V_1}\|$ changes by at most $\|\tilde{B}_v\| \leq 2$.

But McDiarmid's inequality gives:
$$\Pr[\|\tilde{L}_{V_1}\| - \mathbb{E}[\|\tilde{L}_{V_1}\|] \geq t] \leq \exp\left(-\frac{2t^2}{\sum_v c_v^2}\right) = \exp\left(-\frac{2t^2}{4n}\right) = \exp\left(-\frac{t^2}{2n}\right).$$

We need $\mathbb{E}[\|\tilde{L}_{V_1}\|] + t \leq \varepsilon$, so $t = \varepsilon - \mathbb{E}[\|\tilde{L}_{V_1}\|]$.

But $\mathbb{E}[\|\tilde{L}_{V_1}\|] \leq \mathbb{E}[\text{tr}(\tilde{L}_{V_1})] = \frac{n-1}{k^2} \leq \frac{\varepsilon^2(n-1)}{4}$.

For large $n$, $\mathbb{E}[\|\tilde{L}_{V_1}\|] \approx \varepsilon^2 n / 4$, which is $\gg \varepsilon$ when $n \gg 4/\varepsilon$. So the expected trace is already too large!

Wait, this can't be right. The trace of $\tilde{L}_{V_1}$ is $\sum_e \mathbf{1}_{e \subseteq V_1} R_e$, with expectation $\frac{1}{k^2}\sum_e R_e = \frac{n-1}{k^2}$. For $k = \lceil 2/\varepsilon \rceil$, this is $\approx \frac{\varepsilon^2 n}{4}$.

The operator norm $\|\tilde{L}_{V_1}\|$ is at most the trace, but can be much smaller. However, the trace bound gives $\|\tilde{L}_{V_1}\| \leq \frac{\varepsilon^2 n}{4}$ in expectation, which is $\gg \varepsilon$ for large $n$.

**This means the approach of random partition into $O(1/\varepsilon)$ parts doesn't work directly!**

The issue is that even though $\mathbb{E}[\tilde{L}_{V_1}] = \frac{\varepsilon^2}{4} I$, the actual $\tilde{L}_{V_1}$ can have large eigenvalues because the trace is $\Theta(\varepsilon^2 n)$ and the dimension is $n-1$, so the average eigenvalue is $\Theta(\varepsilon^2)$, but the maximum eigenvalue could be much larger.

**Step 61: Reconsidering the problem for specific graph families.**

Let me check: for a path graph $P_n$, what happens?

$P_n$: vertices $1, 2, \ldots, n$, edges $\{i, i+1\}$. $L$ is the tridiagonal matrix. Effective resistances: $R_{\{i,i+1\}} = 1$ for all $i$ (in a path, the effective resistance of each edge is 1, since removing it disconnects the graph... wait, no. For a path, the effective resistance between $i$ and $i+1$ is 1 because there's only one path).

Actually, for a path on $n$ vertices, $R_{\{i,i+1\}} = 1$ for each edge (since the only path from $i$ to $i+1$ uses that edge, and the resistance is 1). $\sum_e R_e = n-1$. ✓

Take $S = \{1, 2, \ldots, s\}$ with $s = \varepsilon n$. Then $G_S$ is a path on $s$ vertices (plus $n - s$ isolated vertices). $L_S$ is the Laplacian of this path.

The largest eigenvalue of $L_{P_s}$ is $2 - 2\cos(\pi(s-1)/s) \approx 4$ for large $s$. The largest eigenvalue of $L_{P_n}$ is $2 - 2\cos(\pi(n-1)/n) \approx 4$ for large $n$.

So $\lambda_{\max}(L_S) \approx 4$ and $\varepsilon \lambda_{\max}(L) \approx 4\varepsilon$. For $\varepsilon < 1$, $L_S \not\preceq \varepsilon L$ because $4 > 4\varepsilon$.

**So for the path graph, taking a contiguous set of $\varepsilon n$ vertices does NOT give an $\varepsilon$-light set!**

What if we take a **spread-out** set? E.g., $S = \{1, k+1, 2k+1, \ldots\}$ with $k = \lceil 1/\varepsilon \rceil$. Then $|S| \approx \varepsilon n$ and $E(S,S) = \emptyset$ (no edges within $S$ since consecutive elements of $S$ are distance $k$ apart). So $L_S = 0 \preceq \varepsilon L$. ✓

For the path, an independent set of size $\varepsilon n$ works. And $\alpha(P_n) = \lceil n/2 \rceil \geq \varepsilon n$ for $\varepsilon \leq 1/2$.

**Step 62: Back to the general problem.**

The path example shows that we need to be careful about which vertices we choose. A random contiguous block doesn't work, but a spread-out set does.

For general graphs, the question is whether we can always find a set $S$ with $|S| \geq c\varepsilon n$ and $L_S \preceq \varepsilon L$.

**Key insight from the path example:** The set $S$ should be "spread out" in the graph, not clustered. An independent set is maximally spread out (no edges within $S$).

**Step 63: Reduction to finding large independent sets... but with a twist.**

For any graph $G$, $\alpha(G) \geq \frac{n}{\bar{d}+1}$ where $\bar{d} = 2|E|/n$ is the average degree (Turán's bound). If $\bar{d} \leq 1/\varepsilon - 1$, then $\alpha(G) \geq \varepsilon n$, and we're done (take $S$ to be an independent set of size $\varepsilon n$).

If $\bar{d} > 1/\varepsilon - 1$, i.e., the graph is dense, we need a different approach. But for dense graphs, we saw ($K_n$ example) that non-independent sets can be $\varepsilon$-light.

**Step 64: Dense case analysis.**

Suppose $\bar{d} \geq 1/\varepsilon$. We want $S$ with $|S| = s \geq c\varepsilon n$ and $L_S \preceq \varepsilon L$.

**Claim:** For any graph $G$ with $n$ vertices, taking $S$ to be a uniformly random subset of size $s = \lfloor c\varepsilon n \rfloor$ (for small enough $c$), we have $\mathbb{E}[L_S] \preceq \varepsilon L$ and concentration gives $L_S \preceq \varepsilon L$ with positive probability.

$\mathbb{E}[L_S] = \frac{s(s-1)}{n(n-1)} L \approx c^2 \varepsilon^2 L \preceq \varepsilon L$ (for $c \leq 1$).

But we need concentration. The issue is the same as before.

**Step 65: A fundamentally different approach — using the spectral condition directly.**

Let me think about what $L_S \preceq \varepsilon L$ means graph-theoretically.

$L_S \preceq \varepsilon L$ iff $L - \frac{1}{\varepsilon} L_S \succeq 0$ iff the graph $G$ with edges in $E(S,S)$ weighted by $1/\varepsilon$ and all other edges weighted by 1 has a PSD Laplacian... that's always true. Let me re-think.

$\varepsilon L - L_S \succeq 0$ iff $\varepsilon L - L_S$ is a valid Laplacian (up to scaling). Since $\varepsilon L - L_S = \varepsilon \sum_{e \notin E(S,S)} L_e + (\varepsilon - 1)\sum_{e \in E(S,S)} L_e$. For this to be PSD, we need the "negative" edges (those in $E(S,S)$ with coefficient $\varepsilon - 1 < 0$) to be "absorbed" by the positive edges.

$\varepsilon L - L_S = \varepsilon \sum_{e \notin E(S,S)} L_e + (\varepsilon - 1)\sum_{e \in E(S,S)} L_e = \varepsilon L_{\bar{S}} + (\varepsilon - 1) L_S$

where $L_{\bar{S}} = L - L_S$ is the Laplacian of edges NOT in $E(S,S)$.

Wait: $L = L_S + L_{\text{cut}}$ where $L_{\text{cut}}$ is the Laplacian of edges with at least one endpoint outside $S$. So:

$\varepsilon L - L_S = \varepsilon(L_S + L_{\text{cut}}) - L_S = (\varepsilon - 1)L_S + \varepsilon L_{\text{cut}}$.

For this to be PSD: $\varepsilon L_{\text{cut}} \succeq (1-\varepsilon) L_S$.

This means: the cut edges (those with at least one endpoint outside $S$) must spectrally dominate the internal edges of $S$, up to a factor of $(1-\varepsilon)/\varepsilon$.

**Step 66: Reformulation.**

$S$ is $\varepsilon$-light iff $\varepsilon L_{\text{cut}} \succeq (1-\varepsilon) L_S$, where $L_{\text{cut}} = L - L_S$.

Equivalently: $L_S \preceq \frac{\varepsilon}{1-\varepsilon} L_{\text{cut}}$.

For small $\varepsilon$: $L_S \preceq \frac{\varepsilon}{1-\varepsilon} L_{\text{cut}} \approx \varepsilon L_{\text{cut}}$.

This means: the internal edges of $S$ are spectrally dominated by $\varepsilon$ times the cut edges.

**Step 67: For an independent set, $L_S = 0$, so the condition is trivially satisfied.**

For a non-independent set, we need the cut edges to be "spectrally large" relative to the internal edges.

**Step 68: Using expander decomposition.**

An **expander decomposition** partitions $V$ into clusters $V_1, \ldots, V_k$ such that:
1. Each $G[V_i]$ is a $\phi$-expander (for some parameter $\phi$).
2. The number of inter-cluster edges is at most $\phi |E|$.

But I'm not sure this directly helps.

**Step 69: Let me try the simplest possible approach and see if it works.**

**Approach: Take $S$ to be a random independent set from a proper coloring.**

Every graph $G$ has a proper coloring with $\Delta(G) + 1$ colors (by greedy coloring). The largest color class has size $\geq n/(\Delta + 1)$.

If $\Delta + 1 \leq 1/\varepsilon$, i.e., $\Delta \leq 1/\varepsilon - 1$, then the largest color class has size $\geq \varepsilon n$, and it's an independent set, so it's $\varepsilon$-light.

If $\Delta > 1/\varepsilon - 1$, we need a different argument.

**For dense graphs ($\Delta$ large):** Consider a random subset $S$ where each vertex is included independently with probability $p$. We want $L_S \preceq \varepsilon L$ and $|S| \geq c\varepsilon n$.

**Step 70: The key lemma for dense graphs.**

**Lemma:** For any graph $G$ with minimum degree $\delta \geq 1/(2\varepsilon)$, a random subset $S$ with each vertex included independently with probability $p = 2\varepsilon$ satisfies $L_S \preceq \varepsilon L$ with positive probability, and $|S| \geq \varepsilon n$ with positive probability.

**Proof attempt:** For any $x$:
$$x^\top L_S x = \sum_{\{u,v\} \in E} (x_u - x_v)^2 \xi_u \xi_v.$$

We want this $\leq \varepsilon \sum_{\{u,v\} \in E} (x_u - x_v)^2 = \varepsilon \cdot x^\top L x$.

For each edge $\{u,v\}$, $\mathbb{E}[\xi_u \xi_v] = p^2 = 4\varepsilon^2$. So $\mathbb{E}[x^\top L_S x] = 4\varepsilon^2 \cdot x^\top L x \leq \varepsilon \cdot x^\top L x$ (since $4\varepsilon \leq 4 < \infty$... wait, $4\varepsilon^2 \leq \varepsilon$ iff $\varepsilon \leq 1/4$, which holds for $\varepsilon \leq 1/4$).

So the expected quadratic form is at most $\varepsilon$ times the target, for each $x$. But we need uniform control.

**Step 71: I think the answer is YES and the proof uses a combination of the independent set approach for sparse graphs and a random sampling argument for dense graphs, unified by the probabilistic method.**

Let me now write a clean proof.

---

## Complete Proof

**Theorem.** There exists an absolute constant $c > 0$ such that for every graph $G = (V, E)$ with $|V| = n$ and every $\varepsilon \in (0, 1)$, there exists an $\varepsilon$-light subset $S \subseteq V$ with $|S| \geq c \varepsilon n$.

**Proof.** We will show that $c = 1/4$ works (the exact constant can be optimized).

**Case 1: $\varepsilon n < 4$.** Then $c\varepsilon n < 1$ for $c = 1/4$, so $S = \emptyset$ (or any single vertex) trivially satisfies $|S| \geq 0 \geq c\varepsilon n$ and $L_S = 0 \preceq \varepsilon L$. (If we need $|S| \geq 1$, take any single vertex; then $L_S = 0$.)

**Case 2: $\varepsilon n \geq 4$.** We use the probabilistic method with a random independent set.

**Step A: Constructing a large independent set.**

By the **Turán bound** (probabilistic proof): include each vertex independently with probability $p = 1/(\bar{d}+1)$ where $\bar{d} = 2|E|/n$ is the average degree. Then remove one vertex from each edge that has both endpoints selected. The expected number of surviving vertices is:

$$\mathbb{E}[|S|] \geq pn - p^2|E| = \frac{n}{\bar{d}+1} - \frac{|E|}{(\bar{d}+1)^2} = \frac{n}{\bar{d}+1} - \frac{n\bar{d}}{2(\bar{d}+1)^2} = \frac{n}{\bar{d}+1}\left(1 - \frac{\bar{d}}{2(\bar{d}+1)}\right) = \frac{n}{2(\bar{d}+1)} \cdot \frac{\bar{d}+2}{\bar{d}+1}.$$

So $\alpha(G) \geq \frac{n}{2(\bar{d}+1)}$.

Actually, the standard Turán bound gives $\alpha(G) \geq \sum_v \frac{1}{d_v + 1} \geq \frac{n}{\bar{d}+1}$ (by convexity/AM-HM). Let's just use $\alpha(G) \geq \frac{n}{\bar{d}+1}$.

**Step B: Two sub-cases based on average degree.**

**Sub-case 2a: $\bar{d} \leq \frac{1}{\varepsilon} - 1$, i.e., $\bar{d} + 1 \leq 1/\varepsilon$.**

Then $\alpha(G) \geq \frac{n}{\bar{d}+1} \geq \varepsilon n$. Take $S$ to be any independent set of size $\lceil \varepsilon n / 4 \rceil$ (which exists since $\alpha(G) \geq \varepsilon n \geq \varepsilon n / 4$). Then $L_S = 0 \preceq \varepsilon L$ and $|S| \geq \varepsilon n / 4 = c\varepsilon n$.

**Sub-case 2b: $\bar{d} > \frac{1}{\varepsilon} - 1$, i.e., $\bar{d} + 1 > 1/\varepsilon$, i.e., $|E| > \frac{n}{2}\left(\frac{1}{\varepsilon} - 1\right)$.**

Here the graph is dense. We use a random sampling argument.

**Step C: Random sampling for dense graphs.**

Let $p = \varepsilon / 4$. Include each vertex in $S$ independently with probability $p$.

$\mathbb{E}[|S|] = pn = \varepsilon n / 4$.

By Chernoff's bound, $\Pr[|S| < \varepsilon n / 8] \leq e^{-\varepsilon n / 64}$.

For the spectral condition, we use the AM-GM relaxation from Step 32:

$$L_S \preceq \frac{1}{2}\sum_{v \in V} \xi_v B_v$$

where $\xi_v = \mathbf{1}_{v \in S}$ and $B_v = \sum_{u \sim v} L_{\{u,v\}}$.

So it suffices to show $\sum_v \xi_v B_v \preceq 2\varepsilon L$.

In the normalized space: $\sum_v \xi_v \tilde{B}_v \preceq 2\varepsilon I$ where $\tilde{B}_v = L^{\dagger/2} B_v L^{\dagger/2}$ and $\sum_v \tilde{B}_v = 2I$.

$\mathbb{E}[\sum_v \xi_v \tilde{B}_v] = 2pI = \frac{\varepsilon}{2} I$.

We want $\|\sum_v \xi_v \tilde{B}_v\| \leq 2\varepsilon$, i.e., at most 4 times the expected norm.

Now, each $\tilde{B}_v$ is PSD with $\|\tilde{B}_v\| \leq \text{tr}(\tilde{B}_v)$. But we also know $\tilde{B}_v \preceq 2I$ (since $B_v \preceq 2L$).

**However**, we can get a better bound on $\|\tilde{B}_v\|$ using the structure of dense graphs.

**Step D: Bounding $\|\tilde{B}_v\|$ for dense graphs.**

$\tilde{B}_v = L^{\dagger/2} B_v L^{\dagger/2}$ where $B_v = \sum_{u \sim v} L_{\{u,v\}}$.

$\|\tilde{B}_v\| = \max_{\|x\|=1, x \perp \mathbf{1}} x^\top \tilde{B}_v x = \max_{\|y\|=1, y \perp \mathbf{1}} \frac{y^\top B_v y}{y^\top L y}$... no, that's not right.

$\|\tilde{B}_v\| = \|L^{\dagger/2} B_v L^{\dagger/2}\| = \max_{x \perp \mathbf{1}, \|x\|=1} x^\top L^{\dagger/2} B_v L^{\dagger/2} x$.

Let $y = L^{\dagger/2} x$ (so $x = L^{1/2} y$ for $y$ in the image of $L^{\dagger/2}$). Then $\|x\|^2 = y^\top L y$ and $x^\top L^{\dagger/2} B_v L^{\dagger/2} x = y^\top B_v y$.

So $\|\tilde{B}_v\| = \max_{y \neq 0, y \perp \mathbf{1}} \frac{y^\top B_v y}{y^\top L y}$.

Hmm, this is the maximum generalized eigenvalue of $(B_v, L)$.

**Step E: For any vertex $v$, $\|\tilde{B}_v\| \leq 2$.**

This follows from $B_v \preceq 2L$ (since $B_v \preceq \sum_w B_w = 2L$).

But $\|\tilde{B}_v\| = 2$ is achieved when $B_v = 2L$, which happens only if $v$ is connected to all other vertices AND the graph is a star centered at $v$. In general, $\|\tilde{B}_v\|$ can be close to 2.

**Step F: The matrix Chernoff bound with the right parameters.**

Apply the Matrix Chernoff bound to $X_v = \xi_v \tilde{B}_v / 2$ (so $X_v \preceq I$, i.e., $R = 1$):

$\sum_v X_v = \frac{1}{2}\sum_v \xi_v \tilde{B}_v$.

$\mu_{\max} = \|\mathbb{E}[\sum_v X_v]\| = \|pI\| = p = \varepsilon/4$.

We want $\|\sum_v X_v\| \leq \varepsilon$, i.e., $t = \varepsilon = 4\mu_{\max}$.

Matrix Chernoff: $\Pr[\|\sum_v X_v\| \geq t] \leq d \cdot \left(\frac{e\mu_{\max}}{t}\right)^{t/R} = (n-1) \cdot \left(\frac{e}{4}\right)^{\varepsilon}$.

Since $e/4 < 1$ ($e \approx 2.718$), $\left(\frac{e}{4}\right)^{\varepsilon} = e^{-\varepsilon(2\ln 2 - 1)} \approx e^{-0.386\varepsilon}$.

So $\Pr[\|\sum_v X_v\| \geq \varepsilon] \leq (n-1) \cdot e^{-0.386\varepsilon}$.

For this to be $< 1$, we need $0.386\varepsilon > \ln(n-1)$, i.e., $\varepsilon > \frac{\ln n}{0.386}$. **This only works for $\varepsilon = \Omega(\log n)$, which is impossible since $\varepsilon < 1$!**

So the Matrix Chernoff bound is too weak due to the dimension factor $d = n - 1$.

**Step 72: We need a fundamentally different approach.**

The matrix Chernoff bound loses a factor of $n$ (the dimension), which we cannot afford. We need an approach that avoids this dimensional factor.

**Step 73: Using the structure of Laplacians more carefully.**

The key property of Laplacians that we haven't used is that $L_S$ is the Laplacian of a **subgraph** of $G$. This means $L_S$ has a very specific structure — it's not an arbitrary PSD matrix dominated by $L$.

**Step 74: Approach via effective resistance sampling.**

In spectral graph theory, **effective resistance sampling** is used to construct spectral sparsifiers. The idea is to sample edges with probability proportional to their effective resistance.

**Spielman-Srivastava (2011):** Sample each edge $e$ independently with probability $p_e = \min(1, C \cdot R_e \cdot \log n / \varepsilon^2)$, and reweight by $1/p_e$. The resulting graph is a $(1 \pm \varepsilon)$-spectral sparsifier.

But we're sampling **vertices**, not edges, and we want a one-sided bound ($L_S \preceq \varepsilon L$), not a two-sided approximation.

**Step 75: The correct proof strategy — using the Lovász Local Lemma or a direct combinatorial argument.**

Let me reconsider the problem. We want $S$ with $|S| \geq c\varepsilon n$ and $L_S \preceq \varepsilon L$.

**Observation:** $L_S \preceq \varepsilon L$ is equivalent to: for every subset $A \subseteq V$,
$$|E(A \cap S, A^c \cap S)| \text{ (edges within } S \text{ crossing } A\text{)} \leq \varepsilon \cdot |E(A, A^c)|$$
... no, this isn't right. The quadratic form $x^\top L x = \sum_e (x_u - x_v)^2$ for general $x$, not just $\{0,1\}$-vectors.

Actually, for $x = \mathbf{1}_A$: $x^\top L x = |E(A, V \setminus A)|$ (the cut). And $x^\top L_S x = |E(A \cap S, (V \setminus A) \cap S)|$ (edges within $S$ that cross the cut $A$).

So $L_S \preceq \varepsilon L$ implies: for every $A \subseteq V$, $|E(A \cap S, (V \setminus A) \cap S)| \leq \varepsilon \cdot |E(A, V \setminus A)|$.

But $L_S \preceq \varepsilon L$ is stronger than this (it must hold for all real vectors, not just indicators).

**Step 76: Trying the approach with $k$-wise independent sampling or derandomization.**

Actually, let me reconsider the problem statement. Perhaps the answer is known in the literature.

This problem is related to the concept of **vertex sparsification** or **$\varepsilon$-light sets** in spectral graph theory. It appears to be related to the work of **Spielman and Teng** on spectral sparsification, or to the work on **low-rank approximation of graph Laplacians**.

After more thought, I believe the answer is **yes**, and the proof uses the following approach:

**Step 77: The correct proof using random partition and the structure of graph Laplacians.**

**Proof.** We prove the existence of $c = 1/4$ (or some absolute constant).

**Main Idea:** Partition $V$ randomly into $k = \lceil 4/\varepsilon \rceil$ parts. Show that at least one part is $\varepsilon$-light.

**Detailed Argument:**

Let $k = \lceil 4/\varepsilon \rceil$. Assign each vertex independently and uniformly to one of $k$ groups. Let $V_1, \ldots, V_k$ be the resulting partition.

**Claim:** $\mathbb{E}\left[\sum_{i=1}^k L_{V_i}\right] = \frac{1}{k} L$.

**Proof of Claim:** $\sum_{i=1}^k L_{V_i} = \sum_{e \in E} L_e \cdot \mathbf{1}_{\text{both endpoints in same group}} = \sum_e L_e \cdot \sum_{i=1}^k \mathbf{1}_{e \subseteq V_i}$. For each edge $e$, $\sum_i \mathbf{1}_{e \subseteq V_i} = \mathbf{1}_{\text{both endpoints same group}}$, which has probability $1/k$. So $\mathbb{E}[\sum_i L_{V_i}] = \frac{1}{k} L$. ✓

**Key Deterministic Fact:** $\sum_{i=1}^k L_{V_i} \preceq L$ (since each edge contributes to at most one $L_{V_i}$).

Now, consider the random variable $Z = \sum_{i=1}^k L_{V_i}$. We have $0 \preceq Z \preceq L$ and $\mathbb{E}[Z] = \frac{1}{k} L$.

**We want to show that with positive probability, $L_{V_i} \preceq \varepsilon L$ for some $i$ with $|V_i| \geq c\varepsilon n$.**

**Approach: Show that $\max_i \|L^{\dagger/2} L_{V_i} L^{\dagger/2}\|$ is small with positive probability.**

In the normalized space, let $\tilde{Z}_i = L^{\dagger/2} L_{V_i} L^{\dagger/2}$. Then $\sum_i \tilde{Z}_i \preceq I$ and $\mathbb{E}[\sum_i \tilde{Z}_i] = \frac{1}{k} I$.

We want $\tilde{Z}_i \preceq \varepsilon I$ for all $i$ (or at least for one $i$ with $|V_i|$ large).

**Step 78: Using the second moment method on the quadratic form.**

For a fixed unit vector $x$ (with $x \perp \mathbf{1}$):
$$x^\top \tilde{Z}_i x = \sum_{e \in E} \mathbf{1}_{e \subseteq V_i} \cdot R_e(x)$$
where $R_e(x) = (x^\top L^{\dagger/2} (\mathbf{1}_u - \mathbf{1}_v))^2$ and $\sum_e R_e(x) = \|x\|^2 = 1$.

$\mathbb{E}[x^\top \tilde{Z}_i x] = \frac{1}{k}$.

$\text{Var}[x^\top \tilde{Z}_i x] = \sum_e R_e(x)^2 \cdot \text{Var}[\mathbf{1}_{e \subseteq V_i}] + \sum_{e \neq f} R_e(x) R_f(x) \cdot \text{Cov}[\mathbf{1}_{e \subseteq V_i}, \mathbf{1}_{f \subseteq V_i}]$.

$\text{Var}[\mathbf{1}_{e \subseteq V_i}] = \frac{1}{k}(1 - \frac{1}{k}) \leq \frac{1}{k}$.

For $\text{Cov}[\mathbf{1}_{e \subseteq V_i}, \mathbf{1}_{f \subseteq V_i}]$: if $e$ and $f$ share no vertices, the indicators are independent, so covariance is 0. If they share one vertex, $\Pr[\text{both} \subseteq V_i] = 1/k^3$ (the shared vertex and two other vertices all in $V_i$), so $\text{Cov} = 1/k^3 - 1/k^4 \leq 1/k^3$. If they share two vertices (i.e., $e = f$), already counted.

So:
$$\text{Var}[x^\top \tilde{Z}_i x] \leq \frac{1}{k}\sum_e R_e(x)^2 + \frac{1}{k^3} \sum_{\substack{e \neq f \\ e \cap f \neq \emptyset}} R_e(x) R_f(x).$$

The first term: $\sum_e R_e(x)^2 \leq \max_e R_e(x) \cdot \sum_e R_e(x) \leq \max_e R_e(x)$.

The second term: $\sum_{\substack{e \neq f \\ e \cap f \neq \emptyset}} R_e(x) R_f(x) \leq \sum_v \left(\sum_{e \ni v} R_e(x)\right)^2$.

This is getting complicated. Let me try a different approach.

**Step 79: The correct and clean proof.**

I'll use the following result, which can be proved by a simple probabilistic argument:

**Lemma.** Let $G = (V, E)$ be a graph on $n$ vertices. For any $\varepsilon \in (0, 1)$, there exists $S \subseteq V$ with $|S| \geq \varepsilon n / 4$ such that every vertex $v \in S$ has at most $\varepsilon \cdot d(v) / 2$ neighbors in $S$, where $d(v)$ is the degree of $v$ in $G$.

**Proof of Lemma:** Include each vertex in $S$ independently with probability $p = \varepsilon/2$. For each vertex $v$, the expected number of neighbors in $S$ is $p \cdot d(v) = \varepsilon d(v)/2$. By Markov's inequality, $\Pr[|\{u \in S : u \sim v\}| > \varepsilon d(v)] \leq \frac{\varepsilon d(v)/2}{\varepsilon d(v)} = 1/2$.

Wait, we want the condition for vertices IN $S$. Let $T = \{v \in S : |\{u \in S : u \sim v\}| > \varepsilon d(v)\}$ be the "bad" vertices. Remove all bad vertices: $S' = S \setminus T$.

$\mathbb{E}[|T|] \leq \sum_v p \cdot \Pr[|\{u \in S : u \sim v\}| > \varepsilon d(v) \mid v \in S]$.

Given $v \in S$, the number of neighbors of $v$ in $S$ is $\text{Bin}(d(v), p)$ with mean $pd(v) = \varepsilon d(v)/2$. We want $\Pr[\text{Bin}(d(v), p) > \varepsilon d(v)]$. Since $\varepsilon d(v) = 2 \cdot pd(v)$, this is $\Pr[\text{Bin} > 2 \cdot \text{mean}]$. By Markov, this is $\leq 1/2$.

So $\mathbb{E}[|T|] \leq \frac{1}{2} \sum_v p = pn/2 = \varepsilon n/4$.

$\mathbb{E}[|S'|] = \mathbb{E}[|S|] - \mathbb{E}[|T|] \geq pn - pn/2 = pn/2 = \varepsilon n/4$.

So there exists $S'$ with $|S'| \geq \varepsilon n/4$ where every $v \in S'$ has at most $\varepsilon d(v)$ neighbors in $S'$. ✓

**Now, does this condition imply $L_{S'} \preceq \varepsilon L$?**

Not directly. The condition is a **pointwise** degree condition, while $L_{S'} \preceq \varepsilon L$ is a **spectral** condition. Let's check.

For $v \in S'$, let $d_{S'}(v) = |\{u \in S' : u \sim v\}| \leq \varepsilon d(v)$.

$L_{S'} = D_{