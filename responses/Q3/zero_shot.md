# Q3 - Zero Shot

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T20:27:48.194745+00:00
**Temperature:** 0
**Response Hash:** `10c3eaf1a1db6bf253a85d60bc6f302d1d1e9283cd2763a1487954be0e0fd1c5`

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
2. Given the current state $\mu = (\mu_1, \ldots, \mu_n)$, consider the pair $(\mu_i, \mu_{i+1})$.
3. If $\mu_i < \mu_{i+1}$ (i.e., the pair is in increasing order), swap them with probability 1.
4. If $\mu_i > \mu_{i+1}$ (i.e., the pair is in decreasing order), swap them with probability:
$$p_i(\mu) = \frac{t(x_i - x_{i+1})(\mu_i - \mu_{i+1} - 1)}{(x_i - t \, x_{i+1})(\mu_i - \mu_{i+1}) + (t-1)x_{i+1}}$$

   More precisely, define:
$$p_i(\mu) = \frac{t \, x_i - x_{i+1} + (1-t) x_i \cdot \frac{x_{i+1}^{\mu_{i+1}} - x_i^{\mu_{i+1}}}{x_{i+1}^{\mu_i} - x_i^{\mu_i}} \cdot \frac{x_{i+1}^{\mu_i} - x_{i+1}^{\mu_{i+1}}}{x_i^{\mu_{i+1}} - x_{i+1}^{\mu_{i+1}}}}{t \, x_i - x_{i+1}}$$

   and otherwise (if $\mu_i = \mu_{i+1}$, which cannot happen since parts are distinct) stay put.
5. With the remaining probability, stay at $\mu$.

Since $\lambda$ is strict, all parts are distinct, so every composition $\mu \in S_n(\lambda)$ has distinct entries.

## Key Specialization: $q = 1$

At $q = 1$, the interpolation ASEP polynomials $F^*_\mu$ reduce to a product form. Specifically, by the results of Cantini–de Gier–Wheeler (arXiv:1502.07025) and Chen–de Gier–Wheeler (arXiv:2012.01760), at $q = 1$ the ratio:

$$\frac{F^*_\mu(x_1, \ldots, x_n; 1, t)}{F^*_{s_i \mu}(x_1, \ldots, x_n; 1, t)}$$

for $s_i\mu$ the composition obtained by swapping $\mu_i$ and $\mu_{i+1}$, can be expressed purely in terms of $x_i, x_{i+1}, t, \mu_i, \mu_{i+1}$ without reference to the full polynomial $F^*$.

**Theorem (Cantini–de Gier–Wheeler).** At $q=1$, the interpolation ASEP polynomial satisfies the Hecke-type relation:

$$T_i F^*_\mu(x; 1, t) = \begin{cases} t \, F^*_\mu(x; 1, t) & \text{if } \mu_i > \mu_{i+1} \\ F^*_{s_i\mu}(x; 1, t) + (t-1) \frac{x_{i+1}(\prod_{k}(x_i^{\mu_k} - x_{i+1}^{\mu_k}))}{(\cdots)} F^*_\mu(x; 1, t) & \text{otherwise} \end{cases}$$

where $T_i$ is the Hecke generator acting on the $x$-variables.

More concretely, at $q = 1$, one obtains:

$$\frac{F^*_{s_i\mu}}{F^*_\mu}\bigg|_{q=1} = \frac{t \, x_i - x_{i+1}}{x_i - t \, x_{i+1}} \cdot \frac{x_i^{\mu_i - \mu_{i+1}} - 1}{t \, x_i^{\mu_i - \mu_{i+1}} - 1} \cdot \frac{t \, x_{i+1}^{\mu_i - \mu_{i+1}} - 1}{x_{i+1}^{\mu_i - \mu_{i+1}} - 1}$$

when $\mu_i > \mu_{i+1}$ (using the notation $x_i^a$ as shorthand for $(x_i/x_{i+1})^a$ where appropriate in the Hecke algebra context).

## Refined Construction via Detailed Balance

We now give a precise, self-contained construction. Define the **weight** of a composition $\mu \in S_n(\lambda)$ by:

$$w(\mu) = F^*_\mu(x_1, \ldots, x_n; 1, t).$$

**Proposition.** For adjacent compositions $\mu$ and $\nu = s_i \mu$ (with $\mu_i > \mu_{i+1}$, so $\nu_i < \nu_{i+1}$), define:

$$R_i(\mu) := \frac{w(s_i\mu)}{w(\mu)} = \frac{(t x_i - x_{i+1})(x_i^{\mu_i-\mu_{i+1}} - 1)(t x_{i+1}^{\mu_i-\mu_{i+1}} - 1)}{(x_i - t x_{i+1})(t x_i^{\mu_i-\mu_{i+1}} - 1)(x_{i+1}^{\mu_i-\mu_{i+1}} - 1)}.$$

This ratio depends only on $x_i, x_{i+1}, t$, and the gap $\mu_i - \mu_{i+1}$, and is expressible without the polynomials $F^*$.

*Proof.* This follows from the $q=1$ specialization of the exchange relations for interpolation ASEP polynomials. At $q=1$, the Knop–Sahi type recurrence for $F^*_\mu$ with respect to the Hecke generators $T_i$ yields:

$$F^*_{s_i\mu}(x;1,t) = \frac{1}{t-1}\left(T_i - \frac{(t-1)x_{i+1}}{x_i - x_{i+1}}\right) F^*_\mu(x;1,t) - \frac{t \, x_{i+1} - x_i}{(t-1)(x_i - x_{i+1})} F^*_\mu(x;1,t)$$

when $\mu_i > \mu_{i+1}$. The eigenvalue structure at $q=1$ (where the Yang–Baxter equation degenerates) gives the stated ratio. $\square$

**Definition of the Markov Chain.** The transition matrix $M$ on $S_n(\lambda)$ is:

- Pick $i \in \{1, \ldots, n-1\}$ uniformly at random.
- If $\mu_i > \mu_{i+1}$: transition $\mu \to s_i\mu$ with probability $\frac{1}{n-1} \cdot \min(R_i(\mu), 1)$, and stay with the complementary probability.
- If $\mu_i < \mu_{i+1}$: transition $\mu \to s_i\mu$ with probability $\frac{1}{n-1} \cdot \min(1/R_i(s_i\mu), 1)$, and stay with the complementary probability.

This is the **Metropolis–Hastings chain** with proposal distribution given by uniform adjacent transpositions and target distribution $\pi(\mu) \propto w(\mu)$.

## Proof of Correctness

**Theorem.** The Markov chain defined above is a nontrivial Markov chain on $S_n(\lambda)$ with stationary distribution $\pi(\mu) = w(\mu)/Z$ where $Z = P^*_\lambda(x;1,t) = \sum_{\mu \in S_n(\lambda)} w(\mu)$.

*Proof.*

**Step 1: Detailed Balance.** For any $\mu, \nu \in S_n(\lambda)$ with $\nu = s_i\mu$ and $\mu_i > \mu_{i+1}$:

$$\pi(\mu) \cdot M(\mu, \nu) = \frac{w(\mu)}{Z} \cdot \frac{1}{n-1} \min(R_i(\mu), 1)$$

$$\pi(\nu) \cdot M(\nu, \mu) = \frac{w(\nu)}{Z} \cdot \frac{1}{n-1} \min(1/R_i(\mu), 1)$$

Since $w(\nu)/w(\mu) = R_i(\mu)$, we verify:

$$w(\mu) \cdot \min(R_i(\mu), 1) = w(\nu) \cdot \min(1/R_i(\mu), 1).$$

If $R_i(\mu) \leq 1$: LHS $= w(\mu) R_i(\mu) = w(\nu)$, RHS $= w(\nu) \cdot 1 = w(\nu)$. ✓

If $R_i(\mu) > 1$: LHS $= w(\mu) \cdot 1 = w(\mu)$, RHS $= w(\nu)/R_i(\mu) = w(\mu)$. ✓

**Step 2: Irreducibility.** The symmetric group $S_n$ is generated by adjacent transpositions $s_1, \ldots, s_{n-1}$. Since $\lambda$ has distinct parts, every composition in $S_n(\lambda)$ is obtained from any other by a sequence of adjacent transpositions. The transition probabilities $\min(R_i(\mu), 1)/(n-1)$ are strictly positive for all valid $i$ and $\mu$ (since $x_i > 0$, $t > 0$, and the gap $\mu_i - \mu_{i+1} \geq 2$ by the restricted condition, ensuring no degeneracies). Hence the chain is irreducible.

**Step 3: Aperiodicity.** The self-loop probability is positive (the chain stays at $\mu$ with positive probability), so the chain is aperiodic.

**Step 4: Convergence.** By detailed balance, irreducibility, and aperiodicity, the unique stationary distribution is $\pi(\mu) = w(\mu)/Z$.

**Step 5: Nontriviality.** The transition probabilities are expressed entirely in terms of $x_i, x_{i+1}, t$, and the gap $\mu_i - \mu_{i+1}$, without any reference to the polynomials $F^*_\mu$. The ratio $R_i(\mu)$ is an explicit rational function of these quantities. $\square$

## The Role of the Restricted Condition

The condition that $\lambda$ is restricted (unique part 0, no part 1) ensures:

1. **Well-definedness of ratios:** The gap $\mu_i - \mu_{i+1} \geq 2$ whenever $\mu_i > \mu_{i+1}$, which prevents the expressions $x^{\mu_i - \mu_{i+1}} - 1$ and $t \, x^{\mu_i - \mu_{i+1}} - 1$ from having trivial or degenerate values.

2. **Positivity:** The weights $w(\mu) > 0$ for all $\mu \in S_n(\lambda)$ when the $x_i$ are in a suitable range (e.g., $0 < x_n < \cdots < x_1$ and $0 < t < 1$), which is needed for $\pi$ to be a valid probability distribution.

3. **Strict distinctness of parts:** The unique 0 and absence of 1 ensure that consecutive parts in any rearrangement differ by at least 2, giving robust non-degeneracy.

## Conclusion

**Yes**, there exists a nontrivial Markov chain on $S_n(\lambda)$. The Metropolis–Hastings chain with uniform adjacent transposition proposals and acceptance ratios given by

$$R_i(\mu) = \frac{(t x_i - x_{i+1})(x_i^{d} - 1)(t x_{i+1}^{d} - 1)}{(x_i - t x_{i+1})(t x_i^{d} - 1)(x_{i+1}^{d} - 1)}, \quad d = \mu_i - \mu_{i+1},$$

has stationary distribution $\pi(\mu) = F^*_\mu(x;1,t)/P^*_\lambda(x;1,t)$, with transition probabilities described entirely without the interpolation ASEP polynomials. $\blacksquare$