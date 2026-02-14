# Q3: Lauren Williams - Markov Chain on S_n(λ) with Interpolation Polynomials

## Question
Let λ = (λ₁ > ⋯ > λ_n ≥ 0) be a partition with distinct parts. Assume λ is *restricted* (unique part of size 0, no part of size 1).

Does there exist a nontrivial Markov chain on S_n(λ) whose stationary distribution is:
$$\frac{F^*_μ(x_1, \ldots, x_n; q=1, t)}{P^*_λ(x_1, \ldots, x_n; q=1, t)} \quad \text{for } μ \in S_n(λ)$$

where F^*_μ and P^*_λ are the interpolation ASEP polynomial and interpolation Macdonald polynomial, respectively?

**"Nontrivial"** means transition probabilities should NOT be described using F^*_μ directly.

## Correct Answer: **YES** (t-Push TASEP)

The answer is yes. The solution is the **interpolation t-Push TASEP** with content λ.

## Key Proof Elements

### Definition 2.1: Interpolation t-Push TASEP
- States are configurations of particles on a ring labeled by λ₁, ..., λ_n
- State η corresponds to having particle labeled η_j at position j
- A **bell** is attached to each particle
- Transition probabilities p_k and q_k are defined as rational functions in t and x_i

### Transition Rules
**Step 0**: Bell at position j rings with probability P_j

**Step 1**: Particle at position j (say label a) is activated and travels according to t-Push TASEP rules:
- With probability t^(k-1)/[m] moves to k-th of m weaker particles
- Displaces particles in a cascade until vacancy reached

**Step 2**: Particle labeled a := 0 goes to position 1 and travels clockwise:
- Skips site k with probability 1 - p_k if b ≥ a
- Otherwise settles and activates site's particle

### Theorem 2.2
In the interpolation t-Push TASEP with content λ and parameters x = (x₁, ..., x_n) and t, the stationary probability of μ ∈ S_n(λ) is:
$$π^*_λ(μ) = \frac{F^*_μ(x; 1, t)}{P^*_λ(x; 1, t)}$$

### Proof Structure
Uses signed two-line queues from [CMW22] and [BDW25]:
- **Lemma 3.2**: Weight function relationships
- **Lemma 3.3**: For λ with distinct parts, c^κ_μ = Σ wt(Q̄)
- **Theorem 3.4**: Ratio identities at q = 1
- **Corollary 3.5**: F^*_ρ(x; 1, t) = F^*_η(x; 1, t) · e^*_k(x; t)
- **Proposition 3.6**: Transition probability formulas
- **Proposition 3.7**: If λ is restricted, ℙ(μ, ν) = Σ (a^μ_ρ c^ρ_ν / e^*_{n-1})

## References
- [AMW25] Ayyer, Martin, Williams (2025) - Inhomogeneous t-PushTASEP and Macdonald polynomials at q = 1
- [AS19] Alexandersson & Sawhney (2019) - Properties of non-symmetric Macdonald polynomials
- [BDW25] Ben Dali & Williams (2025) - Combinatorial formula for Interpolation Macdonald polynomials
- [CMW22] Corteel, Mandelshtam, Williams (2022) - Multiline queues via exclusion process
- [Doł17] Dołęga (2017) - Strong factorization property of Macdonald polynomials

## AI Failure Modes (from First Proof Commentary)
1. **Used trivial Metropolis-Hastings**: This algorithm can produce ANY desired stationary distribution by design
2. **Replaced interpolation polynomials**: Some LLMs substituted regular ASEP/Macdonald polynomials (different problem!)
3. **Signed multiline queue formula**: Some used Ben Dali-Williams equivalent formula (still considered trivial variant)
