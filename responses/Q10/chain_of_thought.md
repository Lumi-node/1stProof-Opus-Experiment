# Q10 - Chain Of Thought

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T23:15:50.835073+00:00
**Temperature:** 0
**Response Hash:** `84be124359750572bfa54ef6fe1d3a7a104d36477400837181da08307842839f`

---

## Response

# Efficient PCG Solver for the Mode-k Subproblem in Unaligned Tensor Completion

## 1. Problem Setup and Understanding

We need to solve the linear system:

$$\left[(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K}) + \lambda (\mathbf{I}_r \otimes \mathbf{K})\right] \text{vec}(\mathbf{W}) = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

where:
- $\mathbf{K} \in \mathbb{R}^{N \times q}$ is a kernel/basis matrix (with $q \ll N$)
- $\mathbf{Z} \in \mathbb{R}^{p \times r}$ encodes factor interactions
- $\mathbf{S}$ is a sparse sampling/selection operator encoding observed entries
- $\mathbf{W} \in \mathbb{R}^{q \times r}$ is the unknown coefficient matrix
- $\lambda > 0$ is a regularization parameter
- $n, r < q \ll N$

The critical constraint is that we must **avoid $O(N)$ computations**, working only in the reduced $q$-dimensional space where possible.

## 2. Structure of the System

Denote the system as $\mathbf{A}\mathbf{w} = \mathbf{b}$ where $\mathbf{w} = \text{vec}(\mathbf{W}) \in \mathbb{R}^{qr}$:

$$\mathbf{A} = \underbrace{(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})}_{\mathbf{A}_{\text{data}}} + \underbrace{\lambda (\mathbf{I}_r \otimes \mathbf{K})}_{\mathbf{A}_{\text{reg}}}$$

**Key observation:** $\mathbf{A}$ is symmetric positive semi-definite (with $\lambda > 0$ making it positive definite given $\mathbf{K}$ has appropriate rank), so the Conjugate Gradient (CG) method is applicable.

**Dimensions:**
- $\mathbf{Z} \otimes \mathbf{K} \in \mathbb{R}^{Nr \times qr}$ (but we never form this explicitly)
- $\mathbf{w} \in \mathbb{R}^{qr}$
- The system is $qr \times qr$, which is manageable since $q$ and $r$ are small

## 3. Preconditioned Conjugate Gradient (PCG) Framework

The PCG algorithm for $\mathbf{A}\mathbf{w} = \mathbf{b}$:

---
**Algorithm: PCG for Mode-k Subproblem**

1. Initialize $\mathbf{w}_0$, compute $\mathbf{r}_0 = \mathbf{b} - \mathbf{A}\mathbf{w}_0$
2. Solve $\mathbf{M}\mathbf{z}_0 = \mathbf{r}_0$ (apply preconditioner)
3. Set $\mathbf{p}_0 = \mathbf{z}_0$
4. **For** $j = 0, 1, 2, \ldots$ until convergence:
   - $\mathbf{v}_j = \mathbf{A}\mathbf{p}_j$ (matrix-vector product)
   - $\alpha_j = \frac{\mathbf{r}_j^\top \mathbf{z}_j}{\mathbf{p}_j^\top \mathbf{v}_j}$
   - $\mathbf{w}_{j+1} = \mathbf{w}_j + \alpha_j \mathbf{p}_j$
   - $\mathbf{r}_{j+1} = \mathbf{r}_j - \alpha_j \mathbf{v}_j$
   - Solve $\mathbf{M}\mathbf{z}_{j+1} = \mathbf{r}_{j+1}$
   - $\beta_j = \frac{\mathbf{r}_{j+1}^\top \mathbf{z}_{j+1}}{\mathbf{r}_j^\top \mathbf{z}_j}$
   - $\mathbf{p}_{j+1} = \mathbf{z}_{j+1} + \beta_j \mathbf{p}_j$

---

The two critical components are: **(i)** efficient matrix-vector products with $\mathbf{A}$, and **(ii)** an effective preconditioner $\mathbf{M}$.

## 4. Efficient Matrix-Vector Product Computation

### 4.1 The Right-Hand Side

$$\mathbf{b} = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

**Key insight:** Since $\mathbf{K} \in \mathbb{R}^{N \times q}$, the matrix $\mathbf{I}_r \otimes \mathbf{K}$ maps $\mathbb{R}^{qr} \to \mathbb{R}^{Nr}$, but $\mathbf{B} \in \mathbb{R}^{q \times r}$, so $\text{vec}(\mathbf{B}) \in \mathbb{R}^{qr}$. However, we need $\mathbf{b}$ in $\mathbb{R}^{qr}$ for the system to be consistent.

**Re-interpretation:** The system is already projected. We interpret $\mathbf{K}$ here as the Gram-type matrix $\mathbf{K}^\top \mathbf{K} \in \mathbb{R}^{q \times q}$ or, more precisely, the system arises from a Galerkin projection where $\mathbf{K}$ in the regularizer represents $\mathbf{K}^\top \mathbf{K}$. Let us carefully re-examine.

Actually, let us reconsider the dimensions more carefully. If the full model is $\mathbf{f} = (\mathbf{Z} \otimes \mathbf{K})\mathbf{w}$ where $\mathbf{f} \in \mathbb{R}^{Nr}$ (or similar), and $\mathbf{S}$ selects observed entries, then the normal equations give exactly this system. The matrix $\mathbf{K}$ in the regularization term $\mathbf{I}_r \otimes \mathbf{K}$ likely represents $\mathbf{K}^\top \mathbf{K} \in \mathbb{R}^{q \times q}$ (the kernel Gram matrix), making $\mathbf{A} \in \mathbb{R}^{qr \times qr}$.

Let me restate with proper dimensions. Define:
- $\mathbf{K} \in \mathbb{R}^{q \times q}$: the kernel Gram matrix (symmetric positive definite)
- Or equivalently, the original $\mathbf{K}_{\text{basis}} \in \mathbb{R}^{N \times q}$, and $\mathbf{K} = \mathbf{K}_{\text{basis}}^\top \mathbf{K}_{\text{basis}}$

For the analysis below, I will work with the system as stated, treating $\mathbf{K}$ as appearing in the Kronecker products, and focus on the computational strategy.

### 4.2 Decomposing the Matrix-Vector Product

Given $\mathbf{p} \in \mathbb{R}^{qr}$, we need to compute:

$$\mathbf{A}\mathbf{p} = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})\mathbf{p} + \lambda (\mathbf{I}_r \otimes \mathbf{K})\mathbf{p}$$

**Reshape:** Let $\mathbf{P} = \text{mat}(\mathbf{p}) \in \mathbb{R}^{q \times r}$ (column-major reshaping).

#### Step 1: Compute $\mathbf{u} = (\mathbf{Z} \otimes \mathbf{K})\mathbf{p}$

Using the Kronecker-vec identity: $(\mathbf{Z} \otimes \mathbf{K})\text{vec}(\mathbf{P}) = \text{vec}(\mathbf{K}\mathbf{P}\mathbf{Z}^\top)$.

So $\mathbf{U} = \mathbf{K}\mathbf{P}\mathbf{Z}^\top$ where:
- If $\mathbf{K} \in \mathbb{R}^{q \times q}$: $\mathbf{U} \in \mathbb{R}^{q \times p}$, cost $O(q^2 r + qrp)$
- If $\mathbf{K} \in \mathbb{R}^{N \times q}$: $\mathbf{U} = \mathbf{K}_{\text{basis}}\mathbf{P}\mathbf{Z}^\top \in \mathbb{R}^{N \times p}$, cost $O(Nqr + Nrp)$ — **this involves $O(N)$!**

**Critical insight for avoiding $O(N)$:** The sampling operator $\mathbf{S}$ is sparse, selecting only $n_{\text{obs}}$ observed entries. Let $\Omega$ denote the set of observed index pairs. Then $\mathbf{S}^\top$ selects rows corresponding to observed entries. We **never need to form the full $N$-dimensional vector**; instead:

#### Reformulated Step-by-Step Procedure (avoiding $O(N)$):

Let $\mathbf{K}_{\text{basis}} \in \mathbb{R}^{N \times q}$ be the basis matrix. The sampling operator $\mathbf{S}$ corresponds to observed entries at positions $\{(i_\ell, j_\ell)\}_{\ell=1}^{n_{\text{obs}}}$ where $i_\ell$ indexes spatial location (out of $N$) and $j_\ell$ indexes the mode combination.

**Step 1a:** Compute $\mathbf{Q} = \mathbf{P}\mathbf{Z}^\top \in \mathbb{R}^{q \times p}$. Cost: $O(qrp)$.

**Step 1b:** For each observed entry $\ell$ with spatial index $i_\ell$, compute:
$$u_\ell = \mathbf{k}_{i_\ell}^\top \mathbf{Q}_{:,j_\ell}$$
where $\mathbf{k}_{i_\ell}^\top \in \mathbb{R}^{1 \times q}$ is the $i_\ell$-th row of $\mathbf{K}_{\text{basis}}$. 

Cost: $O(n_{\text{obs}} \cdot q)$ — **only touches observed rows of $\mathbf{K}_{\text{basis}}$**.

**Step 2:** Apply $\mathbf{S}\mathbf{S}^\top$: This is simply the identity on the observed entries (assuming $\mathbf{S}$ is a selection matrix), so $v_\ell = u_\ell$ for each observed entry.

More generally, if $\mathbf{S}\mathbf{S}^\top$ represents a diagonal weight matrix on observed entries, $v_\ell = s_\ell^2 u_\ell$. Cost: $O(n_{\text{obs}})$.

**Step 3:** Compute $(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{v}$. This is the adjoint operation:

**Step 3a:** Accumulate: For each observed entry $\ell$ at position $(i_\ell, j_\ell)$:
$$\mathbf{G}_{:,j_\ell} \mathrel{+}= v_\ell \cdot \mathbf{k}_{i_\ell}$$
where $\mathbf{G} \in \mathbb{R}^{q \times p}$ is initialized to zero. Cost: $O(n_{\text{obs}} \cdot q)$.

**Step 3b:** Compute $\mathbf{R}_{\text{data}} = \mathbf{G}\mathbf{Z} \in \mathbb{R}^{q \times r}$. Cost: $O(qpr)$.

**Step 4:** Regularization term:
$$\mathbf{R}_{\text{reg}} = \lambda \mathbf{K}_{\text{gram}} \mathbf{P}$$
where $\mathbf{K}_{\text{gram}} = \mathbf{K} \in \mathbb{R}^{q \times q}$ (precomputed). Cost: $O(q^2 r)$.

**But wait** — computing $\mathbf{K}_{\text{gram}}$ requires $\mathbf{K}_{\text{basis}}^\top \mathbf{K}_{\text{basis}}$, which is $O(Nq^2)$ as a one-time precomputation. If we want to avoid even this, we can use the structure of $\mathbf{K}$ (e.g., if it's defined by kernel evaluations at inducing points, the Gram matrix is directly $q \times q$).

**Step 5:** Final result: $\text{vec}(\mathbf{R}_{\text{data}} + \mathbf{R}_{\text{reg}})$.

### 4.3 Complexity of One Matrix-Vector Product

| Step | Operation | Cost |
|------|-----------|------|
| 1a | $\mathbf{P}\mathbf{Z}^\top$ | $O(qrp)$ |
| 1b | Sample forward | $O(n_{\text{obs}} q)$ |
| 2 | Weighting | $O(n_{\text{obs}})$ |
| 3a | Sample adjoint | $O(n_{\text{obs}} q)$ |
| 3b | $\mathbf{G}\mathbf{Z}$ | $O(qpr)$ |
| 4 | Regularization | $O(q^2 r)$ |

**Total per CG iteration:** $O(n_{\text{obs}} q + q^2 r + qrp)$

Since $n_{\text{obs}} \leq N$ but we only access $n_{\text{obs}}$ rows of $\mathbf{K}_{\text{basis}}$ (which can be precomputed and cached for the observed indices only), **we never perform $O(N)$ dense operations**. The key is that we store only $\mathbf{K}_{\Omega} \in \mathbb{R}^{n_{\text{obs}} \times q}$ (the submatrix of $\mathbf{K}_{\text{basis}}$ at observed spatial indices).

## 5. Preconditioner Selection

### 5.1 Strategy: Regularization-Based Preconditioner

The natural preconditioner exploits the structure:

$$\mathbf{M} = \lambda(\mathbf{I}_r \otimes \mathbf{K}_{\text{gram}}) + \text{(low-rank approximation of data term)}$$

**Option A: Pure regularization preconditioner**

$$\mathbf{M}_1 = \lambda(\mathbf{I}_r \otimes \mathbf{K}_{\text{gram}})$$

Applying $\mathbf{M}_1^{-1}$ requires solving $r$ independent $q \times q$ systems with $\mathbf{K}_{\text{gram}}$. 

- **Precomputation:** Cholesky factorization $\mathbf{K}_{\text{gram}} = \mathbf{L}\mathbf{L}^\top$, cost $O(q^3)$ (one-time).
- **Per-application:** $r$ triangular solves, cost $O(q^2 r)$.

This is effective when $\lambda$ is not too small relative to the data term.

**Option B: Block-diagonal approximation**

Approximate $\mathbf{A}_{\text{data}}$ by ignoring cross-column coupling:

$$\mathbf{M}_2 = \text{blkdiag}\left(\sum_{j} z_j z_j^\top \cdot \mathbf{K}_{\text{gram}} \mathbf{D}_j \mathbf{K}_{\text{gram}}\right) + \lambda(\mathbf{I}_r \otimes \mathbf{K}_{\text{gram}})$$

where $\mathbf{D}_j$ captures the diagonal of the sampling pattern for column $j$. This is more complex but captures more spectral information.

**Option C (Recommended): Incomplete factorization of the Gram-augmented system**

Define:
$$\mathbf{M}_3 = \lambda(\mathbf{I}_r \otimes \mathbf{K}_{\text{gram}}) + \frac{n_{\text{obs}}}{Np}(\mathbf{Z}^\top\mathbf{Z} \otimes \mathbf{K}_{\text{gram}}^2)$$

This approximates the data term by assuming uniform sampling. Using the mixed-product property of Kronecker products:

$$\mathbf{M}_3 = \left(\lambda \mathbf{I}_r + \frac{n_{\text{obs}}}{Np}\mathbf{Z}^\top\mathbf{Z}\right) \otimes \mathbf{K}_{\text{gram}} \cdot \left(\mathbf{I}_r \otimes \mathbf{K}_{\text{gram}}\right)^{-1} \cdot \mathbf{M}_3$$

More precisely, since $\mathbf{M}_3$ has Kronecker structure, we can diagonalize it:

**Eigendecompose:** $\mathbf{Z}^\top\mathbf{Z} = \mathbf{V}\boldsymbol{\Sigma}\mathbf{V}^\top$ (cost $O(r^3)$) and $\mathbf{K}_{\text{gram}} = \mathbf{U}\boldsymbol{\Lambda}\mathbf{U}^\top$ (cost $O(q^3)$).

Then:
$$\mathbf{M}_3 = (\mathbf{V} \otimes \mathbf{U})\left[\lambda(\mathbf{I}_r \otimes \boldsymbol{\Lambda}) + \frac{n_{\text{obs}}}{Np}(\boldsymbol{\Sigma} \otimes \boldsymbol{\Lambda}^2)\right](\mathbf{V} \otimes \mathbf{U})^\top$$

**Applying $\mathbf{M}_3^{-1}\mathbf{r}$:**
1. Reshape $\mathbf{r}$ to $\mathbf{R} \in \mathbb{R}^{q \times r}$
2. Compute $\tilde{\mathbf{R}} = \mathbf{U}^\top \mathbf{R} \mathbf{V}$, cost $O(q^2 r + qr^2)$
3. Elementwise division: $\hat{R}_{ij} = \tilde{R}_{ij} / (\lambda \Lambda_i + \frac{n_{\text{obs}}}{Np}\Sigma_j \Lambda_i^2)$, cost $O(qr)$
4. Recover: $\mathbf{R}_{\text{out}} = \mathbf{U}\hat{\mathbf{R}}\mathbf{V}^\top$, cost $O(q^2 r + qr^2)$

**Preconditioner application cost:** $O(q^2 r + qr^2)$ per CG iteration, with $O(q^3 + r^3)$ one-time setup.

## 6. Complete Complexity Analysis

### 6.1 Precomputation (One-Time Costs)

| Operation | Cost |
|-----------|------|
| Extract $\mathbf{K}_\Omega$ (observed rows of $\mathbf{K}_{\text{basis}}$) | $O(n_{\text{obs}} q)$ storage |
| Compute $\mathbf{K}_{\text{gram}} \in \mathbb{R}^{q \times q}$ (if not given) | $O(q^2 n_{\text{obs}})$ or $O(q^3)$ |
| Eigendecompose $\mathbf{K}_{\text{gram}}$ | $O(q^3)$ |
| Eigendecompose $\mathbf{Z}^\top\mathbf{Z}$ | $O(r^3)$ |
| RHS computation $(\mathbf{I}_r \otimes \mathbf{K}_{\text{gram}})\text{vec}(\mathbf{B})$ | $O(q^2 r)$ |

### 6.2 Per-Iteration Cost

| Component | Cost |
|-----------|------|
| Matrix-vector product $\mathbf{A}\mathbf{p}$ | $O(n_{\text{obs}} q + q^2 r + qrp)$ |
| Preconditioner application $\mathbf{M}^{-1}\mathbf{r}$ | $O(q^2 r)$ |
| CG vector operations (inner products, updates) | $O(qr)$ |

**Per-iteration total:** $O(n_{\text{obs}} q + q^2 r + qrp)$

### 6.3 Iteration Count

The condition number of the preconditioned system determines convergence. With preconditioner $\mathbf{M}_3$:

$$\kappa(\mathbf{M}_3^{-1}\mathbf{A}) \approx \frac{\text{max deviation from uniform sampling}}{\text{min deviation from uniform sampling}}$$

For data missing at random with observation probability $\rho$, by concentration inequalities (cf. Candès & Recht, 2009; Recht, 2011), the sampling operator satisfies $\|\mathbf{S}\mathbf{S}^\top - \rho \mathbf{I}\| \leq \epsilon$ with high probability, giving:

$$\kappa(\mathbf{M}_3^{-1}\mathbf{A}) = O\left(\frac{1+\epsilon/\rho}{1-\epsilon/\rho}\right) = O(1)$$

under incoherence conditions. Thus CG converges in $O(\sqrt{\kappa}\log(1/\varepsilon))$ iterations, which is $O(\log(1/\varepsilon))$ for well-conditioned problems.

**Conservative bound:** $T = O(\sqrt{\kappa}\log(1/\varepsilon))$ iterations, where $\kappa$ depends on the sampling pattern irregularity.

### 6.4 Total Complexity

$$\boxed{O\left(T \cdot (n_{\text{obs}} q + q^2 r + qrp) + q^3\right)}$$

where $T$ is the number of CG iterations.

**Comparison with direct solve:**
- Direct factorization of $\mathbf{A} \in \mathbb{R}^{qr \times qr}$: $O(q^3 r^3)$
- Forming $\mathbf{A}$ explicitly: $O(n_{\text{obs}} q^2 r^2)$ (from the data term)
- **PCG approach:** $O(T \cdot n_{\text{obs}} q)$ dominates when $n_{\text{obs}}$ is moderate

The PCG approach is superior when:
1. $T \cdot q \ll q^2 r^2$ (fewer effective operations than forming $\mathbf{A}$)
2. $n_{\text{obs}} \ll N$ (sparse observations)
3. The preconditioner keeps $T$ small

## 7. Summary and Key Innovations

**The PCG approach achieves efficiency through three mechanisms:**

1. **Implicit matrix-vector products:** By exploiting the Kronecker structure $(\mathbf{Z} \otimes \mathbf{K})$ and the sparsity of $\mathbf{S}$, each matrix-vector product costs $O(n_{\text{obs}}q)$ rather than $O(N \cdot qr)$. We never form the full $N$-dimensional representations; instead, we access only the $n_{\text{obs}}$ observed rows of $\mathbf{K}_{\text{basis}}$, stored as $\mathbf{K}_\Omega$.

2. **Kronecker-structured preconditioner:** The uniform-sampling approximation $\mathbf{M}_3$ maintains Kronecker structure, enabling $O(q^2 r)$ preconditioner solves via simultaneous diagonalization. This captures both the kernel geometry (through $\mathbf{K}_{\text{gram}}$) and the factor coupling (through $\mathbf{Z}^\top\mathbf{Z}$).

3. **Dimension reduction:** All computations operate in the $q$-dimensional reduced space (or $qr$-dimensional vectorized space), with the $N$-dependence entering only through the sparse sampling operations at $n_{\text{obs}}$ points. Since $n, r < q \ll N$, this yields substantial savings. The total complexity is **$O(n_{\text{obs}}q)$ per iteration** rather than $O(Nq)$ or $O(N)$ in the ambient dimension. $\blacksquare$