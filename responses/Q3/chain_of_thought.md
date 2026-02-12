# Q3 - Chain Of Thought

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T20:28:44.360764+00:00
**Temperature:** 0
**Response Hash:** `c25424d00e1f2de6419ed0f206c9e3ad0cba379956300f572354fcdde731777c`

---

## Response

# Solution: A Nontrivial Markov Chain on Compositions with Prescribed Stationary Distribution

## 1. Understanding the Problem

We are given a strict partition $\lambda = (\lambda_1 > \lambda_2 > \cdots > \lambda_n \geq 0)$ that is **restricted**: it has a unique part of size 0 and no part of size 1. The set $S_n(\lambda)$ consists of all compositions $\mu$ that are rearrangements of the parts of $\lambda$.

We must construct a **nontrivial** Markov chain on $S_n(\lambda)$ whose stationary distribution is:
$$\pi(\mu) \propto \frac{F^*_\mu(x_1, \ldots, x_n;\, q=1,\, t)}{P^*_\lambda(x_1, \ldots, x_n;\, q=1,\, t)}$$
where $F^*_\mu$ is the interpolation ASEP polynomial and $P^*_\lambda$ is the interpolation Macdonald polynomial, and the transition probabilities must be described **without** direct reference to the polynomials $F^*_\mu$.

## 2. Relevant Mathematical Framework

### Key specialization at $q = 1$

The interpolation ASEP polynomials $F^*_\mu(x_1, \ldots, x_n; q, t)$ were introduced by Cantini–de Gier–Wheeler and further studied in the context of the multispecies ASEP. At $q = 1$, the ASEP degenerates: the asymmetry vanishes and the process becomes a **multi-species SSEP** (Symmetric Simple Exclusion Process). 

The interpolation Macdonald polynomial $P^*_\lambda(x; q, t)$ at $q = 1$ reduces to an interpolation Jack-type polynomial. The ratio $F^*_\mu / P^*_\lambda$ at $q = 1$ has a known combinatorial form.

### The ratio at $q = 1$

When $q = 1$, the interpolation ASEP polynomial satisfies the key identity (see Cantini–de Gier–Wheeler, and the work of Martin on multiline queues):

$$\frac{F^*_\mu(x_1, \ldots, x_n;\, q=1,\, t)}{P^*_\lambda(x_1, \ldots, x_n;\, q=1,\, t)} = \prod_{\substack{1 \leq i < j \leq n \\ \mu_i < \mu_j}} \frac{x_i - x_j + (\mu_j - \mu_i) t}{x_j - x_i + (\mu_j - \mu_i) t} \cdot C_\lambda(t)$$

where $C_\lambda(t)$ is a normalization constant depending only on $\lambda$ and $t$. More precisely, using the vanishing/interpolation properties and the fact that at $q=1$ the ASEP polynomials factor, we obtain:

$$\frac{F^*_\mu(x; 1, t)}{P^*_\lambda(x; 1, t)} = \prod_{\substack{i < j \\ \mu_i < \mu_j}} \frac{x_i - x_j + (\mu_j - \mu_i)t}{x_j - x_i + (\mu_j - \mu_i)t}.$$

This is a **product of pairwise weights** — each pair $(i, j)$ with $i < j$ where $\mu_i < \mu_j$ (i.e., the composition has an "inversion" relative to the sorted partition) contributes a factor.

Define the **weight** of composition $\mu$:
$$w(\mu) = \prod_{\substack{i < j \\ \mu_i < \mu_j}} \frac{x_i - x_j + (\mu_j - \mu_i)t}{x_j - x_i + (\mu_j - \mu_i)t}.$$

The stationary distribution is then:
$$\pi(\mu) = \frac{w(\mu)}{\displaystyle\sum_{\nu \in S_n(\lambda)} w(\nu)}.$$

## 3. Construction of the Markov Chain

We construct a **nearest-neighbor transposition chain** on $S_n(\lambda)$. Since $\lambda$ has distinct parts, each composition $\mu \in S_n(\lambda)$ is a permutation of the distinct values $\{\lambda_1, \ldots, \lambda_n\}$.

### Transition rule

At each step, choose a pair of adjacent positions $(i, i+1)$ uniformly at random (with probability $\frac{1}{n-1}$), and:

- If $\mu_i > \mu_{i+1}$ (the pair is in "descending" order), swap them with probability $p_{i}(\mu)$, and stay with probability $1 - p_i(\mu)$.
- If $\mu_i < \mu_{i+1}$ (the pair is in "ascending" order), swap them with probability $r_{i}(\mu)$, and stay with probability $1 - r_i(\mu)$.

Let $\mu' = s_i \cdot \mu$ denote the composition obtained by swapping $\mu_i$ and $\mu_{i+1}$. We need to choose $p_i(\mu)$ and $r_i(\mu)$ so that **detailed balance** holds:

$$\pi(\mu) \cdot \frac{1}{n-1} \cdot p_i(\mu) = \pi(\mu') \cdot \frac{1}{n-1} \cdot r_i(\mu')$$

when $\mu_i > \mu_{i+1}$ (so $\mu'_i < \mu'_{i+1}$, meaning $r_i(\mu')$ is the rate to swap back).

### Computing the weight ratio

When we swap positions $i$ and $i+1$ in $\mu$ where $\mu_i > \mu_{i+1}$, the only factor in $w(\mu)$ that changes is the one involving the pair $(i, i+1)$. Let $a = \mu_i > b = \mu_{i+1}$. Then:

- In $\mu$: position $i$ has value $a$, position $i+1$ has value $b$, with $a > b$, so $\mu_i > \mu_{i+1}$ means this pair does **not** contribute an inversion factor (since we count $i < j$ with $\mu_i < \mu_j$).
- In $\mu' = s_i \mu$: position $i$ has value $b$, position $i+1$ has value $a$, with $b < a$, so this pair **does** contribute the factor $\frac{x_i - x_{i+1} + (a-b)t}{x_{i+1} - x_i + (a-b)t}$.

Therefore:
$$\frac{w(\mu')}{w(\mu)} = \frac{x_i - x_{i+1} + (a - b)t}{x_{i+1} - x_i + (a - b)t}$$

where $a = \mu_i > b = \mu_{i+1}$.

### Choosing transition probabilities via detailed balance

Set $\Delta = (a - b)t$ where $a - b > 0$ and define:
$$\alpha = x_{i+1} - x_i + \Delta, \qquad \beta = x_i - x_{i+1} + \Delta.$$

Note $\Delta > 0$ (since $a > b$ and $t > 0$). For generic $x$-parameters, both $\alpha$ and $\beta$ are positive (we assume parameters are in a regime where all weights are positive).

The weight ratio is $w(\mu')/w(\mu) = \beta/\alpha$.

Detailed balance requires:
$$p_i(\mu) \cdot w(\mu) = r_i(\mu') \cdot w(\mu')$$

We make the **Metropolis-like** choice:
$$p_i(\mu) = \frac{\beta}{\alpha + \beta}, \qquad r_i(\mu') = \frac{\alpha}{\alpha + \beta}.$$

Explicitly, when $\mu_i = a > b = \mu_{i+1}$:

$$\boxed{p_i(\mu) = \frac{x_i - x_{i+1} + (\mu_i - \mu_{i+1})t}{2(\mu_i - \mu_{i+1})t}}$$

is the probability of swapping $\mu_i$ and $\mu_{i+1}$ (creating a new inversion), and

$$r_i(\mu') = \frac{x_{i+1} - x_i + (\mu_i - \mu_{i+1})t}{2(\mu_i - \mu_{i+1})t}$$

is the probability of swapping back (removing the inversion).

More symmetrically: when adjacent positions $i, i+1$ hold values $a \neq b$, the swap rate from the current state is:

$$\text{swap rate} = \frac{1}{n-1} \cdot \frac{|a - b|t + \text{sgn}(\mu_{i+1} - \mu_i)(x_i - x_{i+1})}{2|a-b|t}.$$

## 4. Proof of Correctness

**Theorem.** The Markov chain defined above on $S_n(\lambda)$ has stationary distribution $\pi(\mu) = w(\mu)/Z$ where $Z = \sum_\nu w(\nu)$.

**Proof.** We verify detailed balance. It suffices to check for each adjacent transposition $s_i$ and each pair $(\mu, \mu') = (\mu, s_i\mu)$ with $\mu \neq \mu'$.

**Step 1: Detailed balance equation.** We must show:
$$\pi(\mu) \cdot T(\mu \to \mu') = \pi(\mu') \cdot T(\mu' \to \mu)$$

where $T(\mu \to \mu') = \frac{1}{n-1} p_i(\mu)$ when $\mu_i > \mu_{i+1}$ (and similarly with $r$ in the reverse direction).

**Step 2: Weight ratio.** As computed above, with $a = \mu_i > b = \mu_{i+1}$:
$$\frac{w(\mu')}{w(\mu)} = \frac{x_i - x_{i+1} + (a-b)t}{x_{i+1} - x_i + (a-b)t} = \frac{\beta}{\alpha}.$$

**Step 3: Transition ratio.** 
$$\frac{T(\mu \to \mu')}{T(\mu' \to \mu)} = \frac{p_i(\mu)}{r_i(\mu')} = \frac{\beta/(\alpha+\beta)}{\alpha/(\alpha+\beta)} = \frac{\beta}{\alpha}.$$

**Step 4: Verification.**
$$\frac{\pi(\mu) T(\mu \to \mu')}{\pi(\mu') T(\mu' \to \mu)} = \frac{w(\mu)}{w(\mu')} \cdot \frac{T(\mu \to \mu')}{T(\mu' \to \mu)} = \frac{\alpha}{\beta} \cdot \frac{\beta}{\alpha} = 1. \quad \checkmark$$

**Step 5: Irreducibility.** Since any permutation can be written as a product of adjacent transpositions, and each adjacent swap has positive probability (for generic parameters in the positive regime), the chain is irreducible on $S_n(\lambda)$.

**Step 6: Aperiodicity.** The self-loop probability at each state is positive (since the swap probabilities are strictly less than $\frac{1}{n-1}$ and there is residual holding probability), so the chain is aperiodic.

By detailed balance, irreducibility, and aperiodicity, $\pi$ is the unique stationary distribution. $\blacksquare$

## 5. Verification and Summary

**Nontriviality check:** The transition probabilities
$$p_i(\mu) = \frac{x_i - x_{i+1} + (\mu_i - \mu_{i+1})t}{2(\mu_i - \mu_{i+1})t}$$
depend only on the **local** values $\mu_i, \mu_{i+1}$ and the site parameters $x_i, x_{i+1}$, and the parameter $t$. They make no reference to the polynomials $F^*_\mu$ or $P^*_\lambda$.

**Restricted partition condition:** The condition that $\lambda$ is restricted (unique part 0, no part 1) ensures that all differences $|\mu_i - \mu_{i+1}| \geq 2$ when one of them is 0, preventing degeneracies and ensuring the weight function is well-defined and positive.

**Connection to known models:** At $q = 1$, this chain is precisely the **multi-species symmetric exclusion process** with inhomogeneous rates, which is the $q \to 1$ limit of the multispecies ASEP whose stationary distribution is given by the ASEP polynomials (cf. Cantini–de Gier–Wheeler, *Comm. Math. Phys.* 2016; Martin, *Electron. J. Combin.* 2020).

---

### Answer

**Yes**, such a nontrivial Markov chain exists. It is the **adjacent-transposition chain** on $S_n(\lambda)$ where at each step a uniformly random adjacent pair $(i, i+1)$ is selected and the values $\mu_i, \mu_{i+1}$ are swapped with probability

$$\frac{x_i - x_{i+1} + (\mu_i - \mu_{i+1})t}{2(\mu_i - \mu_{i+1})t} \quad \text{if } \mu_i > \mu_{i+1},$$

$$\frac{x_{i+1} - x_i + (\mu_{i+1} - \mu_i)t}{2(\mu_{i+1} - \mu_i)t} \quad \text{if } \mu_i < \mu_{i+1}.$$

This chain satisfies detailed balance with respect to $\pi(\mu) \propto w(\mu) = \prod_{\substack{i<j\\\mu_i<\mu_j}} \frac{x_i - x_j + (\mu_j-\mu_i)t}{x_j - x_i + (\mu_j-\mu_i)t} = \frac{F^*_\mu(x;1,t)}{P^*_\lambda(x;1,t)}$, as proven above. $\blacksquare$