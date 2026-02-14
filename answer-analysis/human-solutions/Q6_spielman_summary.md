# Q6: Daniel Spielman - ε-Light Sets Existence

## Question
For a graph G = (V, E), let G_S = (V, E(S, S)) denote the subgraph with only edges between vertices in S. Let L be the Laplacian of G and L_S be the Laplacian of G_S.

A set of vertices S is **ε-light** if the matrix εL - L_S is positive semidefinite.

**Does there exist a constant c > 0 so that for every graph G and every ε between 0 and 1, V contains an ε-light subset S of size at least cε|V|?**

## Correct Answer: **YES** (c = 1/42)

**Lemma 0.1**: For every weighted graph G = (V, E, w) with n vertices, and for every 0 < ε < 1, there is an S ⊆ V of size at least **εn/42** so that εL ⪰ L_S.

## Key Proof Elements

### Proof Strategy
Build S greedily: start with singleton, add one vertex at a time while maintaining bounds on:
1. A modification of the BSS barrier function (upper barrier)
2. The sum of leverage scores of edges between S and V \ S

### Key Definitions
- **Leverage score**: ℓ(s,t) = w(s,t)(δ_s - δ_t)^T L^†(δ_s - δ_t)
- **Modified notation**:
  - L̃_S = L^{†/2} L_S L^{†/2}
  - L̃_{S,T} = L^{†/2} L_{S,T} L^{†/2}
  - L̃_{S,t} = L^{†/2} L_{S,{t}} L^{†/2}
- **Constants**: δ = 21/n, φ = n/21, σ = ⌊εn/42⌋

### Modified BSS Barrier Function
$$\Phi^u_σ(A) := \sum_{i=1}^σ \frac{1}{u - λ_i}$$

(Only sums over largest σ eigenvalues, unlike original BSS which sums all)

### Core Lemmas
**Lemma 1.2**: If |S| ≤ σ, ℓ(S) ≤ 4|S|, and Φ^u_σ(S) ≤ φ, then there is a t ∉ S such that:
$$\Phi^{u+δ}_σ(S \cup \{t\}) \leq φ \quad \text{and} \quad ℓ(S \cup \{t\}) \leq ℓ(S) + 4$$

**Lemma 2.1**: For more than half the t ∉ S: ℓ(S ∪ {t}) ≤ ℓ(S) + 4

**Claim 2.2**: Σ_{t∈T} ℓ(t, T) ≤ 2(|T| - 1)

**Proposition 2.3**: Properties of Tr_σ (modified trace summing largest σ eigenvalues):
- Tr_σ(A) = max_U Tr(UAU^T) over orthogonal rank-σ matrices
- Tr_σ(AB) = Tr_σ(BA)
- Tr_σ(AB) ≥ 0 for A, B positive semidefinite

**Lemma 2.4**: If Φ^u_σ(A) < ∞ and condition (2) holds, then Φ^{u+δ}_σ(A + B) ≤ Φ^u_σ(A)

**Lemma 2.5**: Under conditions, for at least half the t ∉ S: U(S, t) < 1

**Claim 2.6**: Σ_{t∉S} Tr_σ(((u+δ)Π_S - L̃_S)^p L̃_{S,t}) ≤ Tr_σ(M^p)

**Claim 2.7**: Φ^u_σ(S) - Φ^{u+δ}_σ(S) ≥ δ Tr_σ(M^{-2})

### Proof of Lemma 0.1
Set u_0 = ε/2, S_0 = {v_0} for arbitrary v_0 ∈ V.

By applying Lemma 1.2 σ times, inductively construct S of σ + 1 vertices such that:
- ℓ(S) ≤ 4σ
- Φ^{u_0+σδ}_σ(S) ≤ φ

This implies all eigenvalues of L̃_S are at most u_0 + σδ = ε/2 + σ(21/n) ≤ ε.

## References
- [BSS12] Batson, Spielman, Srivastava (2012) - Twice-Ramanujan sparsifiers
- [Fan49] Ky Fan (1949) - On a theorem of Weyl
- [HJ12] Horn & Johnson (2012) - Matrix analysis
- [KLP+16] Kyng, Lee, Peng, Sachdeva, Spielman (2016) - Sparsified Cholesky and multigrid solvers
- [LPS15] Lee, Peng, Spielman (2015) - Sparsified Cholesky solvers for SDD linear systems
- [SHS15] De Carli Silva, Harvey, Sato (2015) - Sparse sums of positive semidefinite matrices

## AI Failure Modes (from First Proof Commentary)
1. **Gemini: Vague proof**: Presented very vague explanation that couldn't be turned into correct proof
2. **GPT 5.2 Pro: Couldn't answer**: Asserted it couldn't answer the question
3. **Upper bound only**: GPT instead offered correct upper bound of 1/2 on the constant (if it exists)
