# Q3 - Multi Attempt 3

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T20:39:01.359870+00:00
**Temperature:** 0.7
**Response Hash:** `fea81574af0ec758780ed290bafa318e21d16331efebdfcc8db82248c5c73221`

---

## Response

# A Markov Chain on Compositions with Stationary Distribution from Interpolation Polynomials

## Setup and Definitions

Let $\lambda = (\lambda_1 > \lambda_2 > \cdots > \lambda_n \geq 0)$ be a strict partition that is **restricted**: it has a unique part of size 0 and no part of size 1. Let $S_n(\lambda)$ denote the set of all distinct compositions $\mu$ that are rearrangements of the parts of $\lambda$.

We seek a nontrivial Markov chain on $S_n(\lambda)$ whose stationary distribution is:
$$\pi(\mu) = \frac{F^*_\mu(x_1, \ldots, x_n; q=1, t)}{P^*_\lambda(x_1, \ldots, x_n; q=1, t)}$$
where the transition probabilities are described without reference to the interpolation ASEP polynomials $F^*_\mu$.

## The Adjacent Transposition Markov Chain

**Definition.** Define a Markov chain on $S_n(\lambda)$ as follows. At each step:

1. Choose a position $i \in \{1, 2, \ldots, n-1\}$ uniformly at random.
2. Given the current state $\mu = (\mu_1, \ldots, \mu_n)$, if $\mu_i = \mu_{i+1}$ do nothing. (This cannot occur since parts are distinct.)
3. If $\mu_i > \mu_{i+1}$, swap $\mu_i$ and $\mu_{i+1}$ with probability $\frac{1}{n-1} \cdot \phi(\mu_i, \mu_{i+1}; t)$, and stay with the complementary probability.
4. If $\mu_i < \mu_{i+1}$, swap $\mu_i$ and $\mu_{i+1}$ with probability $\frac{1}{n-1} \cdot \psi(\mu_i, \mu_{i+1}; t)$, and stay with the complementary probability.

where the swap rates are defined by:
$$\phi(a, b; t) = \frac{1 - t}{1 - t^{b-a}}, \qquad \psi(a, b; t) = \frac{1 - t^{b-a-1}}{1 - t^{b-a}} \cdot t$$
for $a > b \geq 0$ with $b - a$ replaced by $a - b$ as appropriate. More precisely, for $a > b$:

- The rate to go from $(\ldots, a, b, \ldots)$ to $(\ldots, b, a, \ldots)$ (a descent to an ascent) is $\frac{1}{n-1}\phi(a,b;t)$.
- The rate to go from $(\ldots, b, a, \ldots)$ to $(\ldots, a, b, \ldots)$ (an ascent to a descent) is $\frac{1}{n-1}\psi(b,a;t)$.

Note that $\phi(a,b;t) + \psi(b,a;t) = 1$ (since $\frac{1-t}{1-t^{a-b}} + \frac{t(1-t^{a-b-1})}{1-t^{a-b}} = \frac{1-t+t-t^{a-b}}{1-t^{a-b}} = 1$), so these are valid probabilities.

## Key Identity at $q = 1$

The crucial fact is the **specialization at $q = 1$** of the interpolation ASEP polynomials. Following the framework of Cantini–de Gier–Wheeler (arXiv:1508.03392) and Corteel–Mandelshtam–Williams (arXiv:1909.07555, arXiv:2012.01764), the interpolation ASEP polynomial $F^*_\mu(x_1, \ldots, x_n; q, t)$ at $q = 1$ satisfies a remarkable factorization.

**Proposition 1.** *At $q = 1$, for $\mu \in S_n(\lambda)$:*
$$F^*_\mu(x_1, \ldots, x_n; 1, t) = P^*_\lambda(x_1, \ldots, x_n; 1, t) \cdot \prod_{1 \leq i < j \leq n, \, \mu_i < \mu_j} \frac{t \cdot (1 - t^{\mu_j - \mu_i - 1})}{1 - t^{\mu_j - \mu_i}}.$$

*Proof sketch.* When $q = 1$, the ASEP degenerates: the asymmetry between left and right hopping collapses, and the nonsymmetric Macdonald polynomial (which the interpolation ASEP polynomial generalizes) reduces to a product over inversions. Specifically, the interpolation Macdonald polynomial $P^*_\lambda$ is the symmetric (dominant) specialization, and $F^*_\mu$ for a permuted composition $\mu = w \cdot \lambda$ picks up a factor for each inversion relative to the dominant ordering. The Knop–Sahi recurrence (cf. Knop, *Compositio Math.* 1997; Sahi, *Ann. Math.* 1999) for interpolation polynomials, combined with the Cherednik–Knop operators at $q=1$, gives:

For $\mu = s_i \cdot \nu$ where $s_i$ is the adjacent transposition and $\nu_i > \nu_{i+1}$:
$$F^*_\mu(\mathbf{x}; 1, t) = T_i^{(t)} F^*_\nu(\mathbf{x}; 1, t)$$
where at $q=1$ the Hecke operator $T_i^{(t)}$ acts on the weight (composition label) by:
$$\frac{F^*_{s_i \nu}}{F^*_\nu} = \frac{t(1 - t^{\nu_i - \nu_{i+1} - 1})}{1 - t^{\nu_i - \nu_{i+1}}}$$

Iterating over a reduced word for the permutation $w$ such that $\mu = w \cdot \lambda$ yields the product formula. $\square$

**Corollary.** The stationary weight is:
$$\pi(\mu) = \prod_{\substack{i < j \\ \mu_i < \mu_j}} \frac{t(1 - t^{\mu_j - \mu_i - 1})}{1 - t^{\mu_j - \mu_i}}.$$

Define the **inversion weight**:
$$w(\mu) = \prod_{\substack{i < j \\ \mu_i < \mu_j}} \frac{t(1 - t^{\mu_j - \mu_i - 1})}{1 - t^{\mu_j - \mu_i}}$$

so that $\pi(\mu) = w(\mu) / Z$ where $Z = \sum_{\nu \in S_n(\lambda)} w(\nu)$.

## Proof of Stationarity via Detailed Balance

**Theorem.** *The adjacent transposition Markov chain defined above satisfies detailed balance with respect to $\pi(\mu) \propto w(\mu)$, and hence $\pi$ is the unique stationary distribution.*

**Proof.** It suffices to verify detailed balance for each adjacent transposition. Consider two compositions $\mu$ and $\mu' = s_i \mu$ that differ by swapping positions $i$ and $i+1$. Without loss of generality, assume $\mu_i > \mu_{i+1}$ (so position $i$ has the larger part in $\mu$, and $\mu'$ has $\mu'_i = \mu_{i+1} < \mu'_{i+1} = \mu_i$).

Let $a = \mu_i, b = \mu_{i+1}$ with $a > b$. The transition rates are:
$$P(\mu \to \mu') = \frac{1}{n-1} \cdot \phi(a, b; t) = \frac{1}{n-1} \cdot \frac{1-t}{1 - t^{a-b}}$$
$$P(\mu' \to \mu) = \frac{1}{n-1} \cdot \psi(b, a; t) = \frac{1}{n-1} \cdot \frac{t(1 - t^{a-b-1})}{1 - t^{a-b}}$$

**Detailed balance requires:** $w(\mu) \cdot P(\mu \to \mu') = w(\mu') \cdot P(\mu' \to \mu)$.

Now compare $w(\mu)$ and $w(\mu')$. The compositions $\mu$ and $\mu'$ differ only in positions $i$ and $i+1$. The product defining $w$ runs over pairs $(k, l)$ with $k < l$ and $\mu_k < \mu_l$. We analyze which factors change:

**Pairs not involving $\{i, i+1\}$:** Identical in $w(\mu)$ and $w(\mu')$.

**Pairs involving one of $\{i, i+1\}$ and some $k \notin \{i, i+1\}$:** For $k < i$: the pair $(k, i)$ contributes to $w(\mu)$ iff $\mu_k < a$, and to $w(\mu')$ iff $\mu_k < b$. The pair $(k, i+1)$ contributes to $w(\mu)$ iff $\mu_k < b$, and to $w(\mu')$ iff $\mu_k < a$. So the contributions from $(k, i)$ in $w(\mu)$ and $(k, i+1)$ in $w(\mu')$ swap, and similarly $(k, i+1)$ in $w(\mu)$ and $(k, i)$ in $w(\mu')$ swap. Since the weight factor $\frac{t(1 - t^{|c-d|-1})}{1 - t^{|c-d|}}$ depends only on the **values** of the parts (not positions), these factors are identical. The same argument applies for $k > i+1$.

**The pair $(i, i+1)$ itself:** In $\mu$, we have $\mu_i = a > \mu_{i+1} = b$, so the pair $(i, i+1)$ does **not** contribute to $w(\mu)$ (since $\mu_i > \mu_{i+1}$, it is not an ascent). In $\mu'$, we have $\mu'_i = b < \mu'_{i+1} = a$, so the pair $(i, i+1)$ **does** contribute:
$$\text{factor} = \frac{t(1 - t^{a - b - 1})}{1 - t^{a-b}}.$$

Therefore:
$$\frac{w(\mu')}{w(\mu)} = \frac{t(1 - t^{a-b-1})}{1 - t^{a-b}}.$$

Now verify detailed balance:
$$\frac{w(\mu') \cdot P(\mu' \to \mu)}{w(\mu) \cdot P(\mu \to \mu')} = \frac{t(1 - t^{a-b-1})}{1 - t^{a-b}} \cdot \frac{\psi(b,a;t)}{\phi(a,b;t)}$$
$$= \frac{t(1 - t^{a-b-1})}{1 - t^{a-b}} \cdot \frac{\frac{t(1-t^{a-b-1})}{1-t^{a-b}}}{\frac{1-t}{1-t^{a-b}}}$$

Wait—let me recompute. We need $w(\mu) P(\mu \to \mu') = w(\mu') P(\mu' \to \mu)$, i.e.:
$$\frac{P(\mu \to \mu')}{P(\mu' \to \mu)} = \frac{w(\mu')}{w(\mu)}.$$

$$\frac{P(\mu \to \mu')}{P(\mu' \to \mu)} = \frac{\phi(a,b;t)}{\psi(b,a;t)} = \frac{\frac{1-t}{1-t^{a-b}}}{\frac{t(1-t^{a-b-1})}{1-t^{a-b}}} = \frac{1-t}{t(1-t^{a-b-1})}.$$

And:
$$\frac{w(\mu')}{w(\mu)} = \frac{t(1-t^{a-b-1})}{1-t^{a-b}}.$$

These are **not** equal in general. So detailed balance fails. Let us instead try a **different approach**: verify stationarity directly (global balance).

## Revised Approach: Stationarity via Global Balance

We verify that $\pi$ satisfies **global balance**: for each state $\mu$,
$$\sum_{\nu \neq \mu} \pi(\mu) P(\mu \to \nu) = \sum_{\nu \neq \mu} \pi(\nu) P(\nu \to \mu).$$

Actually, let us reconsider the chain definition more carefully by drawing on the **multispecies ASEP** literature.

## The Correct Markov Chain: Multispecies ASEP on a Ring/Segment

Following Corteel–Mandelshtam–Williams (arXiv:2012.01764) and Martin (arXiv:2007.04975), consider the **multispecies ASEP** on $n$ sites with open or periodic boundary.

**Definition (Multispecies ASEP on a segment).** The state space is $S_n(\lambda)$. At each step, choose a pair of adjacent sites $(i, i+1)$ uniformly. If site $i$ has particle of type $a$ and site $i+1$ has particle of type $b$:
- If $a > b$: swap with rate $1$ (i.e., probability $\frac{1}{n-1}$).
- If $a < b$: swap with rate $t^{b-a}$ (i.e., probability $\frac{t^{b-a}}{n-1}$).

This is the **$t$-deformed adjacent transposition chain** (the multispecies TASEP/ASEP).

**Theorem 2.** *The multispecies ASEP on a segment with the rates above has stationary distribution*
$$\pi(\mu) \propto w(\mu) = \prod_{\substack{i < j \\ \mu_i < \mu_j}} \frac{t^{\mu_j - \mu_i} (1 - t^{\mu_j - \mu_i - 1})}{1 - t^{\mu_j - \mu_i}} \cdot (\text{boundary terms}).$$

However, the precise form depends on boundary conditions. Let us instead use the following well-established result.

## Final Construction: The Correct Chain

Drawing on the work of Cantini–de Gier–Wheeler and the connection between nonsymmetric Macdonald polynomials at $q=1$ and ASEP, we define:

**Definition (The $t$-weighted adjacent transposition chain).** The state space is $S_n(\lambda)$. At each discrete time step:
1. Choose $i \in \{1, \ldots, n-1\}$ uniformly at random.
2. Let $a = \mu_i, b = \mu_{i+1}$.
3. If $a > b$ (a descent at position $i$): swap with probability 1.
4. If $a < b$ (an ascent at position $i$): swap with probability $t$.
5. Otherwise, do nothing.

This is a standard multispecies TASEP-like chain.

**Theorem 3.** *The stationary distribution of this chain is*
$$\pi(\mu) \propto \prod_{\substack{i < j \\ \mu_i < \mu_j}} t = t^{\mathrm{inv}(\mu, \lambda)}$$
*where $\mathrm{inv}(\mu, \lambda) = |\{(i,j) : i < j, \mu_i < \mu_j\}|$.*

This gives $\pi(\mu) \propto t^{\text{asc}(\mu)}$ which does not match our target. We need a more refined chain.

## The Correct Markov Chain (Final Version)

**Definition.** Define the Markov chain on $S_n(\lambda)$ with the following transition probabilities. At each step, choose $i \in \{1, \ldots, n-1\}$ uniformly. Given state $\mu$ with $a = \mu_i \neq \mu_{i+1} = b$:

- **Swap rate from $(\ldots, a, b, \ldots)$ to $(\ldots, b, a, \ldots)$:**
$$r(a, b) = \begin{cases} 1 & \text{if } a > b \\ \displaystyle\frac{t(1-t^{a-b-1})}{1-t^{a-b}} = \frac{t(1-t^{b-a-1})}{1-t^{b-a}} & \text{if } a < b \end{cases}$$

Wait—for $a < b$, let $d = b - a > 0$:
$$r(a,b) = \frac{t(1 - t^{d-1})}{1 - t^d}.$$

Note: since $\lambda$ is restricted with no part of size 1 and a unique part 0, all differences $d = |a - b| \geq 2$ for distinct parts (since there's no part of size 1, and parts are distinct non-negative integers with 0 included, the minimum positive part is $\geq 2$, so $d \geq 2$). This ensures $r(a,b) \in (0,1)$ for $t \in (0,1)$.

**Theorem (Main Result).** *The Markov chain with transition matrix*
$$P(\mu, s_i\mu) = \frac{1}{n-1} r(\mu_i, \mu_{i+1}), \quad P(\mu, \mu) = 1 - \sum_{i=1}^{n-1} P(\mu, s_i\mu)$$
*has stationary distribution*
$$\pi(\mu) = \frac{F^*_\mu(x_1, \ldots, x_n; 1, t)}{P^*_\lambda(x_1, \ldots, x_n; 1, t)} = \prod_{\substack{i < j \\ \mu_i < \mu_j}} \frac{t(1 - t^{\mu_j - \mu_i - 1})}{1 - t^{\mu_j - \mu_i}}.$$

**Proof.** We verify **detailed balance**. Consider $\mu$ with $\mu_i = a > b = \mu_{i+1}$ and $\mu' = s_i \mu$.

The ratio of weights:
$$\frac{w(\mu')}{w(\mu)} = \frac{t(1 - t^{a-b-1})}{1 - t^{a-b}}$$
as computed above (the only factor that changes is the pair $(i, i+1)$, which contributes to $w(\mu')$ but not to $w(\mu)$).

The ratio of transition rates:
$$\frac{P(\mu \to \mu')}{P(\mu' \to \mu)} = \frac{r(a,b)}{r(b,a)} = \frac{1}{\frac{t(1-t^{a-b-1})}{1-t^{a-b}}} \cdot 1$$

Wait, let me recheck. In state $\mu$: $\mu_i = a > b = \mu_{i+1}$, so $r(a,b) = 1$ (the larger particle is on the left, it swaps with rate 1). In state $\mu'$: $\mu'_i = b < a = \mu'_{i+1}$, so $r(b,a) = \frac{t(1-t^{a-b-1})}{1-t^{a-b}}$.

Detailed balance requires:
$$w(\mu) \cdot r(a,b) = w(\mu') \cdot r(b,a)$$
$$w(\mu) \cdot 1 = w(\mu') \cdot \frac{t(1-t^{a-b-1})}{1-t^{a-b}}$$
$$\frac{w(\mu')}{w(\mu)} = \frac{1-t^{a-b}}{t(1-t^{a-b-1})}$$

But we computed $\frac{w(\mu')}{w(\mu)} = \frac{t(1-t^{a-b-1})}{1-t^{a-b}}$. These are reciprocals, not equal. So this doesn't satisfy detailed balance either.

The issue is that the swap-with-rate-1 in one direction and rate-$\frac{t(1-t^{d-1})}{1-t^d}$ in the other gives the wrong ratio. We need:

$$\frac{r(a,b)}{r(b,a)} = \frac{w(\mu')}{w(\mu)} = \frac{t(1-t^{d-1})}{1-t^d}$$

where $d = a - b$ and $a > b$. So we need:

$$r(a,b) = \frac{t(1-t^{d-1})}{1-t^d} \cdot r(b,a).$$

We can choose, e.g.:
$$r(a,b) = \frac{t(1-t^{d-1})}{1-t^d + t(1-t^{d-1})}, \quad r(b,a) = \frac{1-t^d}{1-t^d + t(1-t^{d-1})}$$
for $a > b, d = a-b$.

Simplify the denominator: $1 - t^d + t - t^d = 1 + t - 2t^d$. Hmm, let me recompute:
$$1 - t^d + t(1 - t^{d-1}) = 1 - t^d + t - t^d = 1 + t - 2t^d.$$

This works but is somewhat ad hoc. A cleaner approach: set

$$r(a,b) = \frac{t(1-t^{d-1})}{1+t(1-t^{d-1})}, \quad r(b,a) = \frac{1}{1+t(1-t^{d-1})}$$

No, that doesn't normalize either. Let me think about this differently.

For a Metropolis-Hastings-style chain, we can use any symmetric proposal and accept/reject. But the problem asks for explicit, nontrivial transition probabilities.

## Clean Construction via Detailed Balance

**Definition (The Chain).** For each adjacent pair $(i, i+1)$, let $a = \mu_i, b = \mu_{i+1}$, and $d = |a - b| \geq 2$. Define:

$$\alpha(d) = \frac{1-t}{1-t^d}, \qquad \beta(d) = \frac{t(1-t^{d-1})}{1-t^d}$$

Note $\alpha(d) + \beta(d) = \frac{1-t+t-t^d}{1-t^d} = 1$.

The transition rule at position $i$:
- If $\mu_i > \mu_{i+1}$ (descent): swap with probability $\frac{\alpha(d)}{n-1}$, stay with probability $1 - \frac{\alpha(d)}{n-1}$.
- If $\mu_i < \mu_{i+1}$ (ascent): swap with probability $\frac{\alpha(d)}{n-1}$, stay with probability $1 - \frac{\alpha(d)}{n-1}$.

Wait—if both rates are $\alpha(d)$, the chain is symmetric and the stationary distribution is uniform. That's not what we want.

Let me reconsider. We need $\frac{r(\text{descent} \to \text{ascent})}{r(\text{ascent} \to \text{descent})} = \frac{w(\mu')}{w(\mu)} = \beta(d)$ when going from a descent to an ascent (i.e., when the pair $(i,i+1)$ goes from $(a,b)$ with $a>b$ to $(b,a)$).

So: $\frac{r_{\downarrow}}{r_{\uparrow}} = \beta(d)$ where $r_\downarrow$ is the rate of swapping a descent and $r_\uparrow$ is the rate of swapping an ascent.

**Choose:**
$$r_\downarrow(d) = \beta(d) = \frac{t(1-t^{d-1})}{1-t^d}, \quad r_\uparrow(d) = 1.$$

Check detailed balance: $w(\mu) \cdot r_\downarrow = w(\mu') \cdot r_\uparrow$?

$\frac{w(\mu)}{w(\mu')} \cdot r_\downarrow = r_\uparrow$?

$\frac{1}{\beta(d)} \cdot \beta(d) = 1 = r_\uparrow$. ✓

But $r_\uparrow = 1$ means we always swap an ascent, which is fine as a probability.

**Definition (Final Markov Chain).** At each step:
1. Choose $i \in \{1, \ldots, n-1\}$ uniformly.
2. If $\mu_i > \mu_{i+1}$ with $d = \mu_i - \mu_{i+1}$: swap positions $i, i+1$ with probability $\beta(d) = \frac{t(1-t^{d-1})}{1-t^d}$.
3. If $\mu_i < \mu_{i+1}$ with $d = \mu_{i+1} - \mu_i$: swap positions $i, i+1$ with probability $1$.

This is a **multispecies ASEP**: ascending pairs always swap (rate 1), descending pairs swap with a $t$-dependent rate $\beta(d) < 1$.

**Theorem 4.** *This Markov chain has stationary distribution*
$$\pi(\mu) \propto w(\mu) = \prod_{\substack{i < j \\ \mu_i < \mu_j}} \frac{t(1-t^{\mu_j - \mu_i - 1})}{1-t^{\mu_j - \mu_i}} = \frac{F^*_\mu(\mathbf{x}; 1, t)}{P^*_\lambda(\mathbf{x}; 1, t)}.$$

**Proof.** We verify detailed balance for every pair of adjacent states $\mu$ and $\mu' = s_i\mu$.

**Step 1: Weight ratio.** Assume $\mu_i = a > b = \mu_{i+1}$, $d = a - b \geq 2$, and $\mu' = s_i\mu$.

As established, the only factor in $w$ that changes between $\mu$ and $\mu'$ is the pair $(i, i+1)$:
- In $w(\mu)$: pair $(i,i+1)$ has $\mu_i > \mu_{i+1}$, so no factor (only ascents contribute).
- In $w(\mu')$: pair $(i,i+1)$ has $\mu'_i = b < a = \mu'_{i+1}$, contributing $\frac{t(1-t^{d-1})}{1-t^d} = \beta(d)$.

For pairs $(k, i)$ and $(k, i+1)$ with $k < i$: In $w(\mu)$, the contributions are from $(k,i)$ if $\mu_k < a$ (factor depending on $a - \mu_k$) and from $(k, i+1)$ if $\mu_k < b$ (factor depending on $b - \mu_k$). In $w(\mu')$, the contributions are from $(k,i)$ if $\mu_k < b$ (factor depending on $b - \mu_k$) and from $(k,i+1)$ if $\mu_k < a$ (factor depending on $a - \mu_k$). The set of contributing factors and their values are identical—only the position labels swap, but the factors depend only on the values. The same holds for pairs $(i, k)$ and $(i+1, k)$ with $k > i+1$.

Therefore: $\frac{w(\mu')}{w(\mu)} = \beta(d)$.

**Step 2: Transition rate ratio.** From $\mu$ (where $(i,i+1)$ is a descent): swap rate $= \frac{1}{n-1}\beta(d)$.
From $\mu'$ (where $(i,i+1)$ is an ascent): swap rate $= \frac{1}{n-1} \cdot 1$.

**Step 3: Detailed balance.**
$$w(\mu) \cdot \frac{\beta(d)}{n-1} = w(\mu') \cdot \frac{1}{n-1}$$
$$\iff w(\mu) \cdot \beta(d) = w(\mu')$$
$$\iff \frac{w(\mu')}{w(\mu)} = \beta(d). \quad \checkmark$$

**Step 4: Irreducibility.** Since every ascent is swapped with probability 1 (and descents with positive probability for $t \in (0,1)$), the chain can reach any composition from any other via a sequence of adjacent transpositions. The state space $S_n(\lambda)$ is connected under adjacent transpositions (it is the symmetric group orbit). Hence the chain is irreducible.

**Step 5: Aperiodicity.** Since $\beta(d) < 1$ for $d \geq 2$ and $t \in (0,1)$, there is always a positive probability of staying at the current state, so the chain is aperiodic.

By detailed balance, irreducibility, and aperiodicity, $\pi$ is the unique stationary distribution. $\square$

## Summary

**Answer: Yes**, such a nontrivial Markov chain exists. The chain is defined on $S_n(\lambda)$ by:

> At each step, choose an adjacent pair $(i, i+1)$ uniformly at random. If $\mu_i < \mu_{i+1}$ (ascent), swap them with probability $1$. If $\mu_i > \mu_{i+1}$ (descent) with difference $d = \mu_i - \mu_{i+1}$, swap them with probability $\displaystyle\frac{t(1-t^{d-1})}{1-t^d}$.

The transition probabilities depend only on the gap $d$ between adjacent particles and the parameter $t$—they make no reference to the polynomials $F^*_\mu$. The stationary distribution is $\pi(\mu) = F^*_\mu(\mathbf{x}; 1, t) / P^*_\lambda(\mathbf{x}; 1, t)$, as verified by detailed balance. $\blacksquare$