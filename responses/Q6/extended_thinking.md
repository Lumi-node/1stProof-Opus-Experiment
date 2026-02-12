# Q6 - Extended Thinking

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T21:58:49.524278+00:00
**Temperature:** 1
**Thinking Effort:** max
**Response Hash:** `01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`

---

## Internal Thinking

<details>
<summary>Click to expand thinking process</summary>

Let me carefully analyze this problem.

We have a graph $G = (V, E)$ with Laplacian $L$. For a subset $S \subseteq V$, we define $G_S = (V, E(S, S))$ as the graph on the same vertex set $V$ but only keeping edges that have both endpoints in $S$. The Laplacian of $G_S$ is $L_S$.

A set $S$ is $\epsilon$-light if $\epsilon L - L_S \succeq 0$ (positive semidefinite).

The question asks: Does there exist a constant $c > 0$ such that for every graph $G$ and every $\epsilon \in (0, 1)$, there exists an $\epsilon$-light subset $S \subseteq V$ with $|S| \geq c \cdot \epsilon \cdot |V|$?


Now I'm working through the quadratic form characterization of the Laplacian. For any vector $x$, the quadratic form $x^T L x$ equals the sum of squared differences across all edges, and similarly $x^T L_S x$ captures this only for edges within $S$.

A subset $S$ is $\epsilon$-light when the induced edges contribute at most an $\epsilon$ fraction of the total quadratic form. To analyze this probabilistically, I'm considering a random subset where each vertex is included independently with probability $p$, so edges appear in the induced subgraph with probability $p^2$. Now I'm computing the expected Laplacian contribution from this random sampling.

If $p^2 \leq \epsilon$, then in expectation the induced Laplacian is bounded by $\epsilon L$. But I need a deterministic guarantee, not just an expectation—I need to show that with positive probability, a random set actually satisfies the $\epsilon$-light condition. The issue is that setting $p = \sqrt{\epsilon}$ gives an expected subset size of roughly $\sqrt{\epsilon} \cdot |V|$, which is actually larger than the $c \cdot \epsilon \cdot |V|$ bound we're aiming for.

Let me approach this more carefully. When I select vertices independently with probability $p$, the expected subset size is $p|V|$, and for the PSD constraint I need $\epsilon L - L_S \succeq 0$ where $L_S$ is the Laplacian restricted to edges within $S$. The key insight is that each edge contributes to $L_S$ only if both endpoints are selected, which happens with probability $p^2$.

Now I'm realizing the indicator variables across edges are correlated, making this probabilistic argument difficult. Let me shift to thinking about spectral sparsification techniques, particularly the approach developed by Batson, Spielman, and Srivastava, which might give me a deterministic or semi-deterministic way to construct $S$.

Actually, rereading the problem—I need to select vertices, not edges. This connects to graph partitioning and spectral methods. Let me work through a random vertex selection more carefully: if I pick each vertex independently with probability $p$, then the expected subset size is $p|V|$ and the probability both endpoints of an edge are selected is $p^2$. The key is analyzing how the Laplacian changes under this random selection.

For the difference $\epsilon L - L_S$, I can express it as a sum over edges weighted by indicator variables. In expectation, this gives $(\epsilon - p^2)L$, which is positive semidefinite when $p^2 < \epsilon$. The challenge is ensuring the actual realization stays PSD, which suggests using matrix concentration inequalities like the matrix Chernoff bound. If I set $p = \sqrt{\epsilon}/2$, then $p^2 = \epsilon/4$, making the expected difference $\frac{3\epsilon}{4}L$—a comfortable margin for concentration.

Now I'm trying to show that $L_S \preceq \epsilon L$ with high probability by analyzing the quadratic form for any fixed vector. Each term $(x_i - x_j)^2$ gets multiplied by a Bernoulli indicator, so the expectation is $p^2 x^T L x$. The difficulty is handling the dependence across all vectors simultaneously.

I'm reconsidering the matrix concentration approach using the decomposition $L_S = \sum_{(i,j) \in E} X_{ij} (e_i - e_j)(e_i - e_j)^T$, but the indicators $X_{ij}$ aren't independent since edges sharing a vertex are correlated. Let me try a different angle by expressing each edge indicator as a product of vertex indicators: if $Y_v = \mathbf{1}_{v \in S}$ for each vertex, then $X_{ij} = Y_i Y_j$, which gives me a cleaner structure to work with.

For any unit vector $x$, I can write $x^T L_S x = \sum_{(i,j) \in E} Y_i Y_j (x_i - x_j)^2$, but bounding the individual terms is tricky since the squared differences can be as large as 4 when both coordinates are at their extremes. Maybe I should explore a combinatorial approach instead, like the Lovász Local Lemma.

Actually, stepping back—this problem likely has a positive answer with some universal constant $c$, possibly related to work by Lee and Gharan or Marcus, Spielman, and Srivastava. Let me try a random sampling argument where I include each vertex independently with probability $p$ and analyze when we get both $|S| \geq cp|V|$ and $L_S \preceq \epsilon L$ simultaneously.

If I set $p = c'\epsilon$ for some constant $c' < 1$, the expected size works out to $c'\epsilon|V|$ and the expected Laplacian satisfies $\mathbb{E}[L_S] \preceq \epsilon L$. The challenge is converting this from expectation to a deterministic guarantee, so I should try a concentration argument instead.

For the random matrix approach, I can express $L_S$ as a sum over edges with Bernoulli-weighted terms, but the issue is that edges sharing vertices introduce dependencies that make standard concentration bounds tricky. Let me shift perspective and think about this through the lens of eigenvalues—specifically, I want $\epsilon L - L_S \succeq 0$, which translates to bounding the largest eigenvalue of the normalized difference.

Since both $L$ and $L_S$ have the all-ones vector in their null space, I should work in the orthogonal complement and use the pseudoinverse. But this is getting messy with the matrix algebra. Let me try something more direct instead: partition the vertices randomly into $k = \lceil 1/\epsilon \rceil$ groups and analyze the expected behavior of the Laplacian restricted to these groups.

For a random partition, an edge stays within a group with probability $1/k^2$, so the expected Laplacian for each group scales as $1/k^2$ times the original. But edges only get covered with probability $1/k$ across all groups, which doesn't seem to lead anywhere useful. Let me go back to the random sampling approach and try setting $p = c_0 \epsilon$ for some small constant.

With this sampling probability, I'm getting an expected sample size of $c_0 \epsilon |V|$. The expected Laplacian of the sampled set is $p^2 L = c_0^2 \epsilon^2 L$, which leaves a gap of $\epsilon(1 - c_0^2 \epsilon) L$ between the target $\epsilon L$ and what I'm achieving—roughly $\epsilon(1 - c_0^2) L$ when $\epsilon$ is small.

Now I need to show the sampled Laplacian doesn't deviate too far from its expectation. I'm trying to bound the probability that $x^T L_S x$ exceeds $\epsilon \cdot x^T L x$ for any fixed vector $x$. Rewriting this as a sum over edges with indicator variables $Y_i Y_j$ and edge weights $w_{ij} = (x_i - x_j)^2$, the expectation becomes $p^2$ times the sum of these weights.

The variance calculation gets complicated when I try to expand the covariance terms, so let me shift to a different strategy: I'll condition on which vertices get marked first, then verify the PSD condition holds for the resulting subgraph.

For the quadratic form to stay non-negative across all vectors, I need $L_S \preceq \epsilon L$. Now I'm exploring what happens with specific graph structures—starting with the complete graph where the Laplacian has a known eigenvalue structure.

For $K_n$, the largest eigenvalue of $L_S$ is at most $k$ when $S$ has $k$ vertices, so the constraint becomes $|S| \leq \epsilon n$. This means the complete graph achieves the optimal bound where the maximum light set size scales linearly with $\epsilon |V|$.

Let me verify this more carefully though. On the orthogonal complement of the all-ones vector, $L = nI$ for the complete graph, and $L_S$ has its largest eigenvalue determined by the structure of the induced subgraph on $S$. Let me work through the eigenvalues of this Laplacian matrix for the complete graph on $S$. I can express $L_S$ as $|S| \cdot P_S - J_S$ where $P_S$ projects onto the vertices in $S$ and $J_S$ is the all-ones matrix restricted to $S$. Since $J_S = \mathbf{1}_S \mathbf{1}_S^T$, I need to find how these operators act on different vectors to determine the spectrum. Looking at the eigenvalue structure, the subspace orthogonal to the all-ones vector has eigenvalue $\epsilon n$, while on the subspace spanned by $S$ I need to check the positive semidefiniteness condition. For a unit vector supported on $S$ that sums to zero, the Laplacian gives eigenvalue $|S|$ versus $n$ from the scaled identity, so I need $|S| \leq \epsilon n$. But I also need to verify this holds for mixed vectors combining the all-ones direction with components in $S$. Now I'm testing a specific vector $x = e_i - e_j$ where $i$ is in $S$ and $j$ is outside it, computing the quadratic forms to derive constraints on the size of $S$ relative to $n$.

For the complete graph, I've established that the maximum $\epsilon$-light set has size exactly $\epsilon n$, which gives us the constant $c = 1$. Now I'm shifting focus to analyze how this bound behaves on other graph structures, starting with the star graph where the Laplacian has a specific eigenvalue distribution.

When the subset $S$ excludes the center vertex, the induced subgraph has no edges, making the Laplacian zero and trivially satisfying the $\epsilon$-light condition for any $\epsilon > 0$—this allows us to include up to $n-1$ vertices, far exceeding the $c\epsilon n$ bound. But if $S$ includes the center along with some leaves, I need to recalculate the Laplacian spectrum of this induced star subgraph to determine the tightness of the bound. $\leq \epsilon$, so $\epsilon \geq 1$.

Now I'm checking the constraints by testing specific vectors. For the center vertex, I need $k - 1 \leq \epsilon(n-1)$, which gives me an upper bound on $k$. For the leaf vertices in $S$, the constraint is automatically satisfied when $\epsilon \geq 1$.

But wait—I'm working with $\epsilon \in (0,1)$, so this creates a contradiction. Any subset $S$ that includes both the center and at least one leaf cannot be $\epsilon$-light for $\epsilon < 1$. Let me reconsider what the condition $\epsilon L - L_S \succeq 0$ actually means here.

For this to hold as a positive semidefinite matrix, I need $x^T(\epsilon L - L_S)x \geq 0$ for every vector $x$. Testing with $x = e_i$ for a leaf $i$ in $S$ gives me $\epsilon - 1 < 0$, confirming that having both the center and any leaf in $S$ violates the condition.

So $S$ must consist only of leaves—in that case $L_S = 0$, making $\epsilon L - L_S = \epsilon L$ positive semidefinite, which means any leaf-only subset is $\epsilon$-light.

Since we can include up to $n-1$ leaves and this scales with $\epsilon n$ for large enough $n$, the star graph turns out to be quite favorable for this problem.

Now looking at the path graph $P_n$ with vertices $v_1 - v_2 - \cdots - v_n$, where $L$ is the standard tridiagonal matrix. If I take every other vertex as $S = \{v_1, v_3, v_5, \ldots\}$, then no two vertices in $S$ are adjacent, so $G_S$ has no edges and $L_S = 0$.

This means any independent set automatically makes $S$ trivially $\epsilon$-light, and by Turán-type results, every graph has an independent set of size at least $n / (\Delta + 1)$ where $\Delta$ is the maximum degree. However, this bound can be quite weak for dense graphs like $K_n$, where independent sets have size only 1, yet we've already shown that $K_n$ admits $\epsilon$-light sets of size $\epsilon n$ that aren't independent sets.

Now I need to understand what the $\epsilon$-lightness condition actually constrains. The condition $\epsilon L - L_S \succeq 0$ translates to saying that the quadratic form on edges within $S$ is bounded by $\epsilon$ times the total quadratic form. Let me work through what this means concretely by testing specific vectors.

If I set $x = e_i - e_j$ for an edge $(i,j)$ in $S$, the quadratic form gives me 4 for that edge itself, plus 1 for each edge incident to either $i$ or $j$ (but not both), which accounts for the degree contributions. So the total is $d_i + d_j + 2$ where $d_i$ and $d_j$ are the degrees within $S$. Now I'm computing the quadratic form by checking each edge type: the edge between $i$ and $j$ contributes 4, edges incident to $i$ (excluding $j$) contribute 1 each, and edges incident to $j$ (excluding $i$) contribute 1 each, giving me $4 + (d_i - 1) + (d_j - 1)$.

For the induced subgraph, I'm applying the same logic but using only edges within $S$, so the degrees become $d_i^S$ and $d_j^S$, and the condition I need to check is whether $d_i^S + d_j^S + 2$ stays within the threshold $\epsilon$.

Rearranging this constraint, I get $d_i^S + d_j^S \leq \epsilon(d_i + d_j) + 2(\epsilon - 1)$, which simplifies to something less than $\epsilon(d_i + d_j)$ since $\epsilon < 1$. But this is just a necessary condition for one specific type of vector—I'd need to verify it holds across all possible vectors to be rigorous.

Let me step back and think about whether a constant $c$ actually exists for this problem, since that's what I'm really trying to determine.

For complete graphs $K_n$, I've already established that the maximum $\epsilon$-light set has size $\epsilon n$, which means $c = 1$ is achievable there. The question becomes whether I can guarantee an $\epsilon$-light set of size $\Omega(\epsilon n)$ for arbitrary graphs. Let me test this with a specific structure—a disjoint union of cliques, where the Laplacian decomposes into independent blocks corresponding to each clique component.

Since the condition $\epsilon L - L_S \succeq 0$ must hold block-by-block, each clique component can contribute at most $\epsilon k$ vertices to $S$. This means the total size is bounded by $\epsilon n$, and I can achieve exactly this bound by selecting $\epsilon k$ vertices from each component. So again, $c = 1$.

Now let me consider what happens with a $d$-regular graph, where the Laplacian takes the form $L = dI - A$.

For the regular case, the condition $L_S \preceq \epsilon L$ becomes more intricate. Let me shift to a cleaner framework using the edge-vertex incidence matrix $B$, where $L = B^T B$. The restricted Laplacian $L_S$ corresponds to edges with both endpoints in $S$, so $L_S = B_S^T B_S$. The condition $\epsilon L - L_S \succeq 0$ then becomes a question about when $\epsilon B^T B - B_S^T B_S$ is positive semidefinite.

This is equivalent to requiring $\|B_S x\|^2 \leq \epsilon \|Bx\|^2$ for all vectors $x$. Since $B_S$ is formed by zeroing out rows of $B$ corresponding to edges outside $E(S,S)$, I can express this as $B_S = D_S B$ where $D_S$ is a diagonal matrix selecting only the internal edges.

The condition becomes $B^T(\epsilon I - D_S)B \succeq 0$. Since $D_S$ has diagonal entries of 0 or 1, the matrix $\epsilon I - D_S$ has entries $\epsilon - 1$ for internal edges and $\epsilon$ for external edges—so when $\epsilon < 1$, the internal edge entries become negative.

However, $B^T(\epsilon I - D_S)B$ can still be positive semidefinite due to $B$'s kernel. Rewriting this as $\epsilon L - L_S$, I need to check when this is PSD: for all vectors $x$, the energy concentrated on internal edges must not exceed $\epsilon$ times the total energy. The constraint is essentially bounding how much of $x$'s energy can be localized within the subset $S$.

Now I'm exploring a random sampling approach where each vertex joins $S$ independently with probability proportional to $\epsilon$. This gives an expected subset size of $O(\epsilon n)$, and for any fixed edge, the probability both endpoints land in $S$ scales as $\epsilon^2$. I'm computing the expected Laplacian energy on internal edges to see if this sampling strategy satisfies the PSD condition.

Now I need to analyze the variance of the Laplacian energy by looking at how indicator variables for edges covary. For pairs of edges that share a vertex, the covariance structure depends on whether their endpoints overlap, which affects the joint probability they're both internal to $S$. The variance formula is getting complicated with all the edge interactions, so let me shift to a matrix concentration approach instead. I'll represent the Laplacian as a sum of rank-one matrices weighted by indicator variables for whether each edge is in the sampled subgraph.

The issue is that these indicators aren't independent since they depend on the same vertex samples, so standard matrix Chernoff bounds won't apply directly. Let me try conditioning on the vertex samples instead—for each edge, it's included if and only if both endpoints are sampled, so I can decompose the Laplacian by conditioning on one endpoint at a time. $ and look at the conditional contribution?

$L_S = \sum_{j \in V} Y_j \sum_{i \sim j, i < j} Y_i (e_i - e_j)(e_i - e_j)^T$

Wait, each edge is counted once. Let me orient edges arbitrarily, say from lower to higher index.

$L_S = \sum_{(i,j) \in \vec{E}} Y_i Y_j (e_i - e_j)(e_i - e_j)^T$

This is a sum of products of independent random variables, which is a kind of quadratic chaos.

**Another approach: using the method of conditional expectations or pessimistic estimators.**

Actually, maybe I should think about this more carefully. The question is asking whether there EXISTS a constant $c > 0$. So maybe the answer is yes with $c$ being some specific (possibly small) constant.

Let me try a probabilistic argument more carefully. I'll sample each vertex in $S$ independently with probability $p = \alpha \epsilon$ and use a union bound over an $\epsilon$-net. For a fixed unit vector $x$, the expected value of $x^T L_S x$ is $p^2 x^T L x = \alpha^2 \epsilon^2 x^T L x$, and I want to show that $x^T L_S x \leq \epsilon \cdot x^T L x$ with positive probability.

The issue is that the ratio $t = \frac{1}{\alpha^2 \epsilon}$ becomes large when $\alpha \epsilon$ is small, and I can't directly apply standard concentration inequalities due to dependencies. Let me instead consider each edge separately—each edge $(i,j)$ appears in $E(S,S)$ with probability $p^2$, contributing a rank-1 matrix to $L_S$.

If the edge indicators were independent, I could use matrix Chernoff, but they're not. So let me try a different angle: instead of bounding $L_S$ directly, I'll reduce this to checking the condition $v_k^T L_S v_k \leq \epsilon \lambda_k$ for eigenvectors of $L$. Though actually, since $L_S$ and $L$ don't share eigenvectors in general, I need to work with the transformed problem $(L^{+/2}) L_S (L^{+/2}) \preceq \epsilon I$ on the range of $L$.

Setting $\tilde{L}_S = L^{+/2} L_S L^{+/2}$, I need $\lambda_{\max}(\tilde{L}_S) \leq \epsilon$. The expectation is $\mathbb{E}[\tilde{L}_S] = p^2 \Pi$ where $\Pi$ projects onto the range of $L$, but bounding the maximum eigenvalue in expectation isn't straightforward. Let me reconsider this through the lens of expanders and spectral gaps instead.

The condition $L_S \preceq \epsilon L$ means the subgraph $G_S$ is spectrally dominated by $\epsilon$ times the original graph. For a $d$-regular graph where $L = dI - A$, if the induced subgraph on $S$ has $m$ edges, then $L_S$ has trace $2m$. I need $L_S$ to have small eigenvalues relative to $L$, and I think the answer is actually yes—there should be a strategy to prove this works.

Let me try random sampling with probability $p = c\epsilon$ and analyze the concentration. Actually, wait—I should reconsider this more carefully. The problem asks for a subset $S$ with $|S| \geq c\epsilon|V|$ and $L_S \preceq \epsilon L$. 

A different angle: if I properly color $G$ with $\chi(G)$ colors, each color class is independent, so any single color class gives $L_S = 0 \preceq \epsilon L$ and $|S| \geq n/\chi(G)$. For this to satisfy the size requirement, I'd need $n/\chi(G) \geq c\epsilon n$, which means $\chi(G) \leq 1/(c\epsilon)$.

But the chromatic number can be as large as $n$ itself, so this approach fails in general.

Let me try randomized rounding instead: sample each vertex independently with probability $p = c_0\epsilon$ for some small constant $c_0$. The expected size is $\mathbb{E}[|S|] = c_0\epsilon n$, and by Chernoff bounds, the probability that $|S|$ falls below half its expectation is exponentially small in $\epsilon n$.

Now I need to bound the probability that $L_S \not\preceq \epsilon L$. I'll define $R = L^{+/2} L_S L^{+/2}$ restricted to the range of $L$, and I need $\lambda_{\max}(R) \leq \epsilon$. The expectation is $\mathbb{E}[R] = p^2 \Pi = c_0^2\epsilon^2\Pi$, so the expected maximum eigenvalue is roughly $c_0^2\epsilon^2$ plus some fluctuation term. To control the fluctuation, I can apply a matrix version of Hanson-Wright inequality to bound the concentration of the quadratic form $R = \sum_{(i,j) \in E} Y_i Y_j L$.

I'm decomposing this as a sum of rank-one matrices where each term involves the vectors $\tilde{b}_{ij} = L^{+/2}(e_i - e_j)$, and the squared norm of these vectors equals the effective resistance $R_{\text{eff}}(i,j)$ between vertices $i$ and $j$. The key observation is that the sum of effective resistances over all edges in any graph is bounded. I'm decomposing the matrix $R$ by separating out the expectation: $p^2 \Pi$ where $\Pi$ is the projection onto the range of the Laplacian, plus a centered term involving the deviations $(Y_i Y_j - p^2)$. This lets me bound $\lambda_{\max}(R)$ by the spectral norm of the centered sum.

Since $p = c_0 \epsilon$ and I can choose $c_0 \leq 1/\sqrt{2}$ to make $p^2 \leq \epsilon/2$, I need the fluctuation term to stay bounded by $\epsilon/2$ as well. Now I'm working on bounding this fluctuation...

Let me center the random variables by defining $Z_i = Y_i - p$. Then I can rewrite $Y_i Y_j - p^2$ in terms of these centered variables: it becomes $Z_i Z_j + p Z_i + p Z_j$. This decomposition will help me analyze the sum over all edges more carefully.

The key insight is that the sum splits into two parts: a quadratic term involving products of centered variables, and a linear term that's proportional to $p$ times the sum of centered variables weighted by edge contributions. For the linear part, I can reorganize it by vertex, so each $Z_v$ gets multiplied by $M_v = \sum_{e \ni v} \tilde{b}_e \tilde{b}_e^T$, the sum of outer products over edges incident to $v$. Since the $Z_v$'s are independent, mean-zero, and bounded, this structure will be useful for concentration arguments.

Now I'm applying the matrix Bernstein inequality to bound the norm of this sum. The bound depends on the operator norm of the largest $M_v$ and the spectral norm of the sum of squared terms, which I can bound using the fact that the $Z_v$'s have variance $p(1-p)$.

To make this work, I need to bound $\max_v \|M_v\|_{\text{op}}$ and $\|\sum_v M_v^2\|_{\text{op}}$. Since $M_v$ is a sum of outer products $\tilde{b}_{vj} \tilde{b}_{vj}^T$ over the neighbors of $v$, its norm is at most the sum of the squared norms of these vectors, which equals the effective resistances and is bounded by the degree $d_v$. But this could be as large as $n-1$, making $K$ potentially very large.

Looking at the trace and summing over vertices, I'm getting bounds that depend on the graph structure rather than universal constants. This suggests the approach might not work, or maybe the answer is actually "No" with a counterexample. Let me think about whether $K_n$ with $\epsilon = 1/n$ could serve as a counterexample, though for complete graphs with fixed $\epsilon$ we already showed $|S| \leq \epsilon n$ is achievable.

What if I try a union of a clique and isolated vertices instead? Taking $K_k$ plus $n - k$ isolated vertices where $k = n/2$, the Laplacian becomes block diagonal, but then it's not positive definite on the whole space, which creates issues with the analysis.

Actually, the condition $\epsilon L - L_S \succeq 0$ is still well-defined. If $S$ only includes vertices from the clique part, then $G_S$ is just a complete graph on those vertices, and I need $|S| \leq \epsilon k$ by the same reasoning as before. But if $S$ includes isolated vertices, they don't contribute any edges to $G_S$, so the constraint only applies to $|S \cap V(K_k)| \leq \epsilon k$, meaning the total size of $S$ can be larger.

But this approach isn't working—I can make $|S|$ as large as $n/2$ by taking all the isolated vertices, which is way bigger than $c\epsilon n$. Let me try a different graph structure instead. What if I use a complete bipartite graph $K_{n/2, n/2}$ with two equal parts? I need to work out what the Laplacian looks like for this graph.

For $K_{n/2, n/2}$, every vertex has degree $n/2$, so the Laplacian is $L = \frac{n}{2}I - A$ where $A$ is the adjacency matrix. Now I'm computing the eigenvalues: the all-ones vector gives eigenvalue 0, vectors that are constant on each part but orthogonal to all-ones give eigenvalue $n$, and vectors that sum to zero within one part give eigenvalue $n/2$.

More precisely, the adjacency matrix has eigenvalues $n/2$, $-n/2$, and $0$ (with multiplicity $n-2$), so the Laplacian has eigenvalues $0$, $n/2$ (multiplicity $n-2$), and $n$ (multiplicity 1).

Since the graph is bipartite, any subset $S$ contained entirely in one part has no edges, making it $\epsilon$-light with $L_S = 0$. But if $S$ spans both parts with $a$ vertices from $A$ and $b$ from $B$, then the induced subgraph becomes a complete bipartite graph $K_{a,b}$.

For this bipartite structure, the Laplacian eigenvalues depend on the multiplicities: there's a zero eigenvalue from vertices outside $S$, and I need to carefully work out the spectrum in the full $n$-dimensional space accounting for the degree structure where each vertex in one part connects to all vertices in the other part. $n - a - b + 1$), $a$ (mult $b - 1$), $b$ (mult $a - 1$), and $a + b$ (mult 1).

Now I need to check whether $L_S \preceq \epsilon L$ holds by examining each eigenspace. The tricky part is that $L_S$ and $L$ don't generally share the same eigenspaces, though there's some overlap due to the structure here. Let me focus on the vectors supported on $A \cap S$ that sum to zero—these have eigenvalue $b$ under $L_S$.

For those vectors, $L$ has eigenvalue $n/2$, so I need $b \leq \epsilon n/2$. Similarly, vectors supported on $B \cap S$ summing to zero have eigenvalue $a$ under $L_S$ and eigenvalue $n/2$ under $L$, giving me the constraint $a \leq \epsilon n/2$. Vectors on $A \setminus S$ are fine since they have eigenvalue 0. But I should also check mixed vectors—specifically, combinations of the form $\alpha \mathbf{1}_{S \cap A} + \beta \mathbf{1}_{S \cap B}$ that are orthogonal to the all-ones vector.

For such a vector with the orthogonality constraint $\alpha a + \beta b = 0$, I can express $\beta = -\alpha a/b$ and compute $x^T L_S x$ by summing over edges within $S$. The calculation gives me $\frac{a(a+b)^2}{b} \alpha^2$, which I need to relate to the norm of $x$.

Now I'm computing $x^T L x$ over all edges in the full graph, accounting for edges between $A$ and $B$. The vertices in $A \cap S$ contribute $\alpha$, those in $A \setminus S$ contribute 0, and similarly for $B$. Most edges between the two parts come from $A \cap S$ to $B \cap S$ (contributing $ab(\alpha - \beta)^2$), but I also need to account for edges from $A \cap S$ to vertices in $B$ outside $S$. The algebra is getting complicated, so let me simplify by considering the symmetric case where $a = b = s$. With the constraint that $\alpha s + \beta s = 0$, I have $\beta = -\alpha$, which gives me $x^T L_S x = 4s^2 \alpha^2$. Now I'm computing the full quadratic form...

After expanding and collecting terms, I get $x^T L x = \alpha^2 s(n + 2s)$, so the ratio simplifies to $\frac{4s}{n + 2s}$. For this to satisfy the bound $\leq \epsilon$, I need $s \leq \frac{\epsilon n}{4 - 2\epsilon}$.

Now checking the other eigenspaces: vectors in $S \cap A$ that sum to zero give a tighter constraint of $s \leq \frac{\epsilon n}{4}$, which is the binding one. This means with $a = b = s = \frac{\epsilon n}{4}$, I get $|S| = \frac{\epsilon n}{2}$, so $c = \frac{1}{2}$ for the complete bipartite graph.

Now I'm thinking about what makes graphs hard for this problem. The intuition is that structural properties forcing vertices in $S$ to be tightly connected would make $L_S$ large. Let me consider $d$-regular expander graphs, where the spectral gap guarantees $\lambda_2 \geq cd$ and every subset has many outgoing edges. For such graphs, the number of edges within a $k$-vertex subset scales roughly as $\frac{dk^2}{2n}$, and I'm looking at the trace of $L_S$ to understand the constraint.

For a $d$-regular graph, the Laplacian $L = dI - A$ has spectral norm at most $2d$. The condition $L_S \preceq \epsilon L$ translates to a constraint on the normalized Laplacian, and I'm working through how the spectral properties of the full graph bound the behavior of the restricted Laplacian.

Now I'm examining whether requiring $x^T L_S x \leq \epsilon x^T L x$ for all vectors orthogonal to the all-ones vector is the right approach, since this condition seems overly restrictive compared to what's actually needed.

Let me step back and think about this differently—maybe I should look at spectral sparsification techniques like Spielman-Srivastava, though here I'm dealing with vertex sampling rather than edge sampling. I'll try a cleaner probabilistic argument: if I sample each vertex independently with probability $p = \epsilon/2$, I can bound the expected size of $S$ and analyze how well the induced subgraph approximates the original Laplacian.

The key is showing that $\epsilon L - L_S$ is positive semidefinite. When I expand this difference, edges within the sample contribute negatively (coefficient $\epsilon - 1$) while edges leaving the sample contribute positively (coefficient $\epsilon$). For any unit vector $x$, I need to bound the quadratic form and show it stays non-negative. I'm defining indicator variables for each edge based on the squared differences, then computing the expected value of the sum—which comes out to $\frac{\epsilon^2}{4}$ times the Laplacian quadratic form. Since this is only a quarter of the threshold we need, there's substantial slack, but I need to check whether the random fluctuations could push us over the limit.

Now I'm analyzing the variance by looking at covariances between pairs of edge indicators. Disjoint edges contribute nothing since they're independent, but edges sharing a vertex create dependence—the covariance there is $p^3(1-p)$. For a single edge, the variance is $p^2(1-p)$.

Putting this together, the total variance splits into a sum over individual edges weighted by $f_e^2$, plus a sum over pairs of edges that share a vertex. I can bound this using the fact that edges sharing a vertex cluster around common vertices, giving me a bound in terms of $p^2$ times the sum of squared weights, plus $p^3$ times a sum over vertices of the squared sum of weights incident to each vertex.

This is getting messy though—let me try decoupling the product $Y_i Y_j$ by writing it as $Y_i$ times the centered version of $Y_j$ plus a constant term, which might give me better control over the variance. I'm rewriting the sum by substituting the centered variables, which gives me three terms: a constant term involving $p^2$, a linear term in $Z_v$ weighted by the degree-like function $g_v(x)$, and a quadratic term in the centered variables.

Now I'm analyzing the linear term using concentration inequalities—since the $Z_v$ are bounded mean-zero random variables, I can apply Hoeffding's inequality to bound the probability that this term deviates significantly from zero, with the bound depending on the ratio of the variance to the squared Laplacian quadratic form.

For the quadratic term involving products of edge indicators, this is trickier since the expectation depends on whether edges share vertices, and I need to handle the correlation structure carefully. For edges sharing one vertex, I need to check whether the expectation vanishes. If $e = (v, a)$ and $e' = (v, b)$ with $a \neq b$, then $\mathbb{E}[Z_v^2 Z_a Z_b] = 0$ since $Z_a$ and $Z_b$ are independent with mean zero. Let me also consider the case where the edges share both endpoints. Now I'm checking the cases where edges share a vertex—when two edges meet at a common point, the expectation becomes zero due to independence. For the same edge or edges that are just different orientations of each other, I get the same variance contribution. So the total variance simplifies to $p^2(1-p)^2$ times the sum of squared coefficients.

Using Chebyshev's inequality gives me a concentration bound, but the issue is this only works for a fixed configuration—I need a uniform bound across all possible $x$ values. Let me shift to thinking about this as a matrix problem instead, where I need to show that the compressed Laplacian is spectrally close to the original one.

The key is expressing the normalized compressed Laplacian as a sum of rank-one matrices weighted by random variables, where each term involves the effective resistance of an edge. The expectation of this matrix is proportional to the projection onto the range of $L$, with spectral norm $p^2$. Now I need to use concentration inequalities to show that with positive probability, the maximum eigenvalue stays below $\epsilon$, which requires carefully decomposing the matrix and controlling the tail behavior.

I'm reconsidering the approach—maybe instead of analyzing the full matrix directly, I should use a greedy algorithm that builds up the set $S$ vertex by vertex, maintaining the condition that $\epsilon L - L_S$ remains positive semidefinite at each step.

Actually, that won't work because adding vertices to $S$ only increases $L_S$ in the PSD order, making it harder to satisfy the constraint. So let me flip the strategy: start with all vertices and remove them one by one until the condition holds, trying to minimize how many I remove.

When I remove a vertex $v$, the Laplacian decreases by the sum of rank-one matrices corresponding to edges incident to $v$. A greedy approach would be to repeatedly remove whichever vertex causes the smallest decrease in the maximum eigenvalue of $L_S$.

Let me shift to thinking about effective resistances instead. For any edge, the effective resistance captures how much current flows through it relative to the total, and these resistances sum to $n-1$ across all edges in a connected graph. Each individual effective resistance is bounded by 1 for unit-weight edges.

Now I'm examining how the projection onto the range of $L$ decomposes into edge contributions, and specifically looking at which edges contribute most to the maximum eigenvalue when restricted to the subgraph $S$. So the constraint becomes that for any unit vector orthogonal to the all-ones vector, the sum of squared projections onto the sampled edges must be at most $\epsilon$ times the total sum across all edges—essentially a spectral way of bounding edge density within $S$. Now I'm thinking about how to adapt effective resistance sampling from the edge-sparsification setting to vertex selection, which suggests defining a leverage score for each vertex based on its effective resistances to its neighbors. So the expected trace works out to $p^2(n-1)$, and since the largest eigenvalue is bounded by the trace, I can use this to constrain the sampling probability. Setting the bound to $\epsilon$ gives me $p \leq \sqrt{\epsilon/(n-1)}$, which means the sample size scales as $\sqrt{\epsilon n}$.

But that's not strong enough—I need $\Omega(\epsilon n)$ scaling, so the trace bound is too loose. Let me reconsider the structure more carefully. The matrix I'm analyzing is a sum of rank-one terms from the sampled edges, where each term has operator norm at most 1 since the effective resistances are bounded. This suggests I should look at how these terms combine rather than just bounding them individually.

For each vertex in the sampled set, the edges incident to it contribute a matrix whose operator norm I can bound by examining the structure of the effective resistance terms more carefully.

Now I'm working through how to count the contribution of edges properly—each edge between sampled vertices should be attributed to one endpoint to avoid double-counting, and I'm expressing the overall matrix in terms of these individual edge contributions weighted by the effective resistance. I'm working through the double-counting issue with edges in the subgraph—each edge in $E(S,S)$ appears once on the left side but gets counted twice on the right side since both endpoints contribute to $\tilde{M}_v$, so I need to account for that factor of 2 in the inequality. 's counted twice (once for $v = i$, once for $v = j$). But $\tilde{M}_v$ includes ALL edges incident to $v$, not just those in $E(S,S)$.

So $\sum_{v \in S} \tilde{M}_v \succeq 2 L^{+/2} L_S L^{+/2}$.

And $\sum_{v \in S} \tilde{M}_v \preceq \sum_{v \in V} \tilde{M}_v = 2 \Pi$ (since each edge is counted twice).

This doesn't directly help. But it suggests that if $|S|$ is small compared to $|V|$, and the $\tilde{M}_v$'s are "small" on average, then $L^{+/2} L_S L^{+/2}$ should be small.

I can bound the largest eigenvalue of $L^{+/2} L_S L^{+/2}$ by half the largest eigenvalue of $\sum_{v \in S} \tilde{M}_v$, which is at most half the sum of the operator norms $\tau_v$ across vertices in $S$. So I need $\sum_{v \in S} \tau_v \leq 2\epsilon$ for the eigenvalue to stay below $\epsilon$.

Since the total sum $\sum_{v \in V} \tau_v = 2(n-1)$ and the average is less than 2, if I pick the $k$ vertices with smallest $\tau_v$ values, their sum is bounded by roughly $2k$. This means I'd need $k \leq \epsilon$ to satisfy the constraint, giving only a constant number of vertices rather than the $\Omega(\epsilon n)$ I'm aiming for. The bound is too loose because I'm using a crude upper bound on the eigenvalue in terms of the sum of norms.

Let me reconsider using the operator norm more carefully. The operator norm of a sum of PSD matrices is at most the sum of their operator norms, but when the matrices have well-separated eigenvectors, their sum can be much smaller. Maybe I should go back to the quadratic form directly and think about what it means for a set $S$ to be $\epsilon$-light in terms of the edge structure.

The key insight is that the worst-case vector $x$ maximizes the ratio of the quadratic form restricted to edges within $S$ versus all edges—this is a generalized Rayleigh quotient whose maximum equals the largest generalized eigenvalue of the pair $(L_S, L)$. For complete graphs, I can compute this explicitly based on the size of $S$.

For arbitrary graphs, the structure of $S$ relative to $G$ determines the eigenvalue, so I'm considering a probabilistic approach: choosing $S$ randomly with some probability $p$ and analyzing the expected value of the maximum eigenvalue, using concentration bounds to control the deviation.

The matrix Chernoff bound gives me a way to bound how much $\lambda_{\max}$ can exceed its expectation when summing independent random PSD matrices, which should help quantify the concentration around $p^2$.

But wait—the random matrices here aren't independent because the $Y_i$ variables create correlations across edges. I need a different approach that handles these dependencies. Let me try decomposing the Laplacian into independent components, or maybe use a matrix martingale argument instead. If I expose the $Y_v$ variables one at a time in some order and condition on the $\sigma$-fields they generate, I can apply concentration inequalities for matrix-valued martingales.

Setting up the martingale: I'll define $M_k$ as the conditional expectation of $L^{+/2} L_S L^{+/2}$ given the first $k$ revealed variables, starting from $M_0 = p^2 \Pi$ and ending at $M_n = L^{+/2} L_S L^{+/2}$. The differences $D_k = M_k - M_{k-1}$ capture how much the matrix changes when I reveal $Y_{v_k}$—this determines which edges incident to $v_k$ are actually included in the subgraph.

Now I need to bound the operator norm of these differences. When revealing $Y_{v_k}$, the key is understanding how the edge contributions change: for edges to already-revealed vertices, the expectation shifts from a conditional form to an actual product of the revealed values, while edges to unrevealed vertices get their expectations updated based on whether $Y_{v_k}$ is 1 or 0. I'm completing the expression for $D_k$ by factoring out $(Y_{v_k} - p)$ and separating the sum into two parts: one over already-revealed neighbors and one over future neighbors. Now I'm bounding the norm of $D_k$ using the structure of these weighted sums. ot \left[\sum_{\substack{u: (v_k, u) \in E \\ u = v_j, j < k}} Y_u \|\tilde{b}_{v_k u}\|^2 + p \sum_{\substack{u: (v_k, u) \in E \\ u = v_j, j > k}} \|\tilde{b}_{v_k u}\|^2\right]$

$\leq 1 \cdot \left[\sum_{u: (v_k, u) \in E} \|\tilde{b}_{v_k u}\|^2\right] = \tau_{v_k}$

So $\|D_k\| \leq \tau_{v_k}$.

Now applying the matrix Azuma inequality, I need to be careful about the exact form—it gives a concentration bound on the maximum eigenvalue of a matrix martingale in terms of the operator norms of the increments and their sum of squares, with the dimension as a factor in the probability bound. So the variance term becomes the sum of all squared thresholds, and I need the probability bound to be less than 1 to guarantee a good solution exists. This requires the exponential decay to dominate, which means the threshold $t$ needs to scale appropriately with the total variance. I'm bounding $\sum_v \tau_v^2$ by noting that $\tau_v \leq d_v$ since effective resistances are at most 1, which means $\max_v \tau_v \leq \Delta$ for the maximum degree. Let me check specific graph structures like complete graphs to see how large $\tau_v$ can actually get.

For $K_n$, the effective resistance between any two vertices is $2/n$, so each $\tau_v$ is bounded by $(n-1) \cdot 2/n < 2$, giving $\sum_v \tau_v^2 < 4n$. But when I apply the matrix Azuma bound with this, I get $t \geq \sqrt{8n \ln(2n)}$, which is much larger than 1 for large $n$ and makes the bound trivial. The issue is that the matrix concentration inequality is too loose for this particular problem, so I need to look for a sharper concentration result.

Let me try a different angle—maybe I can use a sampling scheme based on effective resistance or leverage scores, where I sample each vertex $v$ with probability proportional to $\epsilon / \tau_v$. Since the problem asks for existence across all graphs, I can tailor the sampling to the specific graph structure at hand.

Now I'm turning to the Marcus-Spielman-Srivastava theorem, which gives a deterministic way to partition vectors. The key insight is that if I have vectors $v_1, \ldots, v_m$ summing to the identity with bounded norm, I can split them into two groups where each group maintains good spectral properties. I'm trying to pin down the exact statement of the MSS theorem about partitioning vectors. The key insight is that when we partition the indices into two sets, each partition's Gram matrix has bounded spectral norm—specifically, the largest eigenvalue is at most 1/2 plus a term depending on α. This makes sense because the two partitions must sum to the identity, so they can't both be too large.

Now I'm wondering if we can iterate this recursively to partition into r parts, where each part has spectral norm bounded by 1/r plus the α term. Yes, that should work by repeatedly applying the partition theorem.

Let me connect this back to the actual problem by considering the edge vectors formed from the Laplacian pseudoinverse.

Actually, I realize we're partitioning edges here, not vertices, and the goal is different—we need to find a vertex subset S where the internal edges contribute at most ε of the total spectral energy.

Let me try a random vertex selection approach: include each vertex independently with probability p = c₀ε, then analyze the resulting subgraph using effective resistance bounds.

For each edge, I can decompose the indicator product Y_i Y_j into centered and constant terms to separate the variance from the expectation, though I've explored this direction before.

Actually, let me pivot to a different strategy using independent sets found iteratively across multiple rounds.

I can find an independent set I in G with size at least n/(Δ + 1) where Δ is the maximum degree, which gives L_I = 0 and satisfies the ε-light condition trivially. The challenge is that this set might be much smaller than εn, so I'm wondering if I can relax the independence constraint and allow some edges within the selected subset.

Switching to a chromatic number approach: if G has chromatic number χ, I can partition the vertices into χ independent sets, each of size at least n/χ, and each is automatically ε-light. But χ can be as large as n in the worst case, which barely helps. For a complete graph K_n specifically, χ = n, so this approach gives almost nothing.

The key insight is that for complete graphs, I can actually include far more vertices than an independent set would allow—around εn vertices—because the Laplacian energy gets distributed across all the edges. The condition L_S ⪯ εL permits some edges within S as long as they don't concentrate the energy excessively.

Now I'm exploring a random sampling approach using moment methods, looking at the trace of high powers of the normalized Laplacian to understand the spectral behavior.

Computing the trace expansion... I'm realizing that when I multiply these rank-1 matrices together, the trace simplifies to a product of dot products between consecutive vectors, where the last vector wraps back to the first.

This expression is elegant but computationally intractable, so I should abandon the moment method and reconsider the problem from scratch.

The core question is whether a universal constant $c > 0$ exists such that every graph admits an $\epsilon$-light set of size at least $c\epsilon n$ for all $\epsilon \in (0,1)$. I'm convinced the answer is yes, and a probabilistic approach seems most promising. Let me try constructing a random set where each vertex is included independently with probability $p = \epsilon/2$. This gives an expected size of $\epsilon n/2$, and the expected light edges would scale as $\epsilon^2 L/4$. I'm working through whether this concentration argument can establish the existence of such a set.

Now I'm decomposing the deviation of the normalized Laplacian matrix from its expectation, breaking down the contribution from each edge into products of indicator variables and their deviations from the mean. I'm splitting this into linear and quadratic components. The linear term involves a sum of independent random matrices where each $p Z_v \tilde{M}_v$ is bounded by $p \tau_v$, and I need to analyze the expectation of the sum to understand the concentration behavior.

Now applying Matrix Bernstein's inequality to bound the tail probability of the linear term, with the variance parameter depending on the sum of squared matrices and the maximum individual bound.

To proceed, I need to bound the operator norm of $\sum_v \tilde{M}_v^2$. Expanding this as a double sum over edges incident to each vertex, I get a product of inner products and outer products of the edge vectors. This direct approach seems intractable, so let me explore an alternative strategy.

Using the fact that $\tilde{M}_v^2 \preceq \|\tilde{M}_v\| \tilde{M}_v$, I can bound the sum by noting that each $\tilde{M}_v$ is dominated by $\tau_v \tilde{M}_v$, where $\tau_v$ is the maximum singular value. Since $\sum_v \tilde{M}_v = 2\Pi$ (each edge contributes to exactly two vertices), the sum of squared matrices is bounded by $\max_v \tau_v \cdot 2\Pi$. This gives me $\sigma_L^2 \leq 2p^3 \max_v \tau_v$ and $R_L = p\max_v \tau_v$.

Now I'm setting $t = \epsilon/4$ to control the linear term and applying a concentration bound. The probability that the sum $\|p\sum_v Z_v \tilde{M}_v\|$ exceeds $\epsilon/4$ decays exponentially with the squared error, factoring in both the variance term $2p^3\tau_{\max}$ and the linear term $p\tau_{\max}\epsilon/12$.

Substituting $p = \epsilon/2$ into the exponent and simplifying, I get a bound that depends on $\tau_{\max}$ and the denominator $\epsilon^2/2 + \epsilon/12$. For small $\epsilon \leq 1$, this denominator is at most $7\epsilon/12$, which tightens the exponential decay rate.

</details>

---

## Response


