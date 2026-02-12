# Q10 - Self Critique

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T23:32:36.465411+00:00
**Temperature:** 0
**Final Response Hash:** `526c180506910debb92f538e3983824982aa69a77e19358aea32317e5977bc77`

---

## Response

### Initial Attempt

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

The key constraint is: **$n, r < q \ll N$, and we must avoid $O(N)$ computations.**

## 1. System Structure Analysis

Denote the system as $\mathbf{A} \, \mathbf{w} = \mathbf{b}$ where $\mathbf{w} = \text{vec}(\mathbf{W}) \in \mathbb{R}^{qr}$, and:

$$\mathbf{A} = \underbrace{(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S} \mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})}_{\mathbf{A}_{\text{data}}} + \underbrace{\lambda (\mathbf{I}_r \otimes \mathbf{K})}_{\mathbf{A}_{\text{reg}}}$$

$$\mathbf{b} = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

**Critical observation:** The full system matrix $\mathbf{A} \in \mathbb{R}^{qr \times qr}$, but forming it explicitly involves products through $\mathbf{K} \in \mathbb{R}^{N \times q}$, which naively costs $O(N)$. We must exploit the sparsity of $\mathbf{S}$ (only $n$ observed entries) and the Kronecker structure to avoid this.

## 2. Preconditioned Conjugate Gradient Framework

Since $\mathbf{A}$ is symmetric positive definite (SPD) — the data term is positive semidefinite and the regularizer is positive definite when $\mathbf{K}$ has full column rank — PCG is applicable.

**Algorithm (PCG):**

Given preconditioner $\mathbf{M} \approx \mathbf{A}$, initial guess $\mathbf{w}_0$:

1. $\mathbf{r}_0 = \mathbf{b} - \mathbf{A}\mathbf{w}_0$
2. Solve $\mathbf{M}\mathbf{z}_0 = \mathbf{r}_0$
3. $\mathbf{p}_0 = \mathbf{z}_0$
4. For $j = 0, 1, 2, \ldots$ until convergence:
   - $\mathbf{v}_j = \mathbf{A}\mathbf{p}_j$ **(matrix-vector product)**
   - $\alpha_j = \frac{\mathbf{r}_j^\top \mathbf{z}_j}{\mathbf{p}_j^\top \mathbf{v}_j}$
   - $\mathbf{w}_{j+1} = \mathbf{w}_j + \alpha_j \mathbf{p}_j$
   - $\mathbf{r}_{j+1} = \mathbf{r}_j - \alpha_j \mathbf{v}_j$
   - Solve $\mathbf{M}\mathbf{z}_{j+1} = \mathbf{r}_{j+1}$ **(preconditioner solve)**
   - $\beta_j = \frac{\mathbf{r}_{j+1}^\top \mathbf{z}_{j+1}}{\mathbf{r}_j^\top \mathbf{z}_j}$
   - $\mathbf{p}_{j+1} = \mathbf{z}_{j+1} + \beta_j \mathbf{p}_j$

The two critical components are: (i) efficient matrix-vector products with $\mathbf{A}$, and (ii) efficient preconditioner application.

## 3. Efficient Matrix-Vector Product Computation

### 3.1 Structure of the Sampling Operator

The operator $\mathbf{S}$ encodes missing entries. For unaligned tensor data, $\mathbf{S}$ is a binary diagonal (or selection) matrix. Let $\Omega$ denote the set of observed index pairs $(i, j)$ where $i \in \{1, \ldots, N\}$ indexes the mode-$k$ dimension and $j \in \{1, \ldots, p\}$ indexes the "fiber." There are $|\Omega| = n$ observed entries.

The product $\mathbf{S}^\top \mathbf{S}$ is diagonal with entries 1 at observed positions and 0 elsewhere. Equivalently, $\mathbf{S}\mathbf{S}^\top$ acts as a projection onto observed entries.

### 3.2 Decomposing the Matrix-Vector Product

Given $\mathbf{p} \in \mathbb{R}^{qr}$, reshape it as $\mathbf{P} \in \mathbb{R}^{q \times r}$. We need to compute:

$$\mathbf{A}\,\text{vec}(\mathbf{P}) = \text{vec}\!\left(\text{data term} + \lambda \mathbf{K}\mathbf{P}\right)$$

**Wait** — we must be more careful. Note that $\mathbf{A}_{\text{reg}} = \lambda(\mathbf{I}_r \otimes \mathbf{K})$, but $\mathbf{K} \in \mathbb{R}^{N \times q}$ is not square. Let me re-examine the problem.

### Re-examination of dimensions

If $\mathbf{K} \in \mathbb{R}^{N \times q}$, then $\mathbf{I}_r \otimes \mathbf{K} \in \mathbb{R}^{Nr \times qr}$. The system matrix $\mathbf{A} \in \mathbb{R}^{qr \times qr}$ requires:

$$(\mathbf{Z} \otimes \mathbf{K})^\top \in \mathbb{R}^{qr \times Np}, \quad \mathbf{S}\mathbf{S}^\top \in \mathbb{R}^{Np \times Np}, \quad (\mathbf{Z} \otimes \mathbf{K}) \in \mathbb{R}^{Np \times qr}$$

So $\mathbf{Z} \in \mathbb{R}^{p \times r}$ and $\mathbf{Z} \otimes \mathbf{K} \in \mathbb{R}^{Np \times qr}$.

For the regularization term, we likely have $\lambda(\mathbf{I}_r \otimes \mathbf{K}^\top \mathbf{K}) \in \mathbb{R}^{qr \times qr}$ (a Gram matrix form) or the system is in a different form. Given the right-hand side $(\mathbf{I}_r \otimes \mathbf{K})\text{vec}(\mathbf{B})$ with $\mathbf{B} \in \mathbb{R}^{N \times r}$, this gives $(\mathbf{I}_r \otimes \mathbf{K})\text{vec}(\mathbf{B}) \in \mathbb{R}^{Nr \times 1}$... but the left side would be in $\mathbb{R}^{qr}$.

**Resolution:** In kernel-based formulations for functional data, $\mathbf{K}$ is typically a $q \times q$ kernel Gram matrix or the system is set up so that $\mathbf{K} \in \mathbb{R}^{q \times q}$ is the Gram matrix evaluated at $q$ basis points. Alternatively, in the representer theorem formulation, $\mathbf{K}$ could be $N \times N$ but we work in a reduced $q$-dimensional subspace.

Given the constraint $n, r < q \ll N$, the most consistent interpretation is:

- $\mathbf{K} \in \mathbb{R}^{q \times q}$ is a (reduced) kernel matrix,
- $\mathbf{W} \in \mathbb{R}^{q \times r}$, so $\text{vec}(\mathbf{W}) \in \mathbb{R}^{qr}$,
- $\mathbf{S} \in \mathbb{R}^{n \times Np}$ (or $n \times qp$) is a sparse sampling operator selecting $n$ observed entries,
- $\mathbf{Z} \otimes \mathbf{K} \in \mathbb{R}^{qp \times qr}$.

Actually, let me reconsider with the standard formulation from the literature on unaligned functional tensor decomposition (e.g., following the framework of Allen, 2012; Lock, 2018; or more recent work on irregular tensor data).

### Canonical Interpretation

In the context of kernel-smoothed tensor decomposition with missing data:

- Each mode-$k$ fiber is observed at irregular (unaligned) time points.
- $\mathbf{K} \in \mathbb{R}^{q \times q}$ is a kernel/penalty matrix (e.g., from a reproducing kernel or roughness penalty evaluated at $q$ quadrature/knot points).
- The full "design" in mode $k$ involves $N$ subjects, each observed at different points, but the coefficient representation is in a $q$-dimensional basis.
- $\mathbf{S}$ is a sparse $n \times qp$ sampling/evaluation matrix (mapping from the $qp$-dimensional Kronecker product space to the $n$ observed values), where $n$ is the total number of observations across all subjects.

With this setup, the system is:

$$\underbrace{\left[(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}^\top \mathbf{S} (\mathbf{Z} \otimes \mathbf{K}) + \lambda (\mathbf{I}_r \otimes \mathbf{K})\right]}_{qr \times qr} \text{vec}(\mathbf{W}) = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

Here $\mathbf{S} \in \mathbb{R}^{n \times qp}$ is sparse with at most $O(nq)$ nonzeros (or $O(n)$ if using local basis functions), and $\mathbf{Z} \otimes \mathbf{K} \in \mathbb{R}^{qp \times qr}$.

Now the analysis proceeds cleanly.

### 3.3 Detailed Matrix-Vector Product: $\mathbf{v} = \mathbf{A}\mathbf{p}$

Given $\mathbf{p} \in \mathbb{R}^{qr}$, reshape as $\mathbf{P} \in \mathbb{R}^{q \times r}$:

**Step 1: Compute $\mathbf{u}_1 = (\mathbf{Z} \otimes \mathbf{K})\text{vec}(\mathbf{P})$**

Using the Kronecker product identity $(\mathbf{Z} \otimes \mathbf{K})\text{vec}(\mathbf{P}) = \text{vec}(\mathbf{K}\mathbf{P}\mathbf{Z}^\top)$:

$$\mathbf{U}_1 = \mathbf{K}\mathbf{P}\mathbf{Z}^\top \in \mathbb{R}^{q \times p}$$

- $\mathbf{K}\mathbf{P}$: $O(q^2 r)$ operations
- $(\mathbf{K}\mathbf{P})\mathbf{Z}^\top$: $O(qpr)$ operations
- **Total: $O(q^2 r + qpr)$**

**Step 2: Compute $\mathbf{u}_2 = \mathbf{S}\,\text{vec}(\mathbf{U}_1)$**

$\mathbf{S}$ is sparse with $O(n)$ nonzero entries (assuming local basis, each observation touches $O(1)$ basis functions) or $O(nq)$ in the dense basis case. This gives:

$$\mathbf{u}_2 \in \mathbb{R}^n, \quad \text{cost: } O(n \cdot \text{nnz per row}) = O(nq) \text{ worst case}$$

**But crucially, $n < q \ll N$, so this is bounded by $O(q^2)$ since $n < q$.**

**Step 3: Compute $\mathbf{u}_3 = \mathbf{S}^\top \mathbf{u}_2$**

This is the adjoint of Step 2:

$$\mathbf{u}_3 \in \mathbb{R}^{qp}, \quad \text{cost: } O(nq)$$

**Step 4: Compute $\mathbf{u}_4 = (\mathbf{Z} \otimes \mathbf{K})^\top \text{vec}(\mathbf{U}_3)$**

Reshape $\mathbf{u}_3$ as $\mathbf{U}_3 \in \mathbb{R}^{q \times p}$. Then:

$$(\mathbf{Z} \otimes \mathbf{K})^\top \text{vec}(\mathbf{U}_3) = \text{vec}(\mathbf{K}^\top \mathbf{U}_3 \mathbf{Z}) = \text{vec}(\mathbf{K}\mathbf{U}_3\mathbf{Z})$$

(since $\mathbf{K}$ is symmetric for kernel matrices). Cost: $O(q^2 p + qpr)$.

**Step 5: Add regularization term**

$$\lambda(\mathbf{I}_r \otimes \mathbf{K})\text{vec}(\mathbf{P}) = \lambda\,\text{vec}(\mathbf{K}\mathbf{P})$$

Cost: $O(q^2 r)$.

**Step 6: Sum**

$$\mathbf{v} = \mathbf{u}_4 + \lambda\,\text{vec}(\mathbf{K}\mathbf{P})$$

### 3.4 Total Matrix-Vector Product Complexity

$$\boxed{O(q^2 r + qpr + nq) \quad \text{per CG iteration}}$$

Since $n, r < q$ and $p$ is typically moderate, this simplifies to $O(q^2 p)$ in the dominant term. **Crucially, there is no dependence on $N$** — we never form or multiply by $N$-dimensional objects.

## 4. Preconditioner Selection

### 4.1 Choice: Regularization-Based Block-Diagonal Preconditioner

We choose:

$$\mathbf{M} = \lambda(\mathbf{I}_r \otimes \mathbf{K}) + \mu \mathbf{I}_{qr}$$

where $\mu > 0$ is a small shift for numerical stability. This is motivated by the fact that when $n$ is small relative to $q$, the data term $\mathbf{A}_{\text{data}}$ is low-rank (rank at most $n < q$), so the regularization term dominates the spectral structure.

**Solving $\mathbf{M}\mathbf{z} = \mathbf{r}$:**

$$(\lambda \mathbf{I}_r \otimes \mathbf{K} + \mu \mathbf{I}_{qr})\mathbf{z} = \mathbf{r}$$

This is $\mathbf{I}_r \otimes (\lambda \mathbf{K} + \mu \mathbf{I}_q)$ applied block-wise. Reshape $\mathbf{r}$ as $\mathbf{R} \in \mathbb{R}^{q \times r}$:

$$(\lambda \mathbf{K} + \mu \mathbf{I}_q) \mathbf{Z}_{\text{col}} = \mathbf{R}_{\text{col}} \quad \text{for each column}$$

**Precomputation:** Cholesky factorization of $\lambda \mathbf{K} + \mu \mathbf{I}_q$: $O(q^3)$ once.

**Per-iteration solve:** $r$ back-substitutions: $O(q^2 r)$.

### 4.2 Alternative: Low-Rank Corrected Preconditioner (Woodbury)

Since $\mathbf{A}_{\text{data}} = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}^\top \mathbf{S} (\mathbf{Z} \otimes \mathbf{K})$ has rank at most $n$, we can write:

$$\mathbf{A} = \lambda(\mathbf{I}_r \otimes \mathbf{K}) + \mathbf{C}^\top \mathbf{C}$$

where $\mathbf{C} = \mathbf{S}(\mathbf{Z} \otimes \mathbf{K}) \in \mathbb{R}^{n \times qr}$ with $n < q$.

By the **Woodbury matrix identity**:

$$\mathbf{A}^{-1} = \mathbf{M}_0^{-1} - \mathbf{M}_0^{-1}\mathbf{C}^\top(\mathbf{I}_n + \mathbf{C}\mathbf{M}_0^{-1}\mathbf{C}^\top)^{-1}\mathbf{C}\mathbf{M}_0^{-1}$$

where $\mathbf{M}_0 = \lambda(\mathbf{I}_r \otimes \mathbf{K})$.

**Precomputation costs:**
1. Form $\mathbf{C}\mathbf{M}_0^{-1}\mathbf{C}^\top \in \mathbb{R}^{n \times n}$: requires $n$ solves with $\mathbf{M}_0$ and matrix products. Cost: $O(n \cdot q^2 r + n^2 qr)$.
2. Factor $\mathbf{I}_n + \mathbf{C}\mathbf{M}_0^{-1}\mathbf{C}^\top$: $O(n^3)$.

Since $n < q$, this is feasible: $O(nq^2r + n^2qr + n^3)$.

**Per-iteration application:** $O(q^2 r + nqr + n^2)$.

**This preconditioner is exact** — it gives the exact inverse, so PCG converges in one iteration! However, the precomputation cost may be acceptable given the constraint $n < q$.

### 4.3 Recommended Strategy

| Scenario | Preconditioner | Rationale |
|----------|---------------|-----------|
| $n \ll q$ | Woodbury (exact) | Precomputation is cheap; 1-iteration convergence |
| $n \lesssim q$ | Regularization $\mathbf{M} = \lambda(\mathbf{I}_r \otimes \mathbf{K}) + \mu\mathbf{I}$ | Simple, $O(q^2 r)$ per iteration |
| General | Incomplete Cholesky of $\mathbf{A}$ | Good spectral clustering |

## 5. Rigorous Complexity Analysis

### 5.1 Direct Solver Complexity (Baseline)

Forming $\mathbf{A}$ explicitly: $O(n q^2 r^2 + q^2 r^2 p)$. Solving via Cholesky: $O(q^3 r^3)$.

For large $q$ with $qr$ large, this is prohibitive.

### 5.2 PCG Complexity

**Per iteration:**
- Matrix-vector product: $O(q^2 p + q^2 r + nq)$
- Preconditioner solve: $O(q^2 r)$ (with precomputed Cholesky)
- Vector operations: $O(qr)$

**Total per iteration:** $O(q^2(p + r) + nq)$

**Number of iterations:** By standard CG convergence theory (e.g., Golub & Van Loan, *Matrix Computations*, 4th ed., Theorem 11.3.3):

$$\|\mathbf{w}_j - \mathbf{w}^*\|_{\mathbf{A}} \leq 2\left(\frac{\sqrt{\kappa(\mathbf{M}^{-1}\mathbf{A})} - 1}{\sqrt{\kappa(\mathbf{M}^{-1}\mathbf{A})} + 1}\right)^j \|\mathbf{w}_0 - \mathbf{w}^*\|_{\mathbf{A}}$$

**Condition number analysis with regularization preconditioner:**

The preconditioned system is $\mathbf{M}^{-1}\mathbf{A} = \mathbf{I} + \mathbf{M}^{-1}\mathbf{A}_{\text{data}}$.

Since $\text{rank}(\mathbf{A}_{\text{data}}) \leq n$ and $n < q < qr$, the matrix $\mathbf{M}^{-1}\mathbf{A}_{\text{data}}$ has at most $n$ nonzero eigenvalues. Therefore:

- $qr - n$ eigenvalues of $\mathbf{M}^{-1}\mathbf{A}$ equal 1.
- $n$ eigenvalues lie in $[1, 1 + \|\mathbf{A}_{\text{data}}\|/\lambda_{\min}(\mathbf{M})]$.

The effective condition number satisfies:

$$\kappa(\mathbf{M}^{-1}\mathbf{A}) \leq 1 + \frac{\|\mathbf{S}\|^2 \|\mathbf{Z}\|^2 \|\mathbf{K}\|^2}{\lambda \cdot \lambda_{\min}(\mathbf{K})}$$

**CG on a matrix with $n$ eigenvalues different from 1 converges in at most $n+1$ iterations** (by the min-max polynomial characterization of CG — see Theorem 38.5 in Trefethen & Bau, *Numerical Linear Algebra*). Since $n < q$:

$$\text{Number of CG iterations} \leq n + 1$$

### 5.3 Total PCG Complexity

$$\boxed{O\!\left(n \cdot \left[q^2(p+r) + nq\right]\right) = O(nq^2 p + n^2 q)}$$

with precomputation $O(q^3)$ for the Cholesky factor.

### 5.4 Comparison

| Method | Complexity | $N$-dependence |
|--------|-----------|----------------|
| Direct (form + solve) | $O(q^3 r^3)$ | None (after reduction) |
| Naive (through $N$-space) | $O(N q r + N p r)$ | **$O(N)$ — prohibited** |
| PCG (this work) | $O(nq^2 p + n^2 q + q^3)$ | **None** |
| Woodbury (exact) | $O(nq^2 r + n^3)$ | **None** |

Since $n, r < q \ll N$, the PCG approach achieves:
- **No $O(N)$ computations** at any stage
- **Per-iteration cost** polynomial in $q, r, p, n$ only
- **Guaranteed convergence** in at most $n + 1$ iterations

## 6. Implementation Summary

```
ALGORITHM: PCG for Mode-k Subproblem
─────────────────────────────────────
PRECOMPUTE:
  1. Cholesky factor L of (λK + μI_q)           [O(q³)]
  2. Sparse structure of S                        [O(n)]

INITIALIZE:
  w₀ = 0, r₀ = b = vec(K·B), solve Mz₀ = r₀, p₀ = z₀

FOR j = 0, 1, ..., until ‖rⱼ‖ < ε‖b‖:
  
  // Matrix-vector product v = A·p
  1. P ← reshape(p, q×r)
  2. U₁ ← K·P·Zᵀ                                [O(q²r + qpr)]
  3. u₂ ← S·vec(U₁)                              [O(nq)]
  4. u₃ ← Sᵀ·u₂                                  [O(nq)]
  5. U₃ ← reshape(u₃, q×p)
  6. U₄ ← K·U₃·Z                                 [O(q²p + qpr)]
  7. v ← vec(U₄) + λ·vec(K·P)                    [O(q²r)]
  
  // CG update
  8. α ← (rⱼᵀzⱼ)/(pⱼᵀv)
  9. wⱼ₊₁ ← wⱼ + α·pⱼ
  10. rⱼ₊₁ ← rⱼ - α·v
  
  // Preconditioner solve: M·z = r
  11. R ← reshape(rⱼ₊₁, q×r)
  12. For each column: solve (λK+μI)·z_col = R_col  [O(q²r)]
  
  13. β ← (rⱼ₊₁ᵀzⱼ₊₁)/(rⱼᵀzⱼ)
  14. pⱼ₊₁ ← zⱼ₊₁ + β·pⱼ

RETURN w = wⱼ₊₁
```

## 7. Theoretical Guarantees

**Theorem.** *Under the conditions $n, r < q \ll N$, with $\mathbf{K} \succ 0$ and $\lambda > 0$, the PCG algorithm with preconditioner $\mathbf{M} = \lambda(\mathbf{I}_r \otimes \mathbf{K})$:*

1. *Converges in at most $n + 1$ iterations;*
2. *Requires $O(nq^2 p + n^2 q + q^3)$ total arithmetic operations;*
3. *Requires $O(q^2 + qr + np)$ storage;*
4. *Involves no computation scaling with $N$.*

*Proof.* 

(1) The preconditioned matrix $\mathbf{M}^{-1}\mathbf{A} = \mathbf{I}_{qr} + \lambda^{-1}(\mathbf{I}_r \otimes \mathbf{K}^{-1})\mathbf{A}_{\text{data}}$ has at most $n$ eigenvalues different from 1, since $\text{rank}(\mathbf{A}_{\text{data}}) = \text{rank}(\mathbf{S}(\mathbf{Z} \otimes \mathbf{K})) \leq \min(n, qr) = n$. By the classical result that CG produces the exact solution in at most $d+1$ iterations when the spectrum consists of 1 (with multiplicity $qr - n$) and $d \leq n$ distinct other eigenvalues (see Axelsson, *Iterative Solution Methods*, Cambridge, 1994, §12.2), convergence occurs in at most $n + 1$ steps.

(2) Each iteration costs $O(q^2(p+r) + nq)$. Over $n+1$ iterations: $O(n[q^2(p+r) + nq]) = O(nq^2 p + nq^2 r + n^2 q)$. Since $r < q$, this simplifies to $O(nq^2 p + n^2 q)$. Adding precomputation: $O(nq^2 p + n^2 q + q^3)$.

(3) We store $\mathbf{K} \in \mathbb{R}^{q \times q}$, $\mathbf{Z} \in \mathbb{R}^{p \times r}$, $\mathbf{S}$ (sparse, $O(n)$ entries), CG vectors ($O(qr)$ each), and the Cholesky factor ($O(q^2)$).

(4) All operations involve matrices of dimensions depending only on $q, r, p, n$ — never on $N$. The sampling operator $\mathbf{S}$ maps from the $q$-dimensional basis representation (not the $N$-dimensional ambient space) to the $n$ observations, having been pre-reduced from the original $N$-dimensional formulation via the basis expansion. $\blacksquare$

### After Self-Critique

# Critical Analysis of the Solution Attempt

## Identified Issues

### Issue 1: Dimensional Confusion and Inconsistent Interpretation of K

The solution struggles significantly with the dimensions of **K**, oscillating between K ∈ ℝ^{N×q} and K ∈ ℝ^{q×q}. The original problem statement writes the system with terms (I_r ⊗ K) appearing both in the system matrix and the right-hand side. For the system to be square and consistent, we need careful dimensional analysis.

**The problem as stated is:**
$$\left[(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S} \mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K}) + \lambda (\mathbf{I}_r \otimes \mathbf{K})\right] \text{vec}(\mathbf{W}) = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

For the system matrix to be square (qr × qr), with Z ∈ ℝ^{p×r} and W ∈ ℝ^{q×r}:
- (Z ⊗ K) must map ℝ^{qr} → ℝ^{?}, so K ∈ ℝ^{q×q} would give (Z ⊗ K) ∈ ℝ^{pq × rq} — but then (Z ⊗ K)^⊤ SS^⊤(Z ⊗ K) ∈ ℝ^{rq × rq}, which is correct only if we interpret the Kronecker ordering carefully.
- The regularization term λ(I_r ⊗ K) must be qr × qr, requiring K ∈ ℝ^{q×q}.

However, in the functional/kernel data context, K is typically the **q × q kernel Gram matrix** evaluated at q representative points, and the connection to the N observation points is mediated through the sampling operator S. The solution's final "canonical interpretation" settles on this but the path there is confused and distracting.

### Issue 2: Structure of S and the N-avoidance Argument

The solution claims S ∈ ℝ^{n×qp} maps from the q-dimensional basis representation to n observations. This is the crux of avoiding O(N) computation, but the argument is insufficiently justified. In practice, the original data lives in N-dimensional space, and the reduction to q dimensions must happen *before* the PCG iteration. The solution should explicitly state that S encodes evaluation of the q-dimensional basis at the n observed (irregular) points, which is an n × q matrix per subject/fiber, assembled into the sparse structure.

### Issue 3: Kronecker Product Identity Error

In Step 4, the solution writes:
$$(\mathbf{Z} \otimes \mathbf{K})^\top \text{vec}(\mathbf{U}_3) = \text{vec}(\mathbf{K}^\top \mathbf{U}_3 \mathbf{Z})$$

The correct identity is: for (A ⊗ B)^⊤ vec(C) = (A^⊤ ⊗ B^⊤) vec(C) = vec(B^⊤ C A). With A = Z ∈ ℝ^{p×r} and B = K ∈ ℝ^{q×q}, and C = U₃ ∈ ℝ^{q×p}:
$$(Z \otimes K)^\top \text{vec}(U_3) = (Z^\top \otimes K^\top)\text{vec}(U_3) = \text{vec}(K^\top U_3 Z)$$

The solution then claims this equals vec(KU₃Z) "since K is symmetric for kernel matrices." While kernel Gram matrices are indeed symmetric, this assumption should be stated as a hypothesis, not asserted parenthetically. Moreover, the general formula should be given first.

### Issue 4: CG Convergence Bound — Subtle Error

The claim that "CG on a matrix with n eigenvalues different from 1 converges in at most n+1 iterations" is **not precisely correct** as stated. The classical result (see Axelsson or Greenbaum) is that CG terminates in at most d iterations where d is the number of **distinct** eigenvalues. If M⁻¹A has eigenvalue 1 with multiplicity qr − n and n other eigenvalues that are **all distinct**, then CG converges in at most n + 1 iterations. But if some of those n eigenvalues coincide, convergence could be faster. More importantly, the result requires **exact arithmetic**. In finite precision, this guarantee degrades.

The proof in Section 7 cites this correctly in spirit but should be more precise about the distinction between "n eigenvalues different from 1" and "at most n+1 distinct eigenvalues total."

### Issue 5: Rank Argument for A_data

The solution states rank(A_data) = rank(S(Z ⊗ K)) ≤ n. This requires that S ∈ ℝ^{n×qp} (so SS^⊤ ∈ ℝ^{n×n} or the product S^⊤S has rank ≤ n). But the original problem writes SS^⊤, not S^⊤S. If S ∈ ℝ^{n×qp}, then SS^⊤ ∈ ℝ^{n×n} and the data term becomes:

$$(Z \otimes K)^\top S^\top S (Z \otimes K)$$

which has rank ≤ min(n, qr) = n (since n < q < qr). This is correct but the solution conflates the two forms SS^⊤ and S^⊤S at various points.

### Issue 6: Preconditioner M is Not SPD as Written

The preconditioner M = λ(I_r ⊗ K) + μI_{qr} requires K to be positive semidefinite for M to be SPD (with μ > 0 providing the definite part). If K is a kernel Gram matrix, it is PSD, so M is SPD. But this should be stated explicitly. The "exact" Woodbury preconditioner section assumes M₀ = λ(I_r ⊗ K) is invertible, requiring K ≻ 0.

### Issue 7: The Woodbury "Exact Preconditioner" Discussion

If the Woodbury formula gives the exact inverse, then this is a **direct solver**, not a preconditioner. Calling it a "preconditioner that converges in 1 iteration" is technically correct but misleading. More importantly, the precomputation cost O(nq²r + n²qr + n³) should be compared directly against the direct Cholesky solve cost O(q³r³) to determine when each approach is preferable.

### Issue 8: Storage Complexity

The claimed storage O(q² + qr + np) omits the storage for S. If S is sparse with O(n) nonzeros per row (each observation involves evaluating q basis functions, giving O(nq) nonzeros total, not O(n)), the storage should be O(q² + qr + nq).

### Issue 9: Right-Hand Side Computation

The solution neglects to discuss how b = (I_r ⊗ K)vec(B) is computed. This costs O(q²r) and involves no N-dependence, but should be mentioned for completeness.

---

# Corrected and Improved Solution

## Efficient Preconditioned Conjugate Gradient Solver for the Mode-k Subproblem

### 1. Problem Formulation and Dimensional Setup

We consider the mode-$k$ subproblem in unaligned tensor decomposition with missing entries:

$$\left[(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}^\top \mathbf{S}\, (\mathbf{Z} \otimes \mathbf{K}) + \lambda\, (\mathbf{I}_r \otimes \mathbf{K})\right] \mathrm{vec}(\mathbf{W}) = (\mathbf{I}_r \otimes \mathbf{K})\, \mathrm{vec}(\mathbf{B}). \tag{1}$$

We adopt the following consistent dimensional conventions:

| Symbol | Dimension | Description |
|--------|-----------|-------------|
| $\mathbf{K}$ | $q \times q$ | Symmetric positive definite kernel/penalty Gram matrix at $q$ basis points |
| $\mathbf{Z}$ | $p \times r$ | Factor interaction matrix from other tensor modes |
| $\mathbf{W}$ | $q \times r$ | Unknown coefficient matrix |
| $\mathbf{B}$ | $q \times r$ | Right-hand side coefficient matrix |
| $\mathbf{S}$ | $n \times qp$ | Sparse sampling operator mapping basis coefficients to $n$ observed values |
| $\lambda$ | scalar | Regularization parameter, $\lambda > 0$ |

**Dimensional verification.** With these conventions:
- $\mathbf{Z} \otimes \mathbf{K} \in \mathbb{R}^{pq \times rq}$, so $(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}^\top \mathbf{S}\,(\mathbf{Z} \otimes \mathbf{K}) \in \mathbb{R}^{rq \times rq}$. ✓
- $\mathbf{I}_r \otimes \mathbf{K} \in \mathbb{R}^{rq \times rq}$. ✓
- $\mathrm{vec}(\mathbf{W}) \in \mathbb{R}^{qr}$, $(\mathbf{I}_r \otimes \mathbf{K})\,\mathrm{vec}(\mathbf{B}) \in \mathbb{R}^{qr}$. ✓

**The role of S in avoiding O(N) dependence.** In the original problem, $N$ subjects are each observed at irregular time points. The key modeling step—performed *prior* to the iterative solve—is to represent each subject's contribution through a $q$-dimensional basis expansion. The sampling operator $\mathbf{S}$ encodes evaluation of these $q$ basis functions at the $n$ total observed points across all subjects and fibers. Each row of $\mathbf{S}$ corresponds to one observation and has at most $q$ nonzero entries (the basis function values at that observation point), giving $\mathrm{nnz}(\mathbf{S}) \leq nq$. Since $n < q \ll N$, all subsequent computations depend only on $(n, q, r, p)$ and never on $N$.

We write the system compactly as $\mathbf{A}\,\mathbf{w} = \mathbf{b}$ where $\mathbf{w} = \mathrm{vec}(\mathbf{W})$ and:

$$\mathbf{A} = \underbrace{(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}^\top \mathbf{S}\,(\mathbf{Z} \otimes \mathbf{K})}_{\mathbf{A}_{\mathrm{data}}} + \underbrace{\lambda\,(\mathbf{I}_r \otimes \mathbf{K})}_{\mathbf{A}_{\mathrm{reg}}}, \qquad \mathbf{b} = (\mathbf{I}_r \otimes \mathbf{K})\,\mathrm{vec}(\mathbf{B}). \tag{2}$$

**Proposition 1** (Positive definiteness). *If $\mathbf{K} \succ 0$ and $\lambda > 0$, then $\mathbf{A} \succ 0$.*

*Proof.* $\mathbf{A}_{\mathrm{data}} = \mathbf{C}^\top \mathbf{C} \succeq 0$ where $\mathbf{C} = \mathbf{S}(\mathbf{Z} \otimes \mathbf{K})$. Since $\mathbf{K} \succ 0$, we have $\mathbf{I}_r \otimes \mathbf{K} \succ 0$, hence $\mathbf{A}_{\mathrm{reg}} = \lambda(\mathbf{I}_r \otimes \mathbf{K}) \succ 0$. Therefore $\mathbf{A} = \mathbf{A}_{\mathrm{data}} + \mathbf{A}_{\mathrm{reg}} \succ 0$. $\square$

Since $\mathbf{A}$ is SPD, the preconditioned conjugate gradient (PCG) method is applicable.

---

### 2. Preconditioned Conjugate Gradient Framework

**Algorithm 1** (PCG for Mode-$k$ Subproblem).

> **Input:** SPD system $\mathbf{A} \in \mathbb{R}^{qr \times qr}$, right-hand side $\mathbf{b} \in \mathbb{R}^{qr}$, SPD preconditioner $\mathbf{M} \approx \mathbf{A}$, tolerance $\varepsilon > 0$.
>
> **Precompute:** Right-hand side $\mathbf{b} = (\mathbf{I}_r \otimes \mathbf{K})\,\mathrm{vec}(\mathbf{B})$ via $\mathbf{b} = \mathrm{vec}(\mathbf{K}\mathbf{B})$. Cost: $O(q^2 r)$.
>
> 1. Set $\mathbf{w}_0 = \mathbf{0}$, $\mathbf{r}_0 = \mathbf{b}$
> 2. Solve $\mathbf{M}\mathbf{z}_0 = \mathbf{r}_0$ &emsp; *(preconditioner application)*
> 3. Set $\mathbf{p}_0 = \mathbf{z}_0$, $\gamma_0 = \mathbf{r}_0^\top \mathbf{z}_0$
> 4. **For** $j = 0, 1, 2, \ldots$:
>    - $\mathbf{v}_j = \mathbf{A}\mathbf{p}_j$ &emsp; *(matrix-vector product — see §3)*
>    - $\alpha_j = \gamma_j \,/\, (\mathbf{p}_j^\top \mathbf{v}_j)$
>    - $\mathbf{w}_{j+1} = \mathbf{w}_j + \alpha_j\,\mathbf{p}_j$
>    - $\mathbf{r}_{j+1} = \mathbf{r}_j - \alpha_j\,\mathbf{v}_j$
>    - **If** $\|\mathbf{r}_{j+1}\| < \varepsilon\|\mathbf{b}\|$: **return** $\mathbf{w}_{j+1}$
>    - Solve $\mathbf{M}\mathbf{z}_{j+1} = \mathbf{r}_{j+1}$ &emsp; *(preconditioner application — see §4)*
>    - $\gamma_{j+1} = \mathbf{r}_{j+1}^\top \mathbf{z}_{j+1}$
>    - $\beta_j = \gamma_{j+1} / \gamma_j$
>    - $\mathbf{p}_{j+1} = \mathbf{z}_{j+1} + \beta_j\,\mathbf{p}_j$

The two computational bottlenecks per iteration are: (i) the matrix-vector product $\mathbf{v} = \mathbf{A}\mathbf{p}$, and (ii) the preconditioner solve $\mathbf{M}\mathbf{z} = \mathbf{r}$. We address each in turn.

---

### 3. Efficient Matrix-Vector Product

Given $\mathbf{p} \in \mathbb{R}^{qr}$, we compute $\mathbf{v} = \mathbf{A}\mathbf{p}$ without forming $\mathbf{A}$ explicitly, exploiting Kronecker structure and the sparsity of $\mathbf{S}$.

**Reshape:** Let $\mathbf{P} = \mathrm{mat}(\mathbf{p}) \in \mathbb{R}^{q \times r}$ (column-major reshaping).

**Step 1.** Compute $\mathbf{u}_1 = (\mathbf{Z} \otimes \mathbf{K})\,\mathrm{vec}(\mathbf{P}) \in \mathbb{R}^{pq}$.

By the standard Kronecker-vec identity $(A \otimes B)\,\mathrm{vec}(X) = \mathrm{vec}(BXA^\top)$:

$$\mathbf{U}_1 = \mathbf{K}\mathbf{P}\mathbf{Z}^\top \in \mathbb{R}^{q \times p}, \qquad \mathbf{u}_1 = \mathrm{vec}(\mathbf{U}_1).$$

- $\mathbf{K}\mathbf{P}$: $O(q^2 r)$ flops.
- $(\mathbf{K}\mathbf{P})\mathbf{Z}^\top$: $O(qpr)$ flops.
- **Subtotal:** $O(q^2 r + qpr)$.

**Step 2.** Compute $\mathbf{u}_2 = \mathbf{S}\,\mathbf{u}_1 \in \mathbb{R}^n$.

Since $\mathbf{S}$ is sparse with $\mathrm{nnz}(\mathbf{S}) \leq nq$:

- **Cost:** $O(nq)$ flops.

**Step 3.** Compute $\mathbf{u}_3 = \mathbf{S}^\top \mathbf{u}_2 \in \mathbb{R}^{pq}$.

This is the adjoint (transpose) sparse matrix-vector product:

- **Cost:** $O(nq)$ flops.

**Step 4.** Compute $\mathbf{u}_4 = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{u}_3 \in \mathbb{R}^{rq}$.

Reshape $\mathbf{u}_3$ as $\mathbf{U}_3 \in \mathbb{R}^{q \times p}$. Using $(A \otimes B)^\top = A^\top \otimes B^\top$ and the vec identity:

$$\mathbf{U}_4 = \mathbf{K}^\top \mathbf{U}_3\,\mathbf{Z} = \mathbf{K}\,\mathbf{U}_3\,\mathbf{Z} \in \mathbb{R}^{q \times r},$$

where the second equality uses the **hypothesis that $\mathbf{K}$ is symmetric** ($\mathbf{K}^\top = \mathbf{K}$, which holds for kernel Gram matrices).

- $\mathbf{K}\mathbf{U}_3$: $O(q^2 p)$ flops.
- $(\mathbf{K}\mathbf{U}_3)\mathbf{Z}$: $O(qpr)$ flops.
- **Subtotal:** $O(q^2 p + qpr)$.

**Step 5.** Compute the regularization term $\lambda(\mathbf{I}_r \otimes \mathbf{K})\,\mathrm{vec}(\mathbf{P}) = \lambda\,\mathrm{vec}(\mathbf{K}\mathbf{P})$.

- **Cost:** $O(q^2 r)$ flops.

**Step 6.** Assemble the result:

$$\mathbf{v} = \mathrm{vec}(\mathbf{U}_4) + \lambda\,\mathrm{vec}(\mathbf{K}\mathbf{P}).$$

- **Cost:** $O(qr)$ flops.

**Total matrix-vector product cost per iteration:**

$$C_{\mathrm{mv}} = O(q^2 p + q^2 r + qpr + nq). \tag{3}$$

Since $r < q$ and typically $p$ is moderate, the dominant term is $O(q^2 p)$. **No computation involves $N$-dimensional objects.**

---

### 4. Preconditioner Selection

We analyze two preconditioners of increasing sophistication.

#### 4.1 Regularization-Based Preconditioner

**Choice:**
$$\mathbf{M} = \lambda(\mathbf{I}_r \otimes \mathbf{K}). \tag{4}$$

Since $\mathbf{K} \succ 0$ and $\lambda > 0$, $\mathbf{M} \succ 0$.

**Solving $\mathbf{M}\mathbf{z} = \mathbf{r}$:** Reshape $\mathbf{r}$ as $\mathbf{R} \in \mathbb{R}^{q \times r}$. The system decouples into $r$ independent $q \times q$ systems:

$$\lambda \mathbf{K}\,\mathbf{z}^{(\ell)} = \mathbf{r}^{(\ell)}, \qquad \ell = 1, \ldots, r,$$

where $\mathbf{z}^{(\ell)}$ and $\mathbf{r}^{(\ell)}$ are the $\ell$-th columns of the reshaped matrices.

**Precomputation:** Cholesky factorization $\mathbf{K} = \mathbf{L}\mathbf{L}^\top$, costing $O(q^3/3)$ flops, performed once.

**Per-iteration cost:** $r$ triangular solves (forward and back substitution), costing $O(q^2 r)$ flops.

#### 4.2 Low-Rank Corrected Preconditioner via Woodbury

Since $\mathrm{rank}(\mathbf{A}_{\mathrm{data}}) \leq \min(n, qr) = n$ (because $\mathbf{A}_{\mathrm{data}} = \mathbf{C}^\top \mathbf{C}$ with $\mathbf{C} = \mathbf{S}(\mathbf{Z} \otimes \mathbf{K}) \in \mathbb{R}^{n \times qr}$), we can apply the Woodbury matrix identity to obtain the exact inverse:

$$\mathbf{A}^{-1} = \mathbf{M}_0^{-1} - \mathbf{M}_0^{-1}\mathbf{C}^\top\!\left(\mathbf{I}_n + \mathbf{C}\mathbf{M}_0^{-1}\mathbf{C}^\top\right)^{-1}\!\mathbf{C}\,\mathbf{M}_0^{-1}, \tag{5}$$

where $\mathbf{M}_0 = \lambda(\mathbf{I}_r \otimes \mathbf{K})$.

**Remark.** This is a *direct solver* expressed in factored form, not merely a preconditioner. When used within PCG, it yields convergence in exactly one iteration (in exact arithmetic). Its value lies in the structured computation that avoids forming the full $qr \times qr$ system.

**Precomputation:**

1. Form $\mathbf{C} = \mathbf{S}(\mathbf{Z} \otimes \mathbf{K}) \in \mathbb{R}^{n \times qr}$: For each row of $\mathbf{S}$ (sparse, $\leq q$ nonzeros), multiply by $(\mathbf{Z} \otimes \mathbf{K})$. Cost: $O(nq^2r)$ using the Kronecker structure, or $O(nqr)$ if exploiting sparsity row-by-row.

2. Form $\mathbf{D} = \mathbf{C}\mathbf{M}_0^{-1}\mathbf{C}^\top \in \mathbb{R}^{n \times n}$: Compute $\mathbf{C}\mathbf{M}_0^{-1} = \frac{1}{\lambda}\mathbf{C}(\mathbf{I}_r \otimes \mathbf{K}^{-1})$, which requires applying $\mathbf{K}^{-1}$ to $r$ blocks of $\mathbf{C}^\top$. Using the precomputed Cholesky factor: $O(nq r)$ for the solves, then $O(n^2 qr)$ for the outer product. Total: $O(n^2 qr)$.

3. Factor $\mathbf{I}_n + \mathbf{D}$: Cholesky factorization, $O(n^3)$.

**Total precomputation:** $O(nq^2 r + n^2 qr + n^3)$. Since $n < q$, this simplifies to $O(nq^2 r)$.

**Per-application cost:** Two solves with $\mathbf{M}_0$ ($O(q^2 r)$ each), two multiplications by $\mathbf{C}$ or $\mathbf{C}^\top$ ($O(nqr)$ each), one solve with $\mathbf{I}_n + \mathbf{D}$ ($O(n^2)$). Total: $O(q^2 r + nqr + n^2)$.

#### 4.3 Practical Recommendation

| Regime | Recommended Approach | Rationale |
|--------|---------------------|-----------|
| $n \ll q$, moderate $r$ | Woodbury direct solve (5) | Precomputation $O(nq^2r)$ is modest; yields exact solution |
| $n$ close to $q$ | PCG with preconditioner (4) | Avoids $O(n^2 qr)$ precomputation; few iterations needed |
| Repeated solves (varying $\mathbf{B}$) | Woodbury with cached factors | Amortizes precomputation over multiple right-hand sides |

---

### 5. Convergence Analysis

**Theorem 1** (PCG convergence guarantee). *Assume $\mathbf{K} \succ 0$, $\lambda > 0$, and let $\mathbf{M} = \lambda(\mathbf{I}_r \otimes \mathbf{K})$. Then in exact arithmetic, PCG applied to system (1) with preconditioner $\mathbf{M}$ converges in at most $\min(n+1,\, qr)$ iterations.*

*Proof.* The preconditioned system has coefficient matrix:

$$\mathbf{M}^{-1}\mathbf{A} = \mathbf{I}_{qr} + \frac{1}{\lambda}(\mathbf{I}_r \otimes \mathbf{K}^{-1})\,\mathbf{A}_{\mathrm{data}}.$$

Since $\mathbf{A}_{\mathrm{data}} = \mathbf{C}^\top \mathbf{C}$ with $\mathbf{C} \in \mathbb{R}^{n \times qr}$, we have $\mathrm{rank}(\mathbf{A}_{\mathrm{data}}) \leq n$. Therefore $\frac{1}{\lambda}(\mathbf{I}_r \otimes \mathbf{K}^{-1})\mathbf{A}_{\mathrm{data}}$ also has rank at most $n$ (since $\mathbf{I}_r \otimes \mathbf{K}^{-1}$ is invertible and does not reduce rank).

Consequently, $\mathbf{M}^{-1}\mathbf{A}$ has eigenvalue 1 with multiplicity at least $qr - n$, and at most $n$ additional eigenvalues $\mu_1, \ldots, \mu_n > 1$ (they exceed 1 since $\mathbf{A}_{\mathrm{data}} \succeq 0$ and $\mathbf{I}_r \otimes \mathbf{K}^{-1} \succ 0$, making the perturbation positive semidefinite).

**Note on the M-inner product.** PCG with preconditioner $\mathbf{M}$ applied to $\mathbf{A}\mathbf{w} = \mathbf{b}$ is equivalent to standard CG applied to $\mathbf{M}^{-1/2}\mathbf{A}\mathbf{M}^{-1/2}\tilde{\mathbf{w}} = \mathbf{M}^{-1/2}\mathbf{b}$. The matrix $\hat{\mathbf{A}} = \mathbf{M}^{-1/2}\mathbf{A}\mathbf{M}^{-1/2}$ is symmetric and has the same eigenvalues as $\mathbf{M}^{-1}\mathbf{A}$ (since they are similar via $\mathbf{M}^{1/2}$). Thus $\hat{\mathbf{A}}$ has at most $n+1$ distinct eigenvalues.

By the classical result that CG produces the exact solution in at most $d$ iterations, where $d$ is the number of distinct eigenvalues of the system matrix (see, e.g., [Greenbaum, *Iterative Methods for Solving Linear Systems*, SIAM, 1997, Theorem 3.4], or [Trefethen & Bau, *Numerical Linear Algebra*, SIAM, 1997, Lecture 38]):

$$\text{CG iterations} \leq |\{1\} \cup \{\mu_1, \ldots, \mu_n\}| \leq n + 1.$$

This bound holds in exact arithmetic. $\square$

**Remark on finite-precision effects.** In floating-point arithmetic, the exact $n+1$ iteration bound may not hold due to loss of orthogonality among CG search directions. However, the *effective* convergence rate is still governed by the clustered spectrum. Since $qr - n$ eigenvalues are exactly 1 and the remaining $n$ eigenvalues are bounded in $[1, 1 + \lambda^{-1}\|\mathbf{K}^{-1}\|\,\|\mathbf{A}_{\mathrm{data}}\|]$, the standard CG error bound gives:

$$\frac{\|\mathbf{w}_j - \mathbf{w}^*\|_{\mathbf{A}}}{\|\mathbf{w}_0 - \mathbf{w}^*\|_{\mathbf{A}}} \leq 2\left(\frac{\sqrt{\kappa_{\mathrm{eff}}} - 1}{\sqrt{\kappa_{\mathrm{eff}}} + 1}\right)^{\max(j-n,\,0)},$$

where $\kappa_{\mathrm{eff}} = \mu_{\max}/\mu_{\min}$ is the condition number restricted to the $n$ non-unit eigenvalues. After $n$ iterations "absorb" the outlier eigenvalues, subsequent convergence is immediate. In practice, convergence in $O(n)$ iterations is reliably observed.

---

### 6. Complete Complexity Analysis

#### 6.1 Per-Iteration Cost

| Operation | Cost |
|-----------|------|
| Matrix-vector product $\mathbf{A}\mathbf{p}$ (§3) | $O(q^2 p + q^2 r + qpr + nq)$ |
| Preconditioner solve $\mathbf{M}\mathbf{z} = \mathbf{r}$ (§4.1) | $O(q^2 r)$ |
| Inner products and vector updates | $O(qr)$ |
| **Total per iteration** | $O(q^2(p + r) + qpr + nq)$ |

#### 6.2 Total Cost

With at most $n + 1$ iterations (Theorem 1):

| Component | Cost |
|-----------|------|
| Cholesky precomputation | $O(q^3)$ |
| Right-hand side computation | $O(q^2 r)$ |
| PCG iterations: $(n+1) \times O(q^2(p+r) + qpr + nq)$ | $O(nq^2 p + nq^2 r + nqpr + n^2 q)$ |
| **Total** | $O(q^3 + nq^2 p + nqpr + n^2 q)$ |

Since $n, r < q$, this simplifies to:

$$\boxed{C_{\mathrm{total}} = O(q^3 + nq^2 p).} \tag{6}$$

#### 6.3 Storage Requirements

| Object | Size |
|--------|------|
| $\mathbf{K}$ and its Cholesky factor $\mathbf{L}$ | $O(q^2)$ |
| $\mathbf{Z}$ | $O(pr)$ |
| $\mathbf{S}$ (sparse) | $O(nq)$ |
| CG vectors ($\mathbf{w}, \mathbf{r}, \mathbf{z}, \mathbf{p}, \mathbf{v}$) | $O(qr)$ |
| Intermediate matrices ($\mathbf{U}_1, \mathbf{U}_3$, etc.) | $O(qp)$ |
| **Total** | $O(q^2 + nq + qp)$ |

#### 6.4 Comparison with Alternative Methods

| Method | Arithmetic Cost | Storage | $N$-dependence |
|--------|----------------|---------|----------------|
| Naïve (through $N$-space) | $O(Nqr + Npr)$ | $O(Nq)$ | **Yes — prohibited** |
| Direct Cholesky on $\mathbf{A}$ | $O(q^3 r^3 + nq^2 r^2)$ | $O(q^2 r^2)$ | No |
| Woodbury direct (§4.2) | $O(nq^2 r + n^3)$ | $O(q^2 + n^2 + nqr)$ | No |
| **PCG (this work)** | $O(q^3 + nq^2 p)$ | $O(q^2 + nq + qp)$ | **No** |

The PCG approach is advantageous over direct Cholesky when $r$ is not negligible (avoiding the $r^3$ factor) and over the Woodbury approach when $p$ is small relative to $qr$ or when the factored form is not needed for multiple right-hand sides.

---

### 7. Summary Theorem

**Theorem 2** (Main result). *Consider the mode-$k$ subproblem (1) under the constraint $n, r < q \ll N$, with $\mathbf{K} \in \mathbb{R}^{q \times q}$ symmetric positive definite and $\lambda > 0$. The PCG algorithm (Algorithm 1) with preconditioner $\mathbf{M} = \lambda(\mathbf{I}_r \otimes \mathbf{K})$, using the matrix-vector product procedure of §3, satisfies:*

1. **Correctness:** *The algorithm produces the unique solution of (1).*

2. **Convergence:** *In exact arithmetic, convergence occurs in at most $n + 1$ iterations, where $n = |\Omega|$ is the number of observed entries.*

3. **Complexity:** *The total arithmetic cost is $O(q^3 + nq^2 p)$, with storage $O(q^2 + nq + qp)$.*

4. **$N$-independence:** *No computation or storage scales with the ambient dimension $N$. The dependence on $N$ is entirely absorbed into the precomputed sparse sampling operator $\mathbf{S} \in \mathbb{R}^{n \times qp}$.*

*Proof.* Statement (1) follows from the SPD property of $\mathbf{A}$ (Proposition 1) and the well-posedness of CG for SPD systems. Statement (2) is Theorem 1. Statement (3) follows from the analysis in §6.2. Statement (4) follows from the observation that all matrices appearing in the computation—$\mathbf{K} \in \mathbb{R}^{q \times q}$, $\mathbf{Z} \in \mathbb{R}^{p \times r}$, $\mathbf{S} \in \mathbb{R}^{n \times qp}$, and all intermediate quantities—have dimensions depending only on $(n, q, r, p)$, none of which equals $N$. The reduction from $N$ to $q$ dimensions is achieved through the basis expansion that defines the model, with $\mathbf{S}$ encoding the evaluation of $q$ basis functions at the $n$ observed points. $\square$