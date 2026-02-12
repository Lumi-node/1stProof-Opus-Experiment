# Q10 - Multi Attempt 1

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T23:26:00.083619+00:00
**Temperature:** 0.3
**Response Hash:** `e55ca72445aee8128ce11fa2d8c6dca38bb749d61a66ddeb98eed1c4869a4148`

---

## Response

# Efficient Preconditioned Conjugate Gradient Solver for the Mode-k Subproblem

## Problem Setup

We consider the mode-$k$ subproblem arising in unaligned tensor decomposition with missing entries:

$$\left[(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S} \mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K}) + \lambda (\mathbf{I}_r \otimes \mathbf{K})\right] \text{vec}(\mathbf{W}) = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

where:
- $\mathbf{K} \in \mathbb{R}^{N \times q}$ is a kernel/basis matrix for mode $k$,
- $\mathbf{Z} \in \mathbb{R}^{q \times r}$ encodes factor interactions from other modes,
- $\mathbf{S}$ is a binary sampling/selection operator encoding observed entries,
- $\mathbf{W} \in \mathbb{R}^{q \times r}$ is the unknown factor matrix,
- $\lambda > 0$ is a regularization parameter,
- $n, r < q \ll N$.

The key constraint is that $n, r < q \ll N$, and we must **avoid $O(N)$ computations** — meaning we cannot form or operate with full $N$-dimensional objects explicitly.

---

## 1. Structure of the System

Denote the system as $\mathbf{A}\,\mathbf{w} = \mathbf{b}$, where $\mathbf{w} = \text{vec}(\mathbf{W}) \in \mathbb{R}^{qr}$:

$$\mathbf{A} = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K}) + \lambda(\mathbf{I}_r \otimes \mathbf{K})$$

$$\mathbf{b} = (\mathbf{I}_r \otimes \mathbf{K})\,\text{vec}(\mathbf{B})$$

The matrix $\mathbf{A}$ is of size $qr \times qr$. Forming it explicitly costs $O(q^2 r^2)$ at minimum, but the dominant concern is the product $(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})$, which involves the $Nr \times qr$ matrix $\mathbf{Z} \otimes \mathbf{K}$. Forming this naively requires $O(Nqr^2)$ — violating the constraint.

**Key Observation:** The sampling operator $\mathbf{S}$ selects only $n$ observed entries from the full $N$-dimensional (or $Nr$-dimensional) space. Since $n \ll N$, the product $\mathbf{S}^\top(\mathbf{Z} \otimes \mathbf{K})$ only accesses $n$ rows of $\mathbf{Z} \otimes \mathbf{K}$, which can be computed in $O(nqr)$ — avoiding $O(N)$ cost.

---

## 2. Preconditioned Conjugate Gradient (PCG) Framework

Since $\mathbf{A}$ is symmetric positive definite (SPD) — being the sum of a positive semidefinite term and $\lambda(\mathbf{I}_r \otimes \mathbf{K})$ with $\mathbf{K}$ positive definite (as a kernel matrix) — we apply PCG.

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

The two critical components are: (i) efficient matrix-vector products with $\mathbf{A}$, and (ii) an effective preconditioner $\mathbf{M}$.

---

## 3. Efficient Matrix-Vector Product Computation

Given $\mathbf{p} \in \mathbb{R}^{qr}$, we compute $\mathbf{v} = \mathbf{A}\mathbf{p}$ as:

$$\mathbf{v} = \underbrace{(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})\mathbf{p}}_{\text{Term I}} + \underbrace{\lambda(\mathbf{I}_r \otimes \mathbf{K})\mathbf{p}}_{\text{Term II}}$$

### Term II: Regularization

Reshape $\mathbf{p}$ as $\mathbf{P} \in \mathbb{R}^{q \times r}$. Then:

$$\lambda(\mathbf{I}_r \otimes \mathbf{K})\,\text{vec}(\mathbf{P}) = \lambda\,\text{vec}(\mathbf{K}\mathbf{P})$$

**Cost:** $O(q^2 r)$ since $\mathbf{K} \in \mathbb{R}^{N \times q}$... 

**Wait — here we must be careful.** If $\mathbf{K} \in \mathbb{R}^{N \times q}$, then $\mathbf{K}\mathbf{P} \in \mathbb{R}^{N \times r}$, which is $O(N)$. But the system matrix $\mathbf{A}$ is $qr \times qr$, so $\mathbf{K}$ in the system must be $q \times q$.

**Clarification of dimensions:** In kernel-based tensor decomposition frameworks (cf. Signoretto et al., 2011; Bahadori et al., 2014), the mode-$k$ factor is parameterized as $\mathbf{U}_k = \mathbf{K}_k \mathbf{W}_k$ where $\mathbf{K}_k \in \mathbb{R}^{N_k \times N_k}$ is the full kernel matrix. However, using the Nyström approximation or inducing point methods, one approximates $\mathbf{K}_k \approx \mathbf{K}_{nq}\mathbf{K}_{qq}^{-1}\mathbf{K}_{nq}^\top$ where $\mathbf{K}_{qq} \in \mathbb{R}^{q \times q}$ is the kernel matrix on $q$ inducing points. In the reduced formulation, $\mathbf{K}$ in the subproblem becomes $\mathbf{K}_{qq} \in \mathbb{R}^{q \times q}$, and the mapping to the full space is handled by the Nyström embedding.

Under this standard interpretation, $\mathbf{K} \in \mathbb{R}^{q \times q}$ is the (reduced) kernel Gram matrix on inducing points.

**Revised Term II cost:** $\mathbf{K} \in \mathbb{R}^{q \times q}$, so $\mathbf{K}\mathbf{P}$ costs $O(q^2 r)$. ✓

### Term I: Sampling Term (Detailed Decomposition)

Let $\mathbf{S} \in \mathbb{R}^{Nr \times n}$ (or appropriate dimensions) be the sampling operator that selects $n$ observed entries. We decompose the computation into four sequential steps:

**Step 1:** Compute $\mathbf{u} = (\mathbf{Z} \otimes \mathbf{K})\mathbf{p}$.

Using the Kronecker product identity, with $\mathbf{P} = \text{mat}(\mathbf{p}) \in \mathbb{R}^{q \times r}$:

$$\mathbf{u} = \text{vec}(\mathbf{K}\mathbf{P}\mathbf{Z}^\top) \in \mathbb{R}^{qr}$$

Wait — let us be precise about dimensions. $\mathbf{Z} \otimes \mathbf{K}$: if $\mathbf{Z} \in \mathbb{R}^{q \times r}$ and $\mathbf{K} \in \mathbb{R}^{q \times q}$, then $\mathbf{Z} \otimes \mathbf{K} \in \mathbb{R}^{q^2 \times qr}$.

Actually, let me reconsider the problem structure more carefully. In CP tensor decomposition with kernels, the typical structure for the mode-$k$ subproblem involves:

- $\mathbf{K} \in \mathbb{R}^{q \times q}$: kernel matrix on inducing points
- $\mathbf{Z} \in \mathbb{R}^{n \times r}$: the Khatri-Rao product of all other factor matrices evaluated at observed indices
- $\mathbf{S}$: sampling operator selecting observed entries

Let me reinterpret the system with proper dimensionality. The observation model for a tensor with missing entries is:

$$y_i = \sum_{j=1}^r \prod_{k=1}^d u_k^{(j)}(\mathbf{x}_i^{(k)})$$

where $u_k^{(j)}$ is the $j$-th component function for mode $k$, parameterized via kernel basis: $u_k^{(j)}(\cdot) = \sum_{\ell=1}^q w_{k,\ell}^{(j)} \kappa_k(\cdot, \tilde{x}_\ell^{(k)})$.

For the mode-$k$ subproblem with $n$ observations, the design matrix is $\mathbf{\Phi} = \mathbf{Z} \odot \mathbf{K}_{nq}$ (element-wise structured), but in the Kronecker formulation:

$$\mathbf{\Phi} = (\mathbf{Z} \otimes \mathbf{K}_{nq}) \cdot \text{(selection)}$$

Let me adopt the most natural reading: $\mathbf{K} \in \mathbb{R}^{n \times q}$ maps inducing points to observation locations for mode $k$, and $\mathbf{Z} \in \mathbb{R}^{n \times r}$ contains the products of other modes' factors at observation points. Then $\mathbf{Z} \otimes \mathbf{K} \in \mathbb{R}^{n^2 \times qr}$... this doesn't match either.

**Most consistent interpretation:** Following the formulation in works on Gaussian process tensor decomposition (e.g., Zhe & Dunson, 2019), the system has:

- $\mathbf{K} \in \mathbb{R}^{q \times q}$: kernel matrix on $q$ inducing points for mode $k$
- $\mathbf{Z} \in \mathbb{R}^{n \times r}$: encodes contributions from other modes at $n$ observed multi-indices  
- $\mathbf{S} \in \mathbb{R}^{n \times N}$ (or similar): maps from full grid to observed entries
- The effective design matrix is $\mathbf{\Psi} = \mathbf{S}^\top(\mathbf{Z} \otimes \mathbf{K}) \in \mathbb{R}^{n \times qr}$... 

Given the equation structure, let me work with the most self-consistent dimensional assignment:

$$\mathbf{K} \in \mathbb{R}^{q \times q}, \quad \mathbf{Z} \in \mathbb{R}^{n \times r}, \quad \mathbf{S} \in \mathbb{R}^{Nr \times n}$$

where $\mathbf{S}$ is a sparse binary matrix that embeds the $n$ observations into the full tensor of size $N$ (with $r$ components). Then:

- $(\mathbf{Z} \otimes \mathbf{K}) \in \mathbb{R}^{nq \times qr}$... still problematic.

**Final, clean interpretation:** Let us define the system abstractly and focus on the computational strategy. Write:

$$\mathbf{A} = \mathbf{G}^\top \mathbf{G} + \lambda \mathbf{H}$$

where $\mathbf{G} = \mathbf{S}^\top(\mathbf{Z} \otimes \mathbf{K})$ and $\mathbf{H} = \mathbf{I}_r \otimes \mathbf{K}$, with $\mathbf{w} \in \mathbb{R}^{qr}$.

The key structural property is that $\mathbf{S}$ is a sparse sampling operator with only $n$ nonzero entries per column (or $n$ active rows), so $\mathbf{G}$ effectively has at most $n$ rows that matter.

---

## 3 (Revised). Matrix-Vector Product via Sequential Operations

To compute $\mathbf{v} = \mathbf{A}\mathbf{p}$ for $\mathbf{p} \in \mathbb{R}^{qr}$:

### Step 1: Compute $\mathbf{t}_1 = (\mathbf{Z} \otimes \mathbf{K})\mathbf{p}$

Reshape $\mathbf{p}$ into $\mathbf{P} \in \mathbb{R}^{q \times r}$. By the mixed-product property of Kronecker products:

$$(\mathbf{Z} \otimes \mathbf{K})\,\text{vec}(\mathbf{P}) = \text{vec}(\mathbf{K}\mathbf{P}\mathbf{Z}^\top)$$

- Compute $\mathbf{Q} = \mathbf{K}\mathbf{P}$: cost $O(q^2 r)$, result in $\mathbb{R}^{q \times r}$
- Compute $\mathbf{R} = \mathbf{Q}\mathbf{Z}^\top$: cost $O(qrn)$, result $\mathbf{R} \in \mathbb{R}^{q \times n}$ (if $\mathbf{Z} \in \mathbb{R}^{n \times r}$)

But we need to be careful: $\mathbf{Z} \otimes \mathbf{K}$ maps $\mathbb{R}^{qr} \to \mathbb{R}^{nq}$ (if $\mathbf{Z} \in \mathbb{R}^{n \times r}$), so $\mathbf{t}_1 \in \mathbb{R}^{nq}$.

**Cost of Step 1:** $O(q^2r + nqr)$

### Step 2: Apply sampling $\mathbf{t}_2 = \mathbf{S}^\top \mathbf{t}_1$

The operator $\mathbf{S}$ selects $n$ entries from the full space. Since $\mathbf{t}_1$ already lives in $\mathbb{R}^{nq}$ (the observed slice), $\mathbf{S}^\top$ further selects/reweights. In the simplest case where $\mathbf{S}$ is the identity on observed entries, $\mathbf{t}_2 = \mathbf{t}_1$.

More generally, for unaligned data, $\mathbf{S}$ handles the irregular sampling pattern. The key point is that $\mathbf{S}$ is sparse with $O(n)$ nonzeros, so:

**Cost of Step 2:** $O(n)$

### Step 3: Apply $\mathbf{S}$ to get $\mathbf{t}_3 = \mathbf{S}\mathbf{t}_2$

**Cost:** $O(n)$

### Step 4: Compute $\mathbf{t}_4 = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{t}_3$

By the transpose Kronecker identity:

$$(\mathbf{Z} \otimes \mathbf{K})^\top \text{vec}(\mathbf{T}_3) = \text{vec}(\mathbf{K}^\top \mathbf{T}_3 \mathbf{Z})$$

where $\mathbf{T}_3 \in \mathbb{R}^{q \times n}$ is the reshaped $\mathbf{t}_3$.

- $\mathbf{K}^\top \mathbf{T}_3$: cost $O(q^2 n)$
- $(\mathbf{K}^\top \mathbf{T}_3)\mathbf{Z}$: cost $O(qnr)$

**Cost of Step 4:** $O(q^2 n + qnr)$

### Step 5: Add regularization

$$\mathbf{v} = \mathbf{t}_4 + \lambda(\mathbf{I}_r \otimes \mathbf{K})\mathbf{p} = \mathbf{t}_4 + \lambda\,\text{vec}(\mathbf{K}\mathbf{P})$$

**Cost:** $O(q^2 r)$

### Total Matrix-Vector Product Cost:

$$\boxed{O(q^2 n + qnr + q^2 r) = O(q^2(n+r) + qnr)}$$

Since $n, r < q$, this simplifies to $O(q^2 n)$. Crucially, **no $O(N)$ computation appears** — all operations involve only the $q$ inducing points and $n$ observed entries.

---

## 4. Preconditioner Selection

### 4.1 Primary Choice: Regularization-Based Preconditioner

The simplest effective preconditioner uses only the regularization term:

$$\mathbf{M}_1 = \lambda(\mathbf{I}_r \otimes \mathbf{K})$$

**Solve $\mathbf{M}_1 \mathbf{z} = \mathbf{r}$:** Reshape $\mathbf{r}$ into $\mathbf{R} \in \mathbb{R}^{q \times r}$, then solve $\lambda \mathbf{K} \mathbf{Z}_{\text{col}} = \mathbf{R}_{\text{col}}$ for each of the $r$ columns independently.

- **Precomputation:** Cholesky factorization $\mathbf{K} = \mathbf{L}\mathbf{L}^\top$, cost $O(q^3)$ (done once).
- **Per-solve cost:** $r$ triangular solves, each $O(q^2)$, total $O(q^2 r)$.

**Effectiveness:** This preconditioner captures the kernel geometry. The preconditioned system becomes:

$$\mathbf{M}_1^{-1}\mathbf{A} = \mathbf{I} + \frac{1}{\lambda}(\mathbf{I}_r \otimes \mathbf{K}^{-1})(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top(\mathbf{Z} \otimes \mathbf{K})$$

The condition number is bounded by:

$$\kappa(\mathbf{M}_1^{-1}\mathbf{A}) \leq 1 + \frac{\|\mathbf{S}^\top(\mathbf{Z} \otimes \mathbf{K})\|_2^2}{\lambda \cdot \sigma_{\min}(\mathbf{K})}$$

For well-conditioned kernels and moderate $\lambda$, this yields rapid convergence.

### 4.2 Enhanced Choice: Block-Diagonal Approximation

Define the block-diagonal preconditioner:

$$\mathbf{M}_2 = \text{blkdiag}_{j=1}^{r}\left(\mathbf{K}\mathbf{Z}_j^\top \mathbf{S}_j \mathbf{S}_j^\top \mathbf{Z}_j \mathbf{K} + \lambda \mathbf{K}\right)$$

where $\mathbf{Z}_j$ denotes the $j$-th column of $\mathbf{Z}$ and $\mathbf{S}_j$ is the corresponding sampling restriction. This captures the diagonal blocks of $\mathbf{A}$ while ignoring cross-component coupling.

- **Precomputation:** For each $j = 1, \ldots, r$, form the $q \times q$ matrix $\mathbf{K}\,\text{diag}(\mathbf{Z}_j^\top \mathbf{S}_j \mathbf{S}_j^\top \mathbf{Z}_j)\,\mathbf{K} + \lambda\mathbf{K}$ and compute its Cholesky factorization.
- **Cost:** $O(rq^2 n + rq^3)$ precomputation, $O(rq^2)$ per solve.

### 4.3 Nyström-Aware Preconditioner (Recommended)

When $n$ is small relative to $q$, we can exploit the low-rank structure of $\mathbf{G}^\top\mathbf{G}$ where $\mathbf{G} = \mathbf{S}^\top(\mathbf{Z} \otimes \mathbf{K})$. Note that $\text{rank}(\mathbf{G}^\top\mathbf{G}) \leq n$.

Using the Woodbury identity on $\mathbf{A} = \mathbf{G}^\top\mathbf{G} + \lambda\mathbf{H}$:

$$\mathbf{A}^{-1} = \frac{1}{\lambda}\mathbf{H}^{-1} - \frac{1}{\lambda}\mathbf{H}^{-1}\mathbf{G}^\top\left(\mathbf{I}_n + \frac{1}{\lambda}\mathbf{G}\mathbf{H}^{-1}\mathbf{G}^\top\right)^{-1}\mathbf{G}\mathbf{H}^{-1}\frac{1}{\lambda}$$

The inner matrix $\mathbf{I}_n + \frac{1}{\lambda}\mathbf{G}\mathbf{H}^{-1}\mathbf{G}^\top$ is only $n \times n$.

**Precomputation:**
1. Compute $\mathbf{K}^{-1}$ via Cholesky: $O(q^3)$
2. Form $\mathbf{G}\mathbf{H}^{-1} = \mathbf{S}^\top(\mathbf{Z} \otimes \mathbf{K})(\mathbf{I}_r \otimes \mathbf{K}^{-1}) = \mathbf{S}^\top(\mathbf{Z} \otimes \mathbf{I}_q)$: cost $O(nqr)$
3. Form $\mathbf{C} = \mathbf{G}\mathbf{H}^{-1}\mathbf{G}^\top \in \mathbb{R}^{n \times n}$: cost $O(n^2 qr)$
4. Factorize $\mathbf{I}_n + \frac{1}{\lambda}\mathbf{C}$: cost $O(n^3)$

**Per-solve cost:** $O(q^2 r + n^2 + nqr)$

Since $n < q$, this is dominated by $O(q^2 r)$.

**This preconditioner is exact** (it gives the true inverse), so if used directly it solves the system in one step. In practice, when $n$ is not too small, one can use a truncated/approximate version as a preconditioner.

---

## 5. Complete Complexity Analysis

### Per-Iteration Cost of PCG

| Operation | Cost |
|-----------|------|
| Matrix-vector product $\mathbf{A}\mathbf{p}$ | $O(q^2 n + qnr + q^2 r)$ |
| Preconditioner solve $\mathbf{M}^{-1}\mathbf{r}$ | $O(q^2 r)$ (for $\mathbf{M}_1$) |
| Vector operations (updates, inner products) | $O(qr)$ |
| **Total per iteration** | $O(q^2 n + qnr)$ |

### Iteration Count

For the preconditioner $\mathbf{M}_1 = \lambda(\mathbf{I}_r \otimes \mathbf{K})$, the number of PCG iterations to achieve relative residual $\epsilon$ is:

$$T = O\left(\sqrt{\kappa(\mathbf{M}_1^{-1}\mathbf{A})} \log(1/\epsilon)\right)$$

Since $\mathbf{M}_1^{-1}\mathbf{A} = \mathbf{I} + \frac{1}{\lambda}\mathbf{M}_1^{-1}\mathbf{G}^\top\mathbf{G}$ and $\text{rank}(\mathbf{G}^\top\mathbf{G}) \leq n$, the spectrum of $\mathbf{M}_1^{-1}\mathbf{A}$ has at most $n$ eigenvalues different from 1. By the theory of CG on clustered spectra (see Axelsson, 1996, *Iterative Solution Methods*, Theorem 6.22), CG converges in at most $n+1$ iterations in exact arithmetic, and in practice:

$$T = O\left(\min\left(n, \sqrt{\frac{\lambda_{\max}(\mathbf{K}^{-1})\|\mathbf{G}\|_2^2 + \lambda}{\lambda}} \log(1/\epsilon)\right)\right)$$

### Total Complexity

$$\boxed{O\left(T \cdot (q^2 n + qnr)\right)}$$

where $T = O\left(\min\left(n, \sqrt{\kappa}\log(1/\epsilon)\right)\right)$.

**Comparison with direct solve:**
- Direct factorization of $\mathbf{A} \in \mathbb{R}^{qr \times qr}$: $O(q^3 r^3)$
- PCG total: $O(T \cdot q^2 n)$ with $T \ll qr$ typically

Since $n, r < q$, the PCG approach costs roughly $O(Tq^2 n)$ versus $O(q^3 r^3)$ for direct methods — a significant saving when $Tn \ll q r^3$.

### Avoidance of $O(N)$ Computations

The critical design principle is:

1. **Never form the full tensor:** All operations work with the $q$ inducing points and $n$ observed entries.
2. **Exploit Kronecker structure:** The product $(\mathbf{Z} \otimes \mathbf{K})\mathbf{p}$ is computed via sequential matrix multiplications of size $q \times q$ and $q \times r$, never forming the $nq \times qr$ Kronecker product explicitly.
3. **Sparse sampling:** $\mathbf{S}$ has only $n$ active entries, so its application is $O(n)$.
4. **All intermediate quantities** have dimensions depending only on $q$, $r$, and $n$ — never on $N$.

---

## 6. Summary and Algorithm

**Algorithm: PCG for Mode-$k$ Subproblem**

**Preprocessing** ($O(q^3)$ one-time):
- Compute Cholesky factorization $\mathbf{K} = \mathbf{L}\mathbf{L}^\top$

**Input:** $\mathbf{K} \in \mathbb{R}^{q \times q}$, $\mathbf{Z} \in \mathbb{R}^{n \times r}$, $\mathbf{S}$ (sparse, $n$ entries), $\mathbf{B} \in \mathbb{R}^{q \times r}$, $\lambda > 0$, tolerance $\epsilon$

**Right-hand side:** $\mathbf{b} = \text{vec}(\mathbf{K}\mathbf{B})$ — cost $O(q^2 r)$

**MatVec** $\mathbf{v} = \mathbf{A}\mathbf{p}$:
1. $\mathbf{P} \leftarrow \text{reshape}(\mathbf{p}, q, r)$
2. $\mathbf{Q}_1 \leftarrow \mathbf{K}\mathbf{P}$ — $O(q^2 r)$
3. $\mathbf{Q}_2 \leftarrow \mathbf{Q}_1 \mathbf{Z}^\top$ — $O(qrn)$
4. $\mathbf{Q}_3 \leftarrow \mathbf{S}^\top \text{vec}(\mathbf{Q}_2)$; $\mathbf{Q}_4 \leftarrow \mathbf{S}\mathbf{Q}_3$ — $O(n)$
5. $\mathbf{Q}_5 \leftarrow \text{reshape}(\mathbf{Q}_4, q, n)$
6. $\mathbf{Q}_6 \leftarrow \mathbf{K}^\top \mathbf{Q}_5 \mathbf{Z}$ — $O(q^2 n + qnr)$
7. $\mathbf{v} \leftarrow \text{vec}(\mathbf{Q}_6) + \lambda\,\text{vec}(\mathbf{K}\mathbf{P})$ — $O(q^2 r)$

**PreSolve** $\mathbf{z} = \mathbf{M}_1^{-1}\mathbf{r}$:
1. $\mathbf{R} \leftarrow \text{reshape}(\mathbf{r}, q, r)$
2. For each column: solve $\lambda\mathbf{L}\mathbf{L}^\top \mathbf{z}_j = \mathbf{r}_j$ — $O(q^2 r)$

**Run standard PCG** with above MatVec and PreSolve until $\|\mathbf{r}_j\|/\|\mathbf{b}\| < \epsilon$.

**Total complexity:** $O(q^3 + T(q^2 n + qnr))$ where $T = O(\min(n, \sqrt{\kappa}\log(1/\epsilon)))$.

**All computations scale as $O(\text{poly}(q, n, r))$ with no dependence on $N$.** $\blacksquare$