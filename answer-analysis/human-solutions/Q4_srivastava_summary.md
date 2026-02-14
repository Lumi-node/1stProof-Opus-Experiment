# Q4: Nikhil Srivastava - Finite Free Stam Inequality

## Question
Let p(x) and q(x) be two monic polynomials of degree n:
$$p(x) = \sum_{k=0}^n a_k x^{n-k}, \quad q(x) = \sum_{k=0}^n b_k x^{n-k}$$

where a₀ = b₀ = 1. Define p ⊞_n q(x) with coefficients:
$$c_k = \sum_{i+j=k} \frac{(n-i)!(n-j)!}{n!(n-k)!} a_i b_j$$

For monic polynomial p(x) = ∏_{i≤n}(x - λ_i), define:
$$\Phi_n(p) := \sum_{i \leq n} \left(\sum_{j \neq i} \frac{1}{\lambda_i - \lambda_j}\right)^2$$

and Φ_n(p) := ∞ if p has a multiple root.

**Is it true that for monic real-rooted polynomials of degree n:**
$$\frac{1}{\Phi_n(p ⊞_n q)} \geq \frac{1}{\Phi_n(p)} + \frac{1}{\Phi_n(q)}$$

## Correct Answer: **TRUE** (Theorem 0.1)

**Theorem 0.1**: Let p(x) and q(x) be any two monic real-rooted polynomials of degree n. Then:
$$\frac{1}{\Phi_n(p ⊞_n q)} \geq \frac{1}{\Phi_n(p)} + \frac{1}{\Phi_n(q)}$$

## Key Proof Elements

### Preliminaries
- **Finite free convolution** ⊞_n preserves real-rootedness [Wal22]
- Induces map Ω_{⊞_n}: ℝⁿ × ℝⁿ → ℝⁿ on root vectors
- Key properties (Proposition 1.1):
  - Additivity: m₁(γ) = m₁(α) + m₁(β) and Var(γ) = Var(α) + Var(β)
  - Commutation with translation

### Finite Free Fisher Information
Define the **finite free score vector** 𝒥_n(α) ∈ (ℝ ∪ {∞})ⁿ:
$$\mathscr{J}_n(\alpha) := \left(\sum_{j:j \neq i} \frac{1}{\alpha_i - \alpha_j}\right)_{i=1}^n$$

Then Φ_n(p) := ‖𝒥_n(α)‖² (finite free Fisher information)

### Lemma 1.1: Score Vectors as Derivatives
For p(x) with simple roots, α'(0) = ½ p''(α_i)/p'(α_i), which equals 𝒥_n(α).

### Three-Step Proof
**Step 1**: Jacobians and score vectors
- Observation 2.1: J_{⊞_n}(a𝒥_n(α), b𝒥_n(β)) = (a+b)𝒥_n(γ)

**Step 2**: Understanding J_{⊞_n} (the key step)
- **Proposition 2.1**: If u, v ∈ ℝⁿ are orthogonal to 1_n, then ‖J_{⊞_n}(u,v)‖² ≤ ‖u‖² + ‖v‖²
- **Lemma 2.2** (Hessian): w*J_{⊞_n}J*_{⊞_n}w = w*(I_n ⊕ I_n - Σγ_i H^{(i)}_{⊞_n})w for w ∈ 𝒱
- **Corollary 2.1**: Σc_i H^{(i)}_{⊞_n} is PSD for c_i = γ_i (uses Bauschke et al. theorem on hyperbolic polynomials)

**Step 3**: Proof à la Blachman
Choosing a = 1/‖𝒥_n(α)‖² and b = 1/‖𝒥_n(β)‖²:
$$\left(\frac{1}{\|\mathscr{J}_n(\alpha)\|^2} + \frac{1}{\|\mathscr{J}_n(\beta)\|^2}\right)^2 \|\mathscr{J}_n(\gamma)\|^2 \leq \frac{1}{\|\mathscr{J}_n(\alpha)\|^2} + \frac{1}{\|\mathscr{J}_n(\beta)\|^2}$$

This gives the claimed inequality.

## References
- [BGLS01] Bauschke, Güler, Lewis, Sendov (2001) - Hyperbolic polynomials and convex analysis
- [Bla65] Blachman (1965) - Convolution inequality for entropy powers
- [MSS22] Marcus, Spielman, Srivastava (2022) - Finite free convolutions of polynomials
- [Nui68] Nuij (1968) - A note on hyperbolic polynomials
- [Wal22] Walsh (1922) - On the location of roots

## AI Failure Modes (from First Proof Commentary)
1. **Only n ≤ 3 attempted**: Most LLMs only tried small cases
2. **Failed residue calculus**: GPT 5.2 Pro (no internet) attempted general n≥4 but failed
3. **Wrong score function approach**: LLM tried random matrix model for r(x) = p ⊞_n q(x)
4. **Missed key property**: Failed to exploit that ⊞_n preserves real roots (crucial for inequality)
