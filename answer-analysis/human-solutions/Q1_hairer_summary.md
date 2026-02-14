# Q1: Martin Hairer - Φ⁴₃ Measure Quasi-Shift Invariance

## Question
Let 𝕋³ be the three dimensional unit size torus and let μ be the Φ⁴₃ measure on the space of distributions 𝒟'(𝕋³). Let ψ : 𝕋³ → ℝ be a smooth function that is not identically zero and let T_ψ : 𝒟'(𝕋³) → 𝒟'(𝕋³) be the shift map given by T_ψ(u) = u + ψ.

**Are the measures μ and T*_ψμ equivalent?** (Equivalence means having the same null sets)

## Correct Answer: **FALSE** (Mutually Singular)

The statement is **false**. For any smooth function ψ ≢ 0 and any choice of parameters (mass and coupling constant, provided the latter is non-zero), the measures μ and T*_ψμ are **mutually singular**.

## Key Proof Elements

### Main Theorem (Section 4)
The proof relies on:
1. **Proposition 4.1**: There exists a stationary process v almost surely continuous in time with values in C^(1-2κ)(𝕋^d) such that u = ι - ψ + v is stationary with fixed time distribution equal to μ.

2. **Key Observation**: The event B^γ (defined using Wick products and renormalization constants) has μ(B^γ) = 1 and (T*_ψμ)(B^γ) = 0.

3. **Technical Results**:
   - Lemma 4.2: Shows certain Wick products converge to 0
   - Lemma 4.3: Shows c_{N,2} ≳ log N (diverges logarithmically)

### Why the Heuristic Fails
A tempting but **incorrect** heuristic is to think of μ as having density with respect to "Lebesgue measure on 𝒟'" proportional to:
$$\exp\left(-\int_{\mathbb{T}^3} \left(\frac{1}{2}|\nabla\Phi(x)|^2 + \frac{1}{4}|\Phi(x)|^4 - \frac{C}{2}|\Phi(x)|^2\right) dx\right)$$

This fails because:
1. Φ³ - 3c₁Φ and Φ² - c₁ cause this "density" to diverge
2. The sequence μ_n = exp(-f_n)ν with f_n failing to converge doesn't imply μ_n → μ

## References
- [CC18] Catellier & Chouk (2018) - Paracontrolled distributions
- [EW24] Esquivel & Weber (2024) - A priori bounds for Φ⁴ model
- [GIP15] Gubinelli, Imkeller, Perkowski (2015) - Paracontrolled distributions
- [Gli68] Glimm (1968) - Original Φ⁴ theory in 3D
- [Hai14] Hairer (2014) - Theory of regularity structures
- [HKN24] Hairer, Kusuoka, Nagoji (2024) - Singularity of solutions to singular SPDEs
- [HM18] Hairer & Matetski (2018) - Discretisations of rough stochastic PDEs

## AI Failure Modes (from First Proof Commentary)
1. **GPT-Pro quoted unpublished note**: Simply quoted a rough sketch from author's homepage claiming it was a detailed proof
2. **Wrong assumption**: LLMs assumed Φ⁴₃ measure is equivalent to free field measure (FALSE!)
3. **Incorrect deduction**: From the wrong assumption, LLMs correctly deduced quasi-invariance (but this is wrong because the premise is wrong)
