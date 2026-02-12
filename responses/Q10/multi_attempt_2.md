# Q10 - Multi Attempt 2

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T23:28:03.718041+00:00
**Temperature:** 0.5
**Response Hash:** `f8b9e8e7f0b23a3c82af985286bea12cda87a558521102e7d76684dccf684f40`

---

## Response

# Efficient Solution of the Mode-k Subproblem via Preconditioned Conjugate Gradient

## Problem Setup

We consider the mode-k subproblem arising in unaligned tensor decomposition with missing entries:

$$\left[(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K}) + \lambda (\mathbf{I}_r \otimes \mathbf{K})\right] \text{vec}(\mathbf{W}) = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

where:
- $\mathbf{K} \in \mathbb{R}^{N \times q}$ is a kernel/basis matrix for mode $k$
- $\mathbf{Z} \in \mathbb{R}^{N \times r}$ encodes the Khatri-Rao product of all other factor matrices
- $\mathbf{S}$ is a (diagonal) sampling/masking operator encoding observed entries
- $\mathbf{W} \in \mathbb{R}^{q \times r}$ is the unknown coefficient matrix
- $n, r < q \ll N$, and we must avoid $O(N)$ computations where possible

Denote the system as $\mathbf{A}\mathbf{x} = \mathbf{b}$ where $\mathbf{x} = \text{vec}(\mathbf{W}) \in \mathbb{R}^{qr}$.

---

## 1. Structure of the System

### 1.1 Decomposition of the System Matrix

The system matrix is:

$$\mathbf{A} = \underbrace{(\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{S}\mathbf{S}^\top (\mathbf{Z} \otimes \mathbf{K})}_{\mathbf{A}_{\text{data}}} + \underbrace{\lambda (\mathbf{I}_r \otimes \mathbf{K})}_{\mathbf{A}_{\text{reg}}}$$

**Key observation:** $\mathbf{A}$ is of size $qr \times qr$. Since $q \ll N$, forming $\mathbf{A}$ explicitly would require computing products involving $N$-dimensional objects. The CG method only requires matrix-vector products $\mathbf{A}\mathbf{v}$, which we can compute efficiently.

### 1.2 Right-Hand Side

$$\mathbf{b} = (\mathbf{I}_r \otimes \mathbf{K}) \text{vec}(\mathbf{B})$$

Here $\mathbf{B} \in \mathbb{R}^{q \times r}$. Since $(\mathbf{I}_r \otimes \mathbf{K})\text{vec}(\mathbf{B}) = \text{vec}(\mathbf{K}\mathbf{B})$, this costs $O(Nqr)$. However, we note that $\mathbf{B}$ typically arises from a precomputed quantity in the $q$-dimensional space, so if $\mathbf{B}$ is already available, we can compute $\mathbf{K}\mathbf{B}$ column-by-column.

**Critical point:** We must reformulate to avoid the $O(N)$ dimension entirely. We will show how.

---

## 2. Reformulation to Avoid O(N) Computations

### 2.1 Key Structural Insight

Let $n_{\text{obs}}$ denote the number of observed entries. The sampling operator $\mathbf{S}$ selects only observed entries, so $\mathbf{S} \in \mathbb{R}^{N \times n_{\text{obs}}}$ (or equivalently, $\mathbf{S}\mathbf{S}^\top$ is diagonal with entries 0 or 1). Let $\Omega$ be the set of observed multi-indices.

The product $\mathbf{S}\mathbf{S}^\top$ is a diagonal matrix $\mathbf{D}_\Omega \in \mathbb{R}^{N \times N}$ with $(\mathbf{D}_\Omega)_{ii} = 1$ if entry $i \in \Omega$ and 0 otherwise.

**Rewrite the data term:**
$$\mathbf{A}_{\text{data}} = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{D}_\Omega (\mathbf{Z} \otimes \mathbf{K})$$

For a vector $\mathbf{v} = \text{vec}(\mathbf{V})$ where $\mathbf{V} \in \mathbb{R}^{q \times r}$:

$$(\mathbf{Z} \otimes \mathbf{K})\text{vec}(\mathbf{V}) = \text{vec}(\mathbf{K}\mathbf{V}\mathbf{Z}^\top) \quad \text{(via Kronecker-vec identity)}$$

Wait—let us be more careful. We have $(\mathbf{Z} \otimes \mathbf{K}) \in \mathbb{R}^{N \times qr}$ (assuming the Kronecker structure maps $qr$-vectors to $N$-vectors). Actually, let us clarify dimensions.

### 2.2 Dimension Clarification

If $\mathbf{K} \in \mathbb{R}^{N_k \times q}$ (basis for mode $k$ of dimension $N_k$) and $\mathbf{Z} \in \mathbb{R}^{M \times r}$ where $M = \prod_{j \neq k} N_j$, then the full unfolded tensor has $N = N_k \cdot M$ entries. The Kronecker product $\mathbf{Z} \otimes \mathbf{K} \in \mathbb{R}^{N \times qr}$ maps coefficient vectors to the full tensor space.

Under the constraint $n, r < q \ll N$, the CG iterates live in $\mathbb{R}^{qr}$ (small), but naive matrix-vector products touch $\mathbb{R}^N$ (large).

### 2.3 Exploiting Sparsity of $\mathbf{D}_\Omega$

Let $|\Omega|$ denote the number of observed entries. The key to avoiding $O(N)$ computation is that $\mathbf{D}_\Omega$ is sparse with only $|\Omega|$ nonzero entries.

**For the data term matrix-vector product**, given $\mathbf{v} \in \mathbb{R}^{qr}$:

$$\mathbf{A}_{\text{data}} \mathbf{v} = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{D}_\Omega (\mathbf{Z} \otimes \mathbf{K}) \mathbf{v}$$

**Step 1 (Forward map):** Compute $\mathbf{u} = (\mathbf{Z} \otimes \mathbf{K})\mathbf{v}$, but **only at observed indices** $\Omega$.

For each observed entry $\omega = (i_k, i_{-k}) \in \Omega$ (where $i_k$ is the mode-$k$ index and $i_{-k}$ indexes the remaining modes):

$$u_\omega = \mathbf{K}_{i_k, :} \mathbf{V} \mathbf{z}_{i_{-k}}$$

where $\mathbf{V} = \text{mat}(\mathbf{v}) \in \mathbb{R}^{q \times r}$ and $\mathbf{z}_{i_{-k}} \in \mathbb{R}^r$ is the corresponding row of $\mathbf{Z}$.

**Cost:** $O(|\Omega| \cdot (q r + r)) = O(|\Omega| \cdot qr)$.

**Step 2 (Masking):** $\tilde{u}_\omega = u_\omega$ for $\omega \in \Omega$ (trivial since we only computed at $\Omega$).

**Step 3 (Adjoint map):** Compute $(\mathbf{Z} \otimes \mathbf{K})^\top \tilde{\mathbf{u}}$, again only summing over $\Omega$:

$$\mathbf{A}_{\text{data}} \mathbf{v} = \text{vec}\left(\sum_{\omega \in \Omega} \tilde{u}_\omega \cdot \mathbf{K}_{i_k,:}^\top \mathbf{z}_{i_{-k}}^\top\right)$$

Equivalently, in matrix form:
$$[\mathbf{A}_{\text{data}} \mathbf{v}]_{\text{mat}} = \sum_{\omega = (i_k, i_{-k}) \in \Omega} u_\omega \cdot \mathbf{k}_{i_k} \mathbf{z}_{i_{-k}}^\top$$

where $\mathbf{k}_{i_k} = \mathbf{K}_{i_k,:}^\top \in \mathbb{R}^q$.

**Cost:** $O(|\Omega| \cdot (q + r))$.

**Total cost per data-term matvec:** $O(|\Omega| \cdot qr)$.

### 2.4 Regularization Term Matrix-Vector Product

$$\mathbf{A}_{\text{reg}} \mathbf{v} = \lambda (\mathbf{I}_r \otimes \mathbf{K}) \mathbf{v}$$

**Important:** $\mathbf{K} \in \mathbb{R}^{N_k \times q}$, so $(\mathbf{I}_r \otimes \mathbf{K}) \in \mathbb{R}^{rN_k \times rq}$, which maps to $\mathbb{R}^{rN_k}$—this is problematic as it's $O(N_k)$-dimensional.

**Resolution:** The regularization term $\lambda(\mathbf{I}_r \otimes \mathbf{K})$ in the normal equation arises from a kernel-based regularizer. In the typical formulation for kernel methods with basis expansion $\mathbf{f} = \mathbf{K}\mathbf{w}$, the regularization in coefficient space is:

$$\lambda \mathbf{w}^\top \mathbf{K} \mathbf{w}$$

which gives the system matrix contribution $\lambda \mathbf{K}$ (not $\lambda \mathbf{I}$). Here, the term $\lambda(\mathbf{I}_r \otimes \mathbf{K})$ acts on $\text{vec}(\mathbf{W}) \in \mathbb{R}^{qr}$ and produces a vector in $\mathbb{R}^{qr}$:

$$\lambda(\mathbf{I}_r \otimes \mathbf{K})\text{vec}(\mathbf{W}) = \lambda \text{vec}(\mathbf{K}\mathbf{W})$$

Wait—but $\mathbf{K} \in \mathbb{R}^{N_k \times q}$ and $\mathbf{W} \in \mathbb{R}^{q \times r}$, so $\mathbf{K}\mathbf{W} \in \mathbb{R}^{N_k \times r}$, giving a vector in $\mathbb{R}^{N_k r}$, not $\mathbb{R}^{qr}$.

**Re-examination of the problem:** The system as stated has $(\mathbf{I}_r \otimes \mathbf{K})$ appearing on both sides. This means the system lives in a space where $\mathbf{K}$ is $q \times q$ (a kernel Gram matrix in the reduced basis), not $N_k \times q$. Let us reinterpret:

**$\mathbf{K} \in \mathbb{R}^{q \times q}$** is a kernel (Gram) matrix computed on $q$ basis points/knots, and $\mathbf{Z} \in \mathbb{R}^{n_{\text{obs}} \times r}$ (or structured accordingly). Under this interpretation with $n, r < q \ll N$:

The regularization matvec is:
$$\lambda(\mathbf{I}_r \otimes \mathbf{K})\mathbf{v} = \lambda \text{vec}(\mathbf{K}\mathbf{V})$$

**Cost:** $O(q^2 r)$ — well within budget since $q \ll N$.

---

## 3. Complete PCG Algorithm

### 3.1 Matrix-Vector Product Specification

Given $\mathbf{v} = \text{vec}(\mathbf{V}) \in \mathbb{R}^{qr}$, compute $\mathbf{w} = \mathbf{A}\mathbf{v}$:

**Algorithm: MATVEC($\mathbf{V}$)**

1. **Forward evaluation at observed entries:** For each $\omega = (i_k, i_{-k}) \in \Omega$:
$$u_\omega = \mathbf{k}_{i_k}^\top \mathbf{V} \mathbf{z}_{i_{-k}}$$
where $\mathbf{k}_{i_k} \in \mathbb{R}^q$ is the kernel basis evaluation vector at the $i_k$-th sample point and $\mathbf{z}_{i_{-k}} \in \mathbb{R}^r$ is the corresponding row of $\mathbf{Z}$.
*Cost: $O(|\Omega|(q+r))$ if we precompute $\mathbf{V}\mathbf{z}_{i_{-k}}$, or $O(|\Omega|qr)$ naively.*

   **Optimized:** Precompute $\mathbf{p}_{i_{-k}} = \mathbf{V}\mathbf{z}_{i_{-k}} \in \mathbb{R}^q$ for each unique $i_{-k}$, then $u_\omega = \mathbf{k}_{i_k}^\top \mathbf{p}_{i_{-k}}$.
   
   - Number of unique $i_{-k}$ values: at most $\min(|\Omega|, M)$
   - Precomputation: $O(n_{\text{unique}} \cdot qr)$
   - Evaluations: $O(|\Omega| \cdot q)$

2. **Adjoint accumulation:** Initialize $\mathbf{G} = \mathbf{0} \in \mathbb{R}^{q \times r}$. For each $\omega \in \Omega$:
$$\mathbf{G} \mathrel{+}= u_\omega \cdot \mathbf{k}_{i_k} \mathbf{z}_{i_{-k}}^\top$$
*Cost: $O(|\Omega|(q+r))$.*

3. **Regularization:** 
$$\mathbf{W}_{\text{out}} = \mathbf{G} + \lambda \mathbf{K}\mathbf{V}$$
*Cost: $O(q^2 r)$.*

4. Return $\mathbf{w} = \text{vec}(\mathbf{W}_{\text{out}})$.

**Total matvec cost:** $O(|\Omega|(q + r) + q^2 r)$.

### 3.2 Right-Hand Side Computation

$$\mathbf{b} = (\mathbf{I}_r \otimes \mathbf{K})\text{vec}(\mathbf{B}) = \text{vec}(\mathbf{K}\mathbf{B})$$

Cost: $O(q^2 r)$. No $O(N)$ computation needed.

### 3.3 Preconditioner Selection

The system matrix is:
$$\mathbf{A} = (\mathbf{Z} \otimes \mathbf{K})^\top \mathbf{D}_\Omega (\mathbf{Z} \otimes \mathbf{K}) + \lambda (\mathbf{I}_r \otimes \mathbf{K})$$

**Option 1: Regularization-based preconditioner**

$$\mathbf{M}_1 = \lambda (\mathbf{I}_r \otimes \mathbf{K})$$

- **Rationale:** When $\lambda$ is not too small, $\mathbf{A} \approx \lambda(\mathbf{I}_r \otimes \mathbf{K})$ and this captures the dominant spectral structure.
- **Application:** Solving $\mathbf{M}_1^{-1}\mathbf{v} = \frac{1}{\lambda}(\mathbf{I}_r \otimes \mathbf{K}^{-1})\mathbf{v}$, which requires $r$ solves with $\mathbf{K} \in \mathbb{R}^{q \times q}$.
- **Setup cost:** $O(q^3)$ for Cholesky factorization of $\mathbf{K}$ (done once).
- **Per-iteration cost:** $O(q^2 r)$.

**Option 2: Block-diagonal approximation**

Approximate $\mathbf{A}$ by ignoring cross-correlations between components. Define:

$$\mathbf{M}_2 = \text{blkdiag}_{j=1}^r \left(\|\mathbf{z}_j\|_\Omega^2 \mathbf{K}_\Omega + \lambda \mathbf{K}\right)$$

where $\|\mathbf{z}_j\|_\Omega^2$ is a weighted norm and $\mathbf{K}_\Omega$ is a data-weighted kernel matrix. Each block is $q \times q$.

- **Setup cost:** $O(rq^3)$ for $r$ Cholesky factorizations.
- **Per-iteration cost:** $O(rq^2)$.

**Option 3 (Recommended): Incomplete factorization of the "complete data" approximation**

If all entries were observed, $\mathbf{D}_\Omega = \mathbf{I}$, and:
$$\mathbf{A}_{\text{full}} = (\mathbf{Z}^\top \mathbf{Z}) \otimes (\mathbf{K}^\top \mathbf{K}) + \lambda (\mathbf{I}_r \otimes \mathbf{K})$$

Compute the eigendecomposition $\mathbf{Z}^\top \mathbf{Z} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{U}^\top$ ($O(r^3)$) and Cholesky of $\mathbf{K} = \mathbf{L}\mathbf{L}^\top$ ($O(q^3)$). Then:

$$\mathbf{M}_3 = (\mathbf{U} \otimes \mathbf{I}_q) \text{blkdiag}_{j=1}^r(\sigma_j \mathbf{K}^\top\mathbf{K} + \lambda \mathbf{K}) (\mathbf{U}^\top \otimes \mathbf{I}_q)$$

- **Setup cost:** $O(q^3 + r^3)$
- **Per-iteration cost:** $O(q^2 r + r^2 q)$
- **Rationale:** This exactly inverts the "full-data" version of $\mathbf{A}$ and should yield a preconditioned condition number that depends only on the missing data pattern, not on the spectral properties of $\mathbf{K}$ or $\mathbf{Z}$.

### 3.4 Full PCG Algorithm

**Algorithm: PCG for Mode-k Subproblem**

**Input:** Observed entries $\{(\omega, y_\omega)\}_{\omega \in \Omega}$, kernel evaluations $\{\mathbf{k}_{i_k}\}$, factor rows $\{\mathbf{z}_{i_{-k}}\}$, regularization $\lambda$, tolerance $\epsilon$.

**Preprocessing:**
1. Compute Cholesky factorization $\mathbf{K} = \mathbf{L}\mathbf{L}^\top$ — $O(q^3)$
2. Compute $\mathbf{Z}^\top\mathbf{Z}$ from observed entries (or factor structure) — $O(|\Omega|r^2)$ or $O(r^3)$
3. Set up preconditioner $\mathbf{M}$ — $O(q^3 + r^3)$
4. Compute RHS: $\mathbf{b} = \text{vec}(\mathbf{K}\mathbf{B})$ — $O(q^2r)$

**PCG Iteration:**
1. Initialize $\mathbf{x}_0 = \mathbf{0}$, $\mathbf{r}_0 = \mathbf{b}$, $\mathbf{y}_0 = \mathbf{M}^{-1}\mathbf{r}_0$, $\mathbf{p}_0 = \mathbf{y}_0$
2. For $t = 0, 1, 2, \ldots$ until convergence:
   - $\mathbf{q}_t = \mathbf{A}\mathbf{p}_t$ via MATVEC — **$O(|\Omega|(q+r) + q^2r)$**
   - $\alpha_t = \frac{\mathbf{r}_t^\top \mathbf{y}_t}{\mathbf{p}_t^\top \mathbf{q}_t}$ — $O(qr)$
   - $\mathbf{x}_{t+1} = \mathbf{x}_t + \alpha_t \mathbf{p}_t$ — $O(qr)$
   - $\mathbf{r}_{t+1} = \mathbf{r}_t - \alpha_t \mathbf{q}_t$ — $O(qr)$
   - Check convergence: $\|\mathbf{r}_{t+1}\| < \epsilon \|\mathbf{b}\|$
   - $\mathbf{y}_{t+1} = \mathbf{M}^{-1}\mathbf{r}_{t+1}$ — **$O(q^2r)$**
   - $\beta_t = \frac{\mathbf{r}_{t+1}^\top \mathbf{y}_{t+1}}{\mathbf{r}_t^\top \mathbf{y}_t}$
   - $\mathbf{p}_{t+1} = \mathbf{y}_{t+1} + \beta_t \mathbf{p}_t$

---

## 4. Complexity Analysis

### 4.1 Per-Iteration Cost

| Operation | Cost |
|-----------|------|
| Matrix-vector product (data term) | $O(|\Omega|(q + r))$ |
| Matrix-vector product (regularization) | $O(q^2 r)$ |
| Preconditioner solve | $O(q^2 r)$ |
| Vector operations | $O(qr)$ |
| **Total per iteration** | $O(|\Omega|(q+r) + q^2 r)$ |

### 4.2 Number of Iterations

The convergence rate of PCG is governed by:

$$\|\mathbf{x}_t - \mathbf{x}^*\|_{\mathbf{A}} \leq 2 \left(\frac{\sqrt{\kappa(\mathbf{M}^{-1}\mathbf{A})} - 1}{\sqrt{\kappa(\mathbf{M}^{-1}\mathbf{A})} + 1}\right)^t \|\mathbf{x}_0 - \mathbf{x}^*\|_{\mathbf{A}}$$

**With preconditioner $\mathbf{M}_3$:** The preconditioned condition number satisfies:

$$\kappa(\mathbf{M}_3^{-1}\mathbf{A}) \leq \frac{1 + \delta_{\max}}{1 - \delta_{\max}}$$

where $\delta_{\max}$ characterizes the deviation of the sampling pattern from uniformity (related to incoherence conditions in matrix/tensor completion). For well-distributed observations, $\delta_{\max}$ is small and $\kappa = O(1)$, yielding convergence in $O(\log(1/\epsilon))$ iterations.

In the worst case, $T = O(\sqrt{\kappa}\log(1/\epsilon))$ iterations suffice.

### 4.3 Total Complexity

$$\boxed{O\Big(T \cdot \big[|\Omega|(q + r) + q^2 r\big] + q^3\Big)}$$

where $T$ is the number of CG iterations and $q^3$ is the one-time preconditioner setup.

### 4.4 Comparison with Direct Methods

| Method | Cost |
|--------|------|
| **Direct solve** (form $\mathbf{A}$ explicitly) | $O(|\Omega| q^2 r^2 + q^3 r^3)$ |
| **Naive CG** (without exploiting sparsity of $\mathbf{S}$) | $O(T \cdot N \cdot qr)$ — **involves $O(N)$!** |
| **PCG (proposed)** | $O(q^3 + T[|\Omega|(q+r) + q^2r])$ |

Since $|\Omega| \ll N$ (sparse observations) and $T$ is typically small with good preconditioning, the PCG approach achieves:

- **No $O(N)$ computation** at any step — all operations scale with $|\Omega|$, $q$, and $r$
- **Memory:** $O(|\Omega| + q^2 + qr)$ — no $N$-dimensional vectors stored
- **Versus direct solve:** Saves the $O(q^3r^3)$ factorization cost and $O(q^2r^2)$ storage for the dense system matrix

### 4.5 Why O(N) is Avoided

The critical insight is threefold:

1. **The sampling operator $\mathbf{D}_\Omega$ restricts all computations to $|\Omega|$ entries** — we never form the full $N$-dimensional forward map, only evaluate at observed locations.

2. **The Kronecker structure $\mathbf{Z} \otimes \mathbf{K}$ allows factored evaluation** — each observed entry requires only $O(q + r)$ work via $u_\omega = \mathbf{k}_{i_k}^\top \mathbf{V} \mathbf{z}_{i_{-k}}$.

3. **The preconditioner is constructed in the small $(qr)$-dimensional coefficient space** — exploiting the Kronecker structure of the regularizer and the eigendecomposition of $\mathbf{Z}^\top\mathbf{Z} \in \mathbb{R}^{r \times r}$.

---

## 5. Summary

The PCG method transforms the mode-$k$ subproblem from an $O(N)$-dependent computation into one that scales with $|\Omega|$ (observed entries) and the small dimensions $q, r$. The three pillars of efficiency are:

1. **Implicit matvec via sparse sampling:** Evaluate the forward/adjoint maps only at $\Omega$, costing $O(|\Omega|(q+r))$ per CG iteration.

2. **Kronecker-structured preconditioning:** The "full-data" approximation $\mathbf{M}_3$ decouples via eigendecomposition into $r$ independent $q \times q$ systems, solvable in $O(q^2r)$ per iteration after $O(q^3)$ setup.

3. **Rapid convergence:** With appropriate preconditioning, the condition number depends on the sampling pattern quality rather than $N$, yielding $T = O(\log(1/\epsilon))$ iterations in favorable regimes.

The overall complexity is $O(q^3 + T[|\Omega|(q+r) + q^2r])$, which is **independent of $N$** and optimal in the sense that it is proportional to the number of observed data points times the intrinsic problem dimension. $\blacksquare$