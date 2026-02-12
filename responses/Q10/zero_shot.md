# Q10 - Zero Shot

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T23:14:03.512125+00:00
**Temperature:** 0
**Response Hash:** `b31a3d342ae1b0af4cd10d5542393aa0813b63871d9f63153120e55525aab023`

---

## Response

# Efficient Preconditioned Conjugate Gradient Solver for the Mode-k Subproblem

## Problem Setup

We consider the mode-$k$ subproblem arising in unaligned tensor decomposition with missing entries:

$$\left[(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S} \mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K}) + \lambda (\mathbf{I}_r \otimes \mathbf{K})\right] \text{vec}(\mathbf{W}) = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

where:
- $\mathbf{K} \in \mathbb{R}^{N \times q}$ is a kernel/basis matrix (with $q \ll N$),
- $\mathbf{Z} \in \mathbb{R}^{p \times r}$ encodes factor interactions,
- $\mathbf{S} \in \mathbb{R}^{Np \times Np}$ (or structured variant) is a sparse diagonal sampling/masking operator encoding observed entries,
- $\mathbf{W} \in \mathbb{R}^{q \times r}$ is the unknown coefficient matrix,
- $\lambda > 0$ is a regularization parameter,
- $n$ is the number of observed entries, and $n, r < q \ll N$.

The key constraint is $n, r < q \ll N$: we must avoid any computation that scales as $O(N)$ or worse in the dominant cost.

## 1. System Structure and Direct Solution Obstacles

Denote the system as $\mathbf{A} \, \mathbf{w} = \mathbf{b}$ where $\mathbf{w} = \text{vec}(\mathbf{W}) \in \mathbb{R}^{qr}$ and:

$$\mathbf{A} = \underbrace{(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})}_{\mathbf{A}_{\text{data}}} + \underbrace{\lambda(\mathbf{I}_r \otimes \mathbf{K})}_{\mathbf{A}_{\text{reg}}}$$

**Obstacle to direct solution:** The matrix $\mathbf{A} \in \mathbb{R}^{qr \times qr}$. Forming $\mathbf{A}$ explicitly requires computing $(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})$, which naively involves the $Np \times qr$ matrix $\mathbf{Z} \otimes \mathbf{K}$. Since $N \gg q$, forming this product explicitly costs $O(Npqr)$, violating our constraint. Even storing intermediate $N$-dimensional vectors is prohibited.

## 2. Iterative PCG Framework

The Preconditioned Conjugate Gradient (PCG) method solves $\mathbf{A}\mathbf{w} = \mathbf{b}$ iteratively, requiring only:
1. **Matrix-vector products** $\mathbf{v} \mapsto \mathbf{A}\mathbf{v}$,
2. **Preconditioner solves** $\mathbf{v} \mapsto \mathbf{P}^{-1}\mathbf{v}$,
3. **Inner products and vector additions** in $\mathbb{R}^{qr}$.

**PCG Algorithm:**

Given initial guess $\mathbf{w}_0$, preconditioner $\mathbf{P}$:

1. $\mathbf{r}_0 = \mathbf{b} - \mathbf{A}\mathbf{w}_0$, $\mathbf{z}_0 = \mathbf{P}^{-1}\mathbf{r}_0$, $\mathbf{d}_0 = \mathbf{z}_0$
2. For $j = 0, 1, 2, \ldots$ until convergence:
   - $\alpha_j = \frac{\mathbf{r}_j^\top \mathbf{z}_j}{\mathbf{d}_j^\top \mathbf{A}\mathbf{d}_j}$
   - $\mathbf{w}_{j+1} = \mathbf{w}_j + \alpha_j \mathbf{d}_j$
   - $\mathbf{r}_{j+1} = \mathbf{r}_j - \alpha_j \mathbf{A}\mathbf{d}_j$
   - $\mathbf{z}_{j+1} = \mathbf{P}^{-1}\mathbf{r}_{j+1}$
   - $\beta_j = \frac{\mathbf{r}_{j+1}^\top \mathbf{z}_{j+1}}{\mathbf{r}_j^\top \mathbf{z}_j}$
   - $\mathbf{d}_{j+1} = \mathbf{z}_{j+1} + \beta_j \mathbf{d}_j$

The critical component is computing $\mathbf{A}\mathbf{d}$ without $O(N)$ cost.

## 3. Efficient Matrix-Vector Product: $\mathbf{v} \mapsto \mathbf{A}\mathbf{v}$

### 3.1 Decomposition of the Product

For $\mathbf{v} \in \mathbb{R}^{qr}$, we need:

$$\mathbf{A}\mathbf{v} = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})\mathbf{v} + \lambda(\mathbf{I}_r \otimes \mathbf{K})\mathbf{v}$$

**Regularization term** $\lambda(\mathbf{I}_r \otimes \mathbf{K})\mathbf{v}$:

Reshape $\mathbf{v}$ into $\mathbf{V} \in \mathbb{R}^{q \times r}$. Then:
$$(\mathbf{I}_r \otimes \mathbf{K})\mathbf{v} = \text{vec}(\mathbf{K}\mathbf{V})$$

**Key observation:** $\mathbf{K} \in \mathbb{R}^{N \times q}$, so $\mathbf{K}\mathbf{V} \in \mathbb{R}^{N \times r}$ — this is an $O(Nqr)$ operation, violating our constraint!

**Resolution via kernel Gram matrix:** We note that $\mathbf{K}$ typically arises from a kernel/basis representation. If $\mathbf{K}$ has a Gram structure, i.e., we have access to $\mathbf{G} = \mathbf{K}^\top \mathbf{K} \in \mathbb{R}^{q \times q}$ (or $\mathbf{K}$ is defined implicitly through evaluations at observed points only), then the regularization term in the normal equations should be interpreted as acting in the coefficient space. 

**Reinterpretation:** In kernel methods for unaligned data, the matrix $\mathbf{K}$ in the regularizer $(\mathbf{I}_r \otimes \mathbf{K})$ on both sides represents the kernel Gram matrix restricted to basis functions, i.e., $\mathbf{K} \in \mathbb{R}^{q \times q}$ is already the Gram matrix of the $q$ basis functions. Under this standard interpretation (consistent with the right-hand side also having $(\mathbf{I}_r \otimes \mathbf{K})$), we have $\mathbf{K} \in \mathbb{R}^{q \times q}$.

Then $(\mathbf{I}_r \otimes \mathbf{K})\mathbf{v}$ costs $O(q^2 r)$.

### 3.2 Data-Fit Term via Sparsity of $\mathbf{S}$

The operator $\mathbf{S}$ encodes missing entries. For unaligned tensor data, $\mathbf{S}$ is a binary sampling operator: $\mathbf{S}^\top$ selects the $n$ observed entries from the full tensor. Specifically, $\mathbf{S} \in \mathbb{R}^{Np \times n}$ (or equivalently $\mathbf{S}\mathbf{S}^\top$ is a diagonal 0/1 matrix of size $Np$) with only $n$ nonzero diagonal entries.

Let $\Omega = \{(i_\ell, j_\ell)\}_{\ell=1}^n$ be the set of observed index pairs where $i_\ell \in [N]$ indexes the mode-$k$ dimension and $j_\ell \in [p]$ indexes the combined remaining modes. Then:

$$\mathbf{S}\mathbf{S}^\top = \sum_{\ell=1}^n \mathbf{e}_{(i_\ell, j_\ell)} \mathbf{e}_{(i_\ell, j_\ell)}^\top$$

**Step-by-step computation of $(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})\mathbf{v}$:**

**Step 1: Compute $\mathbf{u} = (\mathbf{Z} \otimes \mathbf{K})\mathbf{v}$ at observed entries only.**

Using the Kronecker structure, for the $\ell$-th observed entry at position $(i_\ell, j_\ell)$:

$$[(\mathbf{Z} \otimes \mathbf{K})\mathbf{v}]_{(i_\ell, j_\ell)} = \sum_{s=1}^r Z_{j_\ell, s} \cdot \mathbf{k}_{i_\ell}^\top \mathbf{V}_{:,s} = \mathbf{k}_{i_\ell}^\top \mathbf{V} \mathbf{z}_{j_\ell}$$

where $\mathbf{k}_{i_\ell}^\top \in \mathbb{R}^{1 \times q}$ is the $i_\ell$-th row of $\mathbf{K}$ (a $q$-dimensional vector — the kernel basis evaluations at point $i_\ell$), $\mathbf{V} \in \mathbb{R}^{q \times r}$ is the reshaped $\mathbf{v}$, and $\mathbf{z}_{j_\ell} \in \mathbb{R}^r$ is the $j_\ell$-th row of $\mathbf{Z}$.

**Cost:** For each observed entry: $O(qr)$ to compute $\mathbf{k}_{i_\ell}^\top \mathbf{V}$ (a $1 \times r$ vector) then dot with $\mathbf{z}_{j_\ell}$. Total: $O(nqr)$.

**Critical point:** We only need the rows $\mathbf{k}_{i_\ell}$ for observed indices $i_\ell$. Since $n < q \ll N$, there are at most $n$ distinct row indices, so we only access $O(n)$ rows of $\mathbf{K}$, each of dimension $q$. We precompute and store these: $O(nq)$ storage.

**Step 2: Apply $\mathbf{S}\mathbf{S}^\top$ (identity on observed entries, zero elsewhere).**

Since we computed only observed entries, this is trivially the identity on our $n$-vector $\mathbf{u}_\Omega \in \mathbb{R}^n$. Cost: $O(n)$.

**Step 3: Compute $(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top \mathbf{u}$, i.e., the adjoint applied to the sparse vector.**

$$(\mathbf{Z} \otimes \mathbf{K})^\top (\mathbf{S}\mathbf{S}^\top \mathbf{u}) = \text{vec}\left(\sum_{\ell=1}^n u_\ell \, \mathbf{k}_{i_\ell} \, \mathbf{z}_{j_\ell}^\top\right)$$

where $u_\ell = [\mathbf{u}_\Omega]_\ell$ is the scalar value at the $\ell$-th observed entry.

This accumulates into a $q \times r$ matrix:
$$\mathbf{M} = \sum_{\ell=1}^n u_\ell \, \mathbf{k}_{i_\ell} \mathbf{z}_{j_\ell}^\top$$

**Cost:** Each rank-1 update $\mathbf{k}_{i_\ell} \mathbf{z}_{j_\ell}^\top$ costs $O(qr)$. Total: $O(nqr)$.

### 3.3 Complete Matrix-Vector Product Algorithm

```
Input: v ∈ ℝ^{qr}, observed set Ω = {(i_ℓ, j_ℓ)}_{ℓ=1}^n, 
       precomputed rows {k_{i_ℓ}}_{ℓ=1}^n, Z rows {z_{j_ℓ}}, K ∈ ℝ^{q×q}, λ

1. Reshape v → V ∈ ℝ^{q×r}
2. For ℓ = 1, ..., n:                          [O(nqr) total]
     u_ℓ = k_{i_ℓ}^T V z_{j_ℓ}    (scalar)
3. Initialize M = 0 ∈ ℝ^{q×r}
4. For ℓ = 1, ..., n:                          [O(nqr) total]
     M += u_ℓ · k_{i_ℓ} z_{j_ℓ}^T
5. Compute R = K V                              [O(q²r)]
6. Output: vec(M + λR)

Total cost per matvec: O(nqr + q²r)
```

Since $n < q$, this simplifies to $O(q^2 r)$ per matrix-vector product.

## 4. Right-Hand Side Computation

The right-hand side $\mathbf{b} = (\mathbf{I}_r \otimes \mathbf{K})\text{vec}(\mathbf{B})$ where $\mathbf{B} \in \mathbb{R}^{q \times r}$:

$$\mathbf{b} = \text{vec}(\mathbf{K}\mathbf{B})$$

Cost: $O(q^2 r)$. Computed once.

## 5. Preconditioner Selection

### 5.1 Analysis of the System Matrix Structure

$$\mathbf{A} = \underbrace{(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})}_{\text{rank} \leq n, \text{ PSD}} + \lambda(\mathbf{I}_r \otimes \mathbf{K})$$

Since $\mathbf{S}\mathbf{S}^\top$ has rank $n$ and $n < q < qr$, the data-fit term has rank at most $n$. The regularizer $\lambda(\mathbf{I}_r \otimes \mathbf{K})$ provides a full-rank baseline (assuming $\mathbf{K} \succ 0$).

### 5.2 Preconditioner $\mathbf{P}$: Regularizer-Based

**Choice 1 (Regularizer preconditioner):**
$$\mathbf{P} = \lambda(\mathbf{I}_r \otimes \mathbf{K})$$

**Solve $\mathbf{P}^{-1}\mathbf{v}$:** Reshape $\mathbf{v} \to \mathbf{V} \in \mathbb{R}^{q \times r}$, solve $\lambda \mathbf{K} \mathbf{X} = \mathbf{V}$ for $\mathbf{X}$.

- Precompute Cholesky factorization of $\mathbf{K}$: $O(q^3)$ once.
- Each preconditioner solve: $O(q^2 r)$ via back-substitution for $r$ right-hand sides.

**Spectral analysis:** The preconditioned system is:
$$\mathbf{P}^{-1}\mathbf{A} = \mathbf{I}_{qr} + \frac{1}{\lambda}(\mathbf{I}_r \otimes \mathbf{K}^{-1})(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})$$

The second term has rank at most $n$. Therefore, $\mathbf{P}^{-1}\mathbf{A}$ has at most $n+1$ distinct eigenvalues: eigenvalue $1$ with multiplicity $\geq qr - n$, and at most $n$ other eigenvalues $\geq 1$. 

**Theorem (CG convergence for clustered spectra):** CG converges in at most $m$ iterations where $m$ is the number of distinct eigenvalues. Since the preconditioned system has at most $n+1$ distinct eigenvalues, **PCG converges in at most $n+1$ iterations**.

In practice, with $n$ small, this means very few iterations suffice.

### 5.3 Preconditioner $\mathbf{P}$: Enhanced Low-Rank Augmented

**Choice 2 (Low-rank corrected preconditioner):**

Since the data-fit term is low-rank ($\leq n$), we can form it explicitly:

Define $\mathbf{C} \in \mathbb{R}^{n \times qr}$ where the $\ell$-th row is:
$$\mathbf{c}_\ell^\top = (\mathbf{z}_{j_\ell} \otimes \mathbf{k}_{i_\ell})^\top \in \mathbb{R}^{1 \times qr}$$

Then $\mathbf{A}_{\text{data}} = \mathbf{C}^\top \mathbf{C}$ and:
$$\mathbf{A} = \mathbf{C}^\top \mathbf{C} + \lambda(\mathbf{I}_r \otimes \mathbf{K})$$

Using the Woodbury identity:
$$\mathbf{A}^{-1} = \frac{1}{\lambda}(\mathbf{I}_r \otimes \mathbf{K}^{-1}) - \frac{1}{\lambda^2}(\mathbf{I}_r \otimes \mathbf{K}^{-1})\mathbf{C}^\top \left[\mathbf{I}_n + \frac{1}{\lambda}\mathbf{C}(\mathbf{I}_r \otimes \mathbf{K}^{-1})\mathbf{C}^\top\right]^{-1} \mathbf{C}(\mathbf{I}_r \otimes \mathbf{K}^{-1})$$

**This gives the exact solution directly!** The cost:

- Form $\mathbf{C}(\mathbf{I}_r \otimes \mathbf{K}^{-1})\mathbf{C}^\top \in \mathbb{R}^{n \times n}$: 
  - Each row of $\mathbf{C}(\mathbf{I}_r \otimes \mathbf{K}^{-1})$ requires solving $\mathbf{K}^{-1}\mathbf{k}_{i_\ell}$ for each observed point, cost $O(q^2)$ per point (with precomputed Cholesky), total $O(nq^2)$.
  - Then the Gram matrix: $O(n^2 qr)$ to form.
- Solve $n \times n$ system: $O(n^3)$.
- Back-substitute: $O(n^2 + nq^2 r)$.

Since $n < q$, total: $O(nq^2 r + n^3)$. This is actually a **direct solver** exploiting the low-rank structure, but it can also serve as an exact preconditioner if embedded in a CG framework for numerical stability.

### 5.4 Recommended Preconditioner Strategy

| Regime | Preconditioner | Iterations | Cost per iteration |
|--------|---------------|------------|-------------------|
| General | $\mathbf{P} = \lambda(\mathbf{I}_r \otimes \mathbf{K})$ | $\leq n+1$ | $O(q^2 r)$ |
| $n$ very small | Woodbury direct solve | 1 (exact) | $O(nq^2 r)$ |
| Intermediate | Incomplete Cholesky of $\mathbf{A}$ | $O(\sqrt{\kappa_{\text{eff}}})$ | $O(q^2 r)$ |

## 6. Complete Complexity Analysis

### 6.1 Precomputation Phase

| Operation | Cost |
|-----------|------|
| Extract/store observed kernel rows $\{\mathbf{k}_{i_\ell}\}_{\ell=1}^n$ | $O(nq)$ |
| Extract/store $\{\mathbf{z}_{j_\ell}\}_{\ell=1}^n$ | $O(nr)$ |
| Cholesky factorization of $\mathbf{K} \in \mathbb{R}^{q \times q}$ | $O(q^3)$ |
| Right-hand side $\mathbf{b} = \text{vec}(\mathbf{K}\mathbf{B})$ | $O(q^2 r)$ |
| **Total precomputation** | $O(q^3 + nq)$ |

### 6.2 Per-Iteration Cost (with regularizer preconditioner)

| Operation | Cost |
|-----------|------|
| Matrix-vector product $\mathbf{A}\mathbf{d}$ | $O(nqr + q^2 r)$ |
| Preconditioner solve $\mathbf{P}^{-1}\mathbf{r}$ | $O(q^2 r)$ |
| Inner products, vector updates | $O(qr)$ |
| **Total per iteration** | $O(nqr + q^2 r)$ |

Since $n < q$: **$O(q^2 r)$ per iteration**.

### 6.3 Total Iteration Count

With the regularizer preconditioner, the preconditioned system $\mathbf{P}^{-1}\mathbf{A} = \mathbf{I} + \text{rank-}n$ perturbation. By the classical result on CG convergence with clustered eigenvalues (see Axelsson, *Iterative Solution Methods*, Cambridge, 1994, §12.3):

**CG terminates in at most $\min(n+1, qr)$ iterations.**

More precisely, if the $n$ non-unit eigenvalues of $\mathbf{P}^{-1}\mathbf{A}$ are $1 + \mu_1, \ldots, 1 + \mu_n$ with $\mu_\ell \geq 0$, then after $n$ iterations, the residual polynomial can annihilate all non-unit eigenvalues, and the $(n+1)$-th iteration achieves exact convergence (in exact arithmetic).

### 6.4 Overall Complexity

$$\boxed{T_{\text{total}} = O\!\left(q^3 + n \cdot q^2 r\right)}$$

Breaking this down:
- $O(q^3)$: one-time Cholesky factorization of $\mathbf{K}$
- $O(n \cdot q^2 r)$: at most $n+1$ CG iterations, each costing $O(q^2 r)$

**Comparison with naive approach:**
- Naive: Form $\mathbf{A}$ explicitly via $O(Npqr)$ operations, then solve $O((qr)^3)$ dense system.
- PCG: $O(q^3 + nq^2r)$ — **completely independent of $N$**.

## 7. Avoiding $O(N)$ Computations: Formal Guarantee

**Proposition.** *Under the assumption that the kernel row vectors $\{\mathbf{k}_{i_\ell}\}_{\ell=1}^n$ at observed indices are precomputed and stored (requiring $O(nq)$ storage), every operation in the PCG algorithm—including matrix-vector products, preconditioner solves, and all auxiliary computations—has complexity depending only on $n$, $q$, and $r$, with no dependence on $N$.*

*Proof.* We verify each component:

1. **Matrix-vector product (Steps 2–4 in §3.3):** Only accesses $\mathbf{k}_{i_\ell}$ for $\ell \in \{1,\ldots,n\}$ and $\mathbf{z}_{j_\ell}$ for $\ell \in \{1,\ldots,n\}$. All vectors are in $\mathbb{R}^q$ or $\mathbb{R}^r$. No index ranges over $[N]$.

2. **Regularization (Step 5):** $\mathbf{K} \in \mathbb{R}^{q \times q}$, $\mathbf{V} \in \mathbb{R}^{q \times r}$. Product is $O(q^2 r)$.

3. **Preconditioner solve:** Uses precomputed $O(q^3)$ Cholesky of $\mathbf{K} \in \mathbb{R}^{q \times q}$. Solve is $O(q^2 r)$.

4. **CG auxiliary operations:** All in $\mathbb{R}^{qr}$.

No operation touches the full $N$-dimensional ambient space. $\square$

## 8. Summary

The PCG approach exploits three structural properties simultaneously:

1. **Sparsity of $\mathbf{S}$** (only $n$ observed entries): reduces the data-fit term to a sum of $n$ rank-1 contributions, each computable in $O(qr)$.

2. **Kronecker structure** of $\mathbf{Z} \otimes \mathbf{K}$: enables factored computation avoiding explicit Kronecker products.

3. **Low-rank perturbation structure** (rank-$n$ data term + full-rank regularizer): guarantees CG convergence in $\leq n+1$ iterations with the regularizer preconditioner, yielding total complexity $O(q^3 + nq^2r)$ with **no dependence on $N$**.