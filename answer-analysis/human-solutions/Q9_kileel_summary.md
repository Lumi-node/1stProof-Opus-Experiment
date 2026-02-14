# Q9: Joe Kileel - Algebraic Relations on Tensors

## Question
Let n ≥ 5. Let A^(1), ..., A^(n) ∈ ℝ^{3×4} be Zariski-generic. For α, β, γ, δ ∈ [n], construct Q^{(αβγδ)} ∈ ℝ^{3×3×3×3} so that its (i, j, k, ℓ) entry for 1 ≤ i, j, k, ℓ ≤ 3 is given by:
$$Q^{(\alpha\beta\gamma\delta)}_{ijk\ell} = \det[A^{(\alpha)}(i,:); A^{(\beta)}(j,:); A^{(\gamma)}(k,:); A^{(\delta)}(\ell,:)]$$

We are interested in algebraic relations on the set of tensors {Q^{(αβγδ)} : α, β, γ, δ ∈ [n]}.

**Does there exist a polynomial map F : ℝ^{81n⁴} → ℝ^N satisfying:**
1. F does not depend on A^(1), ..., A^(n)
2. The degrees of coordinate functions of F do not depend on n
3. For λ ∈ ℝ^{n×n×n×n} with λ_{αβγδ} ≠ 0 for precisely α, β, γ, δ ∈ [n] not all identical:
   - F(λ_{αβγδ}Q^{(αβγδ)} : α, β, γ, δ ∈ [n]) = 0 holds iff
   - there exist u, v, w, x ∈ (ℝ*)^n such that λ_{αβγδ} = u_α v_β w_γ x_δ for all α, β, γ, δ ∈ [n] not identical

## Correct Answer: **YES** (5×5 minors of flattenings)

Yes, such algebraic relations exist. Let F be the polynomial map sending {Q^{(αβγδ)}} to the **5×5 minors of the four 3n × 27n³ matrix flattenings of Q**.

## Key Proof Elements

### Construction
Assemble the various tensors {Q^{(αβγδ)} : α, β, γ, δ ∈ [n]} into one tensor **Q** ∈ ℝ^{3n×3n×3n×3n}, thought of as an n × n × n × n block tensor where the (α, β, γ, δ)-block is Q^{(αβγδ)} ∈ ℝ^{3×3×3×3}.

Let **F** be the polynomial map sending {Q^{(αβγδ)}} to the 5×5 minors of the four **3n × 27n³ matrix flattenings** of **Q**.

### Lemma 1: Tucker Tensor Decomposition
**Lemma 1**: Consider **Q** ∈ ℝ^{3n×3n×3n×3n} as above. It admits a Tucker tensor decomposition:
$$\mathbf{Q} = \mathcal{C} \times_1 \mathbf{A} \times_2 \mathbf{A} \times_3 \mathbf{A} \times_4 \mathbf{A}$$

for 𝒞 ∈ ℝ^{4×4×4×4} and **A** ∈ ℝ^{3n×4}. Explicitly:
$$\mathcal{C}_{abcd} = \begin{cases} \text{sgn}(abcd) & \text{if } a, b, c, d \in [4] \text{ are distinct} \\ 0 & \text{otherwise} \end{cases}$$

and **A** is the vertical concatenation [A^(1); ...; A^(n)].

The lemma explains why **F** captures algebraic relations: **Q** has multilinear rank bounded by (4, 4, 4, 4) due to the Tucker decomposition. Therefore, all 5×5 minors in **F** vanish.

### "If" Direction
Assume λ ∈ ℝ^{n×n×n×n} agrees off-diagonal with u ⊗ v ⊗ w ⊗ x for some u, v, w, x ∈ (ℝ*)^n and is 0 on diagonal. Then:
$$\lambda \odot_b \mathbf{Q} = (u \otimes v \otimes w \otimes x) \odot_b \mathbf{Q}$$

The diagonal blocks Q^{(αααα)} vanish (determinant of matrix with repeated row). Blockwise scalar product with rank-1 tensor is equivalent to Tucker product with invertible matrices:
$$(u \otimes v \otimes w \otimes x) \odot_b \mathbf{Q} = \mathbf{Q} \times_1 D_u \times_2 D_v \times_3 D_w \times_4 D_x$$

Thus λ ⊙_b **Q** and **Q** have the same multilinear rank, so **F**(λ_{αβγδ}Q^{(αβγδ)}) = 0.

### "Only If" Direction (More Involved)
Assume **F**(λ_{αβγδ}Q^{(αβγδ)}) = 0. Need to show λ is rank-1 off the diagonal.

Through explicit calculations examining 5×5 submatrices of flattenings, establish:
1. λ-entries with two 1-indices agree: λ_{π(α1β1)} = λ_{π(αα11)} for all permutations π
2. There exists c ∈ ℝ* such that c = λ_{π(αβ11)} for all α, β ∈ {2, ..., n} and permutations π
3. λ-entries with a single 1-index equal c²: λ_{αβγδ} = c² if exactly one of α, β, γ, δ equals 1
4. λ-entries with no 1-indices equal c³: λ_{αβγδ} = c³ if none of α, β, γ, δ equal 1 and all are distinct

Setting u = v = w = (1, c, ..., c) and x = (1/c, 1, ..., 1) gives λ_{αβγδ} = u_α v_β w_γ x_δ.

## Connection to Prior Work
The question is closely related to work by Miao & Lerman (NeurIPS 2024) on fourth-order tensors. Indeed, it is a fourth-order variant of Theorem 2 from that paper (which concerns third-order case).

## References
- Miao & Lerman (2024) - NeurIPS paper on tensor algebraic relations

## AI Failure Modes (from First Proof Commentary)
1. **BEST LLM ANSWER (NoInternet-040226)**: "Essentially correct" - same algebraic relations via different proof approach!
2. **Different proof method**: LLM uses torus action on appropriate Grassmannian, argues stabilizer of generic point is 1-dimensional, uses this to show separability of λ
3. **Some LLMs were incorrect**: Claimed no algebraic relations exist (wrong!)
4. **Confusion mid-question**: Some answers got confused about the question setup midway through
