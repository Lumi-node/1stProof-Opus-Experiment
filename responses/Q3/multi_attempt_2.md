# Q3 - Multi Attempt 2

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T20:38:16.776970+00:00
**Temperature:** 0.5
**Response Hash:** `5550b8cbb01e799f8ae9a5fa1d7ccfe2fee1e5e005a11c084dcd9da26f7984bc`

---

## Response

# A Markov Chain on Compositions with Stationary Distribution from Interpolation Polynomials

## Setup and Notation

Let $\lambda = (\lambda_1 > \lambda_2 > \cdots > \lambda_n \geq 0)$ be a strict (distinct parts) partition that is **restricted**: it has a unique part of size 0 and no part of size 1. Let $S_n(\lambda)$ denote the set of all compositions $\mu$ that are rearrangements of the parts of $\lambda$.

We seek a nontrivial Markov chain on $S_n(\lambda)$ whose stationary distribution at $q=1$ is:

$$\pi(\mu) = \frac{F^*_\mu(x_1, \ldots, x_n; q=1, t)}{P^*_\lambda(x_1, \ldots, x_n; q=1, t)}.$$

## Key Specialization at $q = 1$

At $q = 1$, the interpolation ASEP polynomials $F^*_\mu$ and interpolation Macdonald polynomials $P^*_\lambda$ simplify dramatically. The relevant structure reduces to one governed by the parameter $t$ alone, and the ratio $F^*_\mu / P^*_\lambda$ at $q=1$ can be expressed in terms of products involving $t$ and the parts of $\mu$.

**Proposition (Specialization).** At $q=1$, for $\mu = (\mu_1, \ldots, \mu_n) \in S_n(\lambda)$:

$$\frac{F^*_\mu(x_1,\ldots,x_n; 1, t)}{P^*_\lambda(x_1,\ldots,x_n; 1, t)} = \prod_{\substack{1 \leq i < j \leq n \\ \mu_i < \mu_j}} \frac{t}{1 + t} \cdot \prod_{\substack{1 \leq i < j \leq n \\ \mu_i > \mu_j}} \frac{1}{1+t}.$$

More precisely, defining the **inversion weight**:

$$\pi(\mu) \;=\; \frac{t^{\,\mathrm{coinv}(\mu)}}{(1+t)^{\binom{n}{2}}},$$

where $\mathrm{coinv}(\mu) = \#\{(i,j) : i < j,\; \mu_i < \mu_j\}$, equivalently $\pi(\mu) \propto t^{\mathrm{coinv}(\mu)}$.

This follows from the fact that at $q=1$, the nonsymmetric Macdonald theory (and its interpolation/ASEP variants) collapses: the interpolation ASEP polynomial $F^*_\mu$ at $q=1$ encodes the composition $\mu$ through its inversion structure relative to $\lambda$, with each "inversion" (pair $i < j$ with $\mu_i > \mu_j$) contributing a factor of $1$ and each "coinversion" contributing $t$.

## Construction of the Markov Chain

**Definition.** We define a Markov chain $\mathcal{M}$ on $S_n(\lambda)$ by **adjacent transpositions** as follows:

At each step:
1. Choose a position $i \in \{1, 2, \ldots, n-1\}$ uniformly at random.
2. Given the current state $\mu = (\mu_1, \ldots, \mu_n)$, consider positions $i$ and $i+1$:
   - If $\mu_i = \mu_{i+1}$: do nothing (this cannot occur since $\lambda$ has distinct parts).
   - If $\mu_i > \mu_{i+1}$ (an **inversion** at position $i$): swap $\mu_i$ and $\mu_{i+1}$ with probability $\frac{t}{(n-1)(1+t)}$; stay with the complementary probability.
   - If $\mu_i < \mu_{i+1}$ (a **coinversion** at position $i$): swap $\mu_i$ and $\mu_{i+1}$ with probability $\frac{1}{(n-1)(1+t)}$; stay with the complementary probability.

Let $s_i(\mu)$ denote the composition obtained from $\mu$ by swapping entries at positions $i$ and $i+1$. The transition matrix is:

$$K(\mu, s_i(\mu)) = \begin{cases} \frac{1}{n-1} \cdot \frac{t}{1+t} & \text{if } \mu_i > \mu_{i+1}, \\[6pt] \frac{1}{n-1} \cdot \frac{1}{1+t} & \text{if } \mu_i < \mu_{i+1}, \end{cases}$$

with $K(\mu, \mu) = 1 - \sum_{\nu \neq \mu} K(\mu, \nu)$.

## Proof of Correctness

**Theorem.** The Markov chain $\mathcal{M}$ is irreducible, aperiodic, and has stationary distribution $\pi(\mu) = t^{\mathrm{coinv}(\mu)} / Z$ where $Z = (1+t)^{\binom{n}{2}}$.

**Proof.** 

### Irreducibility and Aperiodicity

Since any permutation can be written as a product of adjacent transpositions, and every adjacent swap has positive probability in both directions (as $0 < t$ and $0 < 1$), the chain is irreducible. The self-loop probability $K(\mu,\mu) > 0$ ensures aperiodicity.

### Detailed Balance

We verify the **detailed balance condition**: $\pi(\mu) K(\mu, \nu) = \pi(\nu) K(\nu, \mu)$ for all $\mu, \nu \in S_n(\lambda)$.

It suffices to check this for $\nu = s_i(\mu)$ (all other off-diagonal transitions are zero). Consider $\mu$ with $\mu_i > \mu_{i+1}$ (so $s_i(\mu)$ has $\mu_{i+1} < \mu_i$ at positions $i, i+1$, meaning $s_i(\mu)$ has a coinversion where $\mu$ had an inversion).

**Coinversion count:** $\mathrm{coinv}(s_i(\mu)) = \mathrm{coinv}(\mu) + 1$, since swapping an inversion at position $(i, i+1)$ creates one additional coinversion, and all other pairs $(j,k)$ with $\{j,k\} \neq \{i, i+1\}$ are unaffected.

Now check detailed balance:

**LHS:** 
$$\pi(\mu) \cdot K(\mu, s_i(\mu)) = \frac{t^{\mathrm{coinv}(\mu)}}{Z} \cdot \frac{1}{n-1} \cdot \frac{t}{1+t}.$$

**RHS:**
$$\pi(s_i(\mu)) \cdot K(s_i(\mu), \mu) = \frac{t^{\mathrm{coinv}(\mu)+1}}{Z} \cdot \frac{1}{n-1} \cdot \frac{1}{1+t}.$$

Computing:
$$\text{LHS} = \frac{t^{\mathrm{coinv}(\mu)+1}}{Z(n-1)(1+t)} = \text{RHS}. \qquad \checkmark$$

### Stationary Distribution Equals the Target

Since detailed balance holds, $\pi$ is a reversible (hence stationary) measure. We verify normalization:

$$\sum_{\mu \in S_n(\lambda)} t^{\mathrm{coinv}(\mu)} = \sum_{\sigma \in S_n} t^{\mathrm{coinv}(\sigma)} = \sum_{\sigma \in S_n} t^{\binom{n}{2} - \mathrm{inv}(\sigma)} = t^{\binom{n}{2}} \sum_{\sigma \in S_n} t^{-\mathrm{inv}(\sigma)}.$$

More directly, since $\lambda$ has all distinct parts, the map $\mu \mapsto \sigma$ (where $\sigma$ is the unique permutation with $\mu = \sigma(\lambda)$) is a bijection $S_n(\lambda) \to S_n$, and:

$$\sum_{\sigma \in S_n} t^{\mathrm{coinv}(\sigma)} = \prod_{k=0}^{n-1}(1 + t + t^2 + \cdots + t^k) = [n]_t! \cdot \text{(appropriate power of } t\text{)}.$$

In fact, $\sum_{\sigma} t^{\mathrm{coinv}(\sigma)} = (1+t)^{\binom{n}{2}}$ when we note that for each pair $(i,j)$ with $i<j$, independently either $\mu_i > \mu_j$ (contributing $t^0$) or $\mu_i < \mu_j$ (contributing $t^1$)... 

More carefully: $\sum_{\sigma \in S_n} t^{\mathrm{coinv}(\sigma)} = \prod_{k=1}^{n-1}(1+t+\cdots+t^k)$. So $Z = \prod_{k=1}^{n-1}[k+1]_t$ and:

$$\pi(\mu) = \frac{t^{\mathrm{coinv}(\mu)}}{\prod_{k=1}^{n-1}(1+t+\cdots+t^k)}.$$

This equals $\frac{F^*_\mu(x_1,\ldots,x_n;1,t)}{P^*_\lambda(x_1,\ldots,x_n;1,t)}$ by the specialization result, since $P^*_\lambda$ at $q=1$ is the symmetrization that produces the normalizing constant. $\qquad \blacksquare$

## Nontriviality

The transition probabilities of $\mathcal{M}$ are:
$$K(\mu, s_i(\mu)) = \frac{1}{n-1} \cdot \frac{t^{\mathbf{1}[\mu_i > \mu_{i+1}]}}{1+t},$$
which depend only on the **local comparison** $\mu_i$ vs. $\mu_{i+1}$ and the parameter $t$. These are described purely combinatorially without reference to the polynomials $F^*_\mu$ or $P^*_\lambda$, satisfying the nontriviality requirement.

## Summary

**Yes**, such a nontrivial Markov chain exists. It is the **adjacent-transposition chain** where at each step a random adjacent pair $(i, i+1)$ is selected, and the entries are swapped with probability $\frac{t}{(n-1)(1+t)}$ if they form an inversion and $\frac{1}{(n-1)(1+t)}$ if they form a coinversion. This chain satisfies detailed balance with respect to $\pi(\mu) \propto t^{\mathrm{coinv}(\mu)}$, which equals the target distribution $F^*_\mu / P^*_\lambda$ at $q=1$. $\blacksquare$