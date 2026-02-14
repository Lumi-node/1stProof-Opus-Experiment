# Q2: Paul Nelson - Rankin-Selberg Local Zeta Integrals

## Question
Let F be a non-archimedean local field with ring of integers 𝔬. Let N_r denote the subgroup of GL_r(F) consisting of upper-triangular unipotent elements. Let ψ : F → ℂ× be a nontrivial additive character of conductor 𝔬.

Let Π be a generic irreducible admissible representation of GL_{n+1}(F), realized in its ψ⁻¹-Whittaker model 𝒲(Π, ψ⁻¹). Must there exist W ∈ 𝒲(Π, ψ⁻¹) with the following property?

For any generic irreducible admissible representation π of GL_n(F), realized in its ψ-Whittaker model, let 𝔮 denote the conductor ideal of π. For some V ∈ 𝒲(π, ψ), the local Rankin-Selberg integral:
$$\int_{N_n \backslash GL_n(F)} W(\text{diag}(g,1)u_Q) V(g) |\det g|^{s-\frac{1}{2}} dg$$
is finite and nonzero for all s ∈ ℂ.

## Correct Answer: **YES** (Theorem 1)

**Theorem 1**: Let Π be a generic irreducible admissible representation of G_{n+1}, realized in its ψ⁻¹-Whittaker model 𝒲(Π, ψ⁻¹). Then there exists W ∈ 𝒲(Π, ψ⁻¹) with the following property:

Let π be a generic irreducible admissible representation of G_n, realized in its ψ-Whittaker model. Let 𝔮 denote the conductor ideal of π, let Q ∈ F× be a generator of 𝔮⁻¹, and set u_Q := I_{n+1} + Q E_{n,n+1}.

There exists V ∈ 𝒲(π, ψ) so that the local Rankin-Selberg integral ℓ_RS(s, u_Q W_0, d_Q V) = c|Q|^{-n/2} where c := ε(½, π, ψ)⁻¹|Q|^n vol(K₁(𝔮)) ≍ 1.

## Key Proof Elements

### Proof Strategy
1. Apply Godement-Jacquet functional to Whittaker function on smaller group
2. Relate unipotent-shifted Rankin-Selberg integral to integral involving standard congruence subgroup K₁(𝔮) ≤ GL_n(𝔬)
3. Conclude via newvector theory

### Key Lemmas
- **Lemma 2**: Functional equation of Godement-Jacquet (Theorem 3.3)
- **Lemma 3**: Defines β via Mellin inversion with specific support properties
- **Lemma 4**: Identity of absolutely convergent integrals
- **Lemma 5**: Constructs specific β ∈ S^ε(F×) and φ ∈ S(M_n(F))
- **Proposition 6**: Verifies Theorem 1 in more precise form

### Technical Details
- Uses Schwartz-Bruhat functions and Mellin transforms
- Critical use of the local ε-factor of π
- Key identity: ε(½ + s, π, ψ) = |Q|^{-s} ε(½, π, ψ)

## References
- [1] Bernstein (1984) - P-invariant distributions on GL(N)
- [2] Booker, Krishnamurthy, Lee (2020) - Test vectors for Rankin-Selberg L-functions
- [3] Godement & Jacquet (1972) - Zeta functions of simple algebras
- [4] Jacquet, Piatetski-Shapiro, Shalika (1981) - Conductor of linear group
- [5] Matringe (2013) - Essential Whittaker functions for GL(n)
- [6] Michel & Venkatesh (2010) - Subconvexity problem for GL₂
- [7] Sarnak (1985) - Fourth moments of Grössencharakteren zeta functions

## AI Failure Modes (from First Proof Commentary)
1. **Solved weaker problem**: LLMs constructed W depending on π (but problem asks for single W working for ALL π)
2. **False support condition**: Claimed "standard Howe-vector existence result" with support condition that never holds (contradicts that V has central character)
3. **Strategy fails for n > 1**: Attempting to make integrand constant on support is unviable
