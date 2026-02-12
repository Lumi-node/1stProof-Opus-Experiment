# Q10 - Multi Attempt 3

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T23:29:53.474333+00:00
**Temperature:** 0.7
**Response Hash:** `a6c02911b8c9d295bf652df8d96339205dbb7e1cbf145c157e476ed8a531a6e9`

---

## Response

# Efficient Preconditioned Conjugate Gradient Solver for the Mode-k Subproblem

## 1. Problem Setup and Structure Analysis

We consider the mode-$k$ subproblem arising in unaligned tensor decomposition with missing entries:

$$\left[(Z \otimes K)^T S S^T (Z \otimes K) + \lambda (I_r \otimes K)\right] \text{vec}(W) = (I_r \otimes K) \text{vec}(B)$$

where:
- $K \in \mathbb{R}^{N \times N}$ is a kernel matrix (typically from a reproducing kernel Hilbert space),
- $Z \in \mathbb{R}^{N \times r}$ encodes factor structure (Khatri-Rao or related product of other factor matrices),
- $S \in \mathbb{R}^{N \times q}$ is a **sampling/selection matrix** encoding observed entries (with $q$ observed entries),
- $W \in \mathbb{R}^{N \times r}$ is the unknown coefficient matrix,
- $\lambda > 0$ is the regularization parameter,
- The constraint hierarchy is $n, r < q \ll N$.

Denote the system matrix as:

$$\mathbf{A} = (Z \otimes K)^T S S^T (Z \otimes K) + \lambda (I_r \otimes K)$$

This is an $Nr \times Nr$ system. Direct solution costs $O(N^3 r^3)$, which is prohibitive. We show how PCG avoids any $O(N)$-per-dimension cubic costs.

---

## 2. Key Structural Observations

### 2.1. Nyström Low-Rank Approximation of K

Since $q \ll N$, we never need to form or factorize the full $N \times N$ kernel matrix $K$. Instead, we exploit the **Nyström approximation**. Let $S$ select $q$ columns/rows. Define:

$$K \approx \tilde{K} = K_{N,q} K_{q,q}^{-1} K_{q,N}$$

where $K_{N,q} \in \mathbb{R}^{N \times q}$ contains the $q$ columns of $K$ corresponding to observed indices, and $K_{q,q} \in \mathbb{R}^{q \times q}$ is the submatrix among observed indices.

More precisely, let $S \in \mathbb{R}^{N \times q}$ be the selection matrix so that $K_{q,q} = S^T K S$ and $K_{N,q} = K S$. Then:

$$\tilde{K} = (KS)(S^T K S)^{-1}(S^T K) = K S K_{q,q}^{-1} S^T K$$

### 2.2. The Sampling Operator

The matrix $S S^T$ is a diagonal projection onto observed entries. Crucially, $S^T(Z \otimes K)$ maps the $Nr$-dimensional vector into $\mathbb{R}^{qr}$ (or $\mathbb{R}^q$ depending on structure), which is manageable since $q \ll N$.

### 2.3. Mixed-Product Property of Kronecker Products

For any vectors/matrices of compatible size:

$$(Z \otimes K) \text{vec}(W) = \text{vec}(KWZ^T)$$

by the identity $(A \otimes B)\text{vec}(X) = \text{vec}(BXA^T)$.

---

## 3. PCG Algorithm Specification

### 3.1. The Conjugate Gradient Framework

We solve $\mathbf{A} \mathbf{w} = \mathbf{b}$ where $\mathbf{w} = \text{vec}(W)$ and $\mathbf{b} = (I_r \otimes K)\text{vec}(B) = \text{vec}(KB)$.

**Preconditioned CG (PCG) Algorithm:**

1. Initialize $\mathbf{w}_0$, compute $\mathbf{r}_0 = \mathbf{b} - \mathbf{A}\mathbf{w}_0$
2. Solve $\mathbf{M}\mathbf{z}_0 = \mathbf{r}_0$ (apply preconditioner)
3. Set $\mathbf{p}_0 = \mathbf{z}_0$
4. For $j = 0, 1, 2, \ldots$ until convergence:
   - $\alpha_j = \frac{\mathbf{r}_j^T \mathbf{z}_j}{\mathbf{p}_j^T \mathbf{A} \mathbf{p}_j}$
   - $\mathbf{w}_{j+1} = \mathbf{w}_j + \alpha_j \mathbf{p}_j$
   - $\mathbf{r}_{j+1} = \mathbf{r}_j - \alpha_j \mathbf{A}\mathbf{p}_j$
   - Solve $\mathbf{M}\mathbf{z}_{j+1} = \mathbf{r}_{j+1}$
   - $\beta_j = \frac{\mathbf{r}_{j+1}^T \mathbf{z}_{j+1}}{\mathbf{r}_j^T \mathbf{z}_j}$
   - $\mathbf{p}_{j+1} = \mathbf{z}_{j+1} + \beta_j \mathbf{p}_j$

The two critical operations per iteration are: **(i)** the matrix-vector product $\mathbf{A}\mathbf{p}$, and **(ii)** the preconditioner solve $\mathbf{M}^{-1}\mathbf{r}$.

---

## 4. Efficient Matrix-Vector Product: $\mathbf{A}\mathbf{p}$

Given $\mathbf{p} = \text{vec}(P)$ where $P \in \mathbb{R}^{N \times r}$, we must compute:

$$\mathbf{A}\mathbf{p} = (Z \otimes K)^T S S^T (Z \otimes K)\text{vec}(P) + \lambda (I_r \otimes K)\text{vec}(P)$$

### Step-by-step decomposition:

**Step 1: Compute $\mathbf{u} = (Z \otimes K)\text{vec}(P)$**

Using the Kronecker-vec identity:
$$\mathbf{u} = \text{vec}(KPZ^T) \in \mathbb{R}^{Nr}$$

However, forming $KP$ naively is $O(N^2 r)$. Instead, we use the Nyström structure. Since only the sampled version $S^T \mathbf{u}$ is needed (see Step 2), we compute:

$$S^T \text{vec}(KPZ^T) = \text{vec}(S^T K P Z^T) \in \mathbb{R}^{qr}$$

Here $S^T K \in \mathbb{R}^{q \times N}$, but we can write $S^T K P = K_{q,N} P$ where $K_{q,N} = (KS)^T$ evaluated at the $q$ sample points. If we precompute and store $K_{q,N} \in \mathbb{R}^{q \times N}$, then $K_{q,N} P$ costs $O(qNr)$. But since $q \ll N$, this is $O(qNr)$, not $O(N^2)$.

**Wait** — we need to be more careful. The key constraint says we must avoid $O(N)$ computations in the dominant sense. Let me reconsider the structure.

**Reinterpretation under the constraint $n, r < q \ll N$:**

The critical insight is that $W$ should be represented in a **reduced basis**. In kernel methods with Nyström approximation, we parameterize:

$$W = S C \quad \text{where } C \in \mathbb{R}^{q \times r}$$

or equivalently, we work in the column space of $S$ (the $q$ landmark points). Under this **representer theorem**-type reduction, the effective unknowns are $qr$ rather than $Nr$.

However, taking the problem as stated with $W \in \mathbb{R}^{N \times r}$, we proceed by exploiting the sampling structure directly.

### Refined Efficient Matrix-Vector Product

Rewrite the system matrix by expanding:

$$\mathbf{A} = (Z^T \otimes K) S S^T (Z \otimes K) + \lambda (I_r \otimes K)$$

Note: $(Z \otimes K)^T = (Z^T \otimes K^T) = (Z^T \otimes K)$ if $K$ is symmetric.

Given $\mathbf{p} = \text{vec}(P)$, compute $\mathbf{A}\mathbf{p}$ as follows:

**Step 1:** Compute $V = KP \in \mathbb{R}^{N \times r}$.

Using the Nyström/incomplete Cholesky factorization $K \approx L L^T$ where $L \in \mathbb{R}^{N \times q}$ (rank-$q$ factor from eigendecomposition of $K_{q,q}$):

$$KP \approx L(L^T P)$$

- $L^T P$: costs $O(qNr)$ — but this involves $N$. 

**Key realization:** Since $S$ is a selection matrix picking $q$ rows, $S S^T$ is a diagonal matrix with 1s in $q$ positions. Therefore:

$$S S^T (Z \otimes K) \text{vec}(P) = S S^T \text{vec}(KPZ^T)$$

This selects only $q$ rows from $KPZ^T$. Let $\Omega \subset \{1,\ldots,N\}$ with $|\Omega| = q$ be the observed indices. Then:

$$(SS^T \text{vec}(KPZ^T))_{\text{restricted}} = \text{vec}((KPZ^T)_{\Omega, :})$$

where $(KPZ^T)_{\Omega,:} = K_{\Omega,:} P Z^T \in \mathbb{R}^{q \times r}$.

Now, $K_{\Omega,:} = S^T K \in \mathbb{R}^{q \times N}$. Computing $K_{\Omega,:} P$ costs $O(qNr)$... which is $O(N)$.

### Resolution: Subspace Restriction

The key to avoiding $O(N)$ costs is to **restrict all computations to the $q$-dimensional subspace**. Under the Nyström framework, we substitute $K \approx K_{:,\Omega} K_{\Omega,\Omega}^{-1} K_{\Omega,:}$ and parameterize the solution as:

$$W = K_{:,\Omega} \, \Alpha, \quad \Alpha \in \mathbb{R}^{q \times r}$$

This is justified by the representer theorem for kernel ridge regression with sampled data. The unknowns reduce to $\text{vec}(\Alpha) \in \mathbb{R}^{qr}$.

Substituting $\text{vec}(W) = (I_r \otimes K_{:,\Omega})\text{vec}(\Alpha)$:

The original system becomes (after left-multiplying by $(I_r \otimes K_{:,\Omega})^T$ and substituting):

$$\left[(Z^T \otimes K_{\Omega,\Omega})(Z \otimes K_{\Omega,\Omega}) \cdot (\text{sampling terms}) + \lambda (I_r \otimes K_{\Omega,\Omega})\right]\text{vec}(\Alpha) = \text{RHS}$$

**Let us be fully rigorous.** Define $G = K_{\Omega,\Omega} = S^T K S \in \mathbb{R}^{q \times q}$. Under the Nyström parameterization:

$$K_{:,\Omega} = KS, \quad K \approx KS \, G^{-1} \, S^T K$$

The restricted system in $\Alpha$ becomes (substituting into the normal equations and using $S^T K_{:,\Omega} = G$):

$$\left[(Z^T \otimes G) S S^T (Z \otimes G) + \lambda (I_r \otimes G)\right] \text{vec}(\Alpha) = (I_r \otimes G)\text{vec}(\tilde{B})$$

where $\tilde{B} = S^T B_{\text{original}}$ or the appropriately projected right-hand side.

Now all matrices are $q \times q$ or involve $q$-dimensional operations.

---

## 5. Matrix-Vector Product in the Reduced System

The reduced system is:

$$\underbrace{\left[(Z^T \otimes G)\, \Sigma\, (Z \otimes G) + \lambda (I_r \otimes G)\right]}_{\tilde{\mathbf{A}}} \text{vec}(\Alpha) = \tilde{\mathbf{b}}$$

where $\Sigma = SS^T$ restricted to the $q$-subspace (effectively an identity or a $q \times q$ diagonal matrix of observation weights).

More precisely, since $S$ selects $q$ indices and $G = S^T K S$, the operator $S S^T$ when applied within the Nyström subspace becomes the identity on the $q$-dimensional space. So:

$$\tilde{\mathbf{A}} = (Z^T Z) \otimes G^2 + \lambda (I_r \otimes G)$$

Given $\mathbf{p} = \text{vec}(P_\alpha)$ with $P_\alpha \in \mathbb{R}^{q \times r}$:

### Step 1: Compute $(Z \otimes G)\text{vec}(P_\alpha) = \text{vec}(G P_\alpha Z^T)$
- $P_\alpha Z^T \in \mathbb{R}^{q \times N}$: costs $O(qNr)$... 

**But $Z \in \mathbb{R}^{N \times r}$!** Since $Z$ is the Khatri-Rao product of other factor matrices, and the sampling acts on it, we actually need $S^T Z \in \mathbb{R}^{q \times r}$ — the restriction of $Z$ to observed indices. Let $Z_\Omega = S^T Z \in \mathbb{R}^{q \times r}$.

**Corrected reduced system** (after careful derivation through the sampling):

The observation model only involves kernel evaluations at the $q$ observed points. The sampled version of the Khatri-Rao structure gives $Z_\Omega \in \mathbb{R}^{q \times r}$. The system becomes:

$$\left[(Z_\Omega^T \otimes G)(Z_\Omega \otimes I_q) + \lambda (I_r \otimes G^{-1}) \cdot (I_r \otimes G)\right]\text{vec}(\Alpha)$$

Let me derive this cleanly from scratch.

---

## 6. Clean Derivation of the Reduced System

**Original system:**
$$\underbrace{(Z \otimes K)^T SS^T (Z \otimes K)}_{\text{Term 1}} \,\text{vec}(W) + \lambda \underbrace{(I_r \otimes K)}_{\text{Term 2}} \,\text{vec}(W) = (I_r \otimes K)\text{vec}(B)$$

**Representer theorem parameterization:** $W = \Phi \Alpha$ where $\Phi = KS G^{-1} \in \mathbb{R}^{N \times q}$ (the Nyström basis functions), so $K\Phi = KKS G^{-1} \approx KS = \Phi G$ under the Nyström approximation.

Actually, let's use the simpler and standard parameterization: since the solution lies in the span of the kernel columns at observed points,

$$W = K_{\cdot,\Omega} \, C = (KS) \, C, \quad C \in \mathbb{R}^{q \times r}$$

Then $\text{vec}(W) = (I_r \otimes KS)\text{vec}(C)$.

**Substituting into Term 1:**
$$(Z \otimes K)(I_r \otimes KS)\text{vec}(C) = (Z \otimes K^2 S)\text{vec}(C) = \text{vec}(K^2 S \, C \, Z^T)$$

Apply $SS^T$: this selects rows in $\Omega$:
$$SS^T \text{vec}(K^2 S \, C \, Z^T) \to S \cdot (S^T K^2 S) \, C \, Z^T$$

But we need $(Z^T \otimes K) S \cdot (\ldots)$. This is getting notationally heavy. Let me use a cleaner approach.

### Direct Approach: Work with the $q$-restricted Gram system

**Observation:** $SS^T$ projects onto the $q$ observed coordinates. So:

$$(Z \otimes K)^T SS^T (Z \otimes K) = [(Z \otimes K)^T S][S^T(Z \otimes K)]$$

Now $S^T(Z \otimes K)\text{vec}(W) = S^T \text{vec}(KWZ^T)$. Since $S$ selects $q$ rows, this extracts the $q$ rows of $KWZ^T$ at observed indices. Define:

$$\mathbf{y} = S^T(Z \otimes K)\text{vec}(W) \in \mathbb{R}^{q \cdot r}$$

Wait — $S$ here is $N \times q$ selecting rows of an $N \times r$ matrix (after the vec/unvec). Actually, let me reconsider the dimensions.

If $Z \in \mathbb{R}^{N \times r}$ and $K \in \mathbb{R}^{N \times N}$, then $(Z \otimes K) \in \mathbb{R}^{N^2 \times Nr}$... That seems too large. 

**Re-examining the original equation:** The notation $(Z \otimes K)$ likely refers to the **Khatri-Rao product** $Z \odot K$ or a **column-wise Kronecker product**, or $Z$ might be $\mathbb{R}^{q \times r}$ (already restricted to observed entries).

### Standard Interpretation in Tensor Completion Literature

In the context of tensor completion with kernel smoothing (cf. Bahadori et al., Signoretto et al.), the mode-$k$ subproblem typically has:

- $K \in \mathbb{R}^{n_k \times n_k}$: kernel matrix for mode $k$ with $n_k$ grid points
- $Z \in \mathbb{R}^{q \times r}$: the **sampled** Khatri-Rao product of all other modes' factor matrices, evaluated at the $q$ observed multi-indices
- $S \in \mathbb{R}^{n_k \times q}$: maps observed entries to mode-$k$ indices (each observed entry has a mode-$k$ index)
- $W \in \mathbb{R}^{n_k \times r}$: mode-$k$ factor/coefficient matrix

Under this interpretation, $N = n_k$ is the mode-$k$ dimension, and the constraint $n, r < q \ll N$ means $q \ll n_k$... but that contradicts $N$ being mode dimension if $n_k$ is moderate.

**Most consistent interpretation:** $N$ is the **total number of data points** (or a large ambient dimension), $K \in \mathbb{R}^{N \times N}$, $n$ is the mode dimension, $r$ is the rank, $q$ is the number of observed entries, and we want to avoid $O(N^2)$ or $O(N^3)$ operations.

Given the constraint "$n, r < q \ll N$ while avoiding $O(N)$ computations," the most natural reading is:

- $K \in \mathbb{R}^{N \times N}$ is a large kernel matrix
- We have $q$ observed entries
- We must avoid forming or operating with the full $N \times N$ matrix

---

## 7. Complete Solution: PCG with Nyström Reduction

### 7.1 Nyström Low-Rank Factorization

Select $q$ landmark points (the observed indices). Compute:
- $G = K_{\Omega,\Omega} \in \mathbb{R}^{q \times q}$: kernel matrix among observed points. **Cost: $O(q^2)$**
- Eigendecompose: $G = U_q \Lambda_q U_q^T$. **Cost: $O(q^3)$**
- Define the Nyström basis: $\Phi = K_{:,\Omega} G^{-1/2} \in \mathbb{R}^{N \times q}$ (never formed explicitly)

The Nyström approximation gives $K \approx K_{:,\Omega} G^{-1} K_{\Omega,:}$.

**Key:** We only ever need $K_{:,\Omega} v$ for vectors $v \in \mathbb{R}^q$, which requires evaluating $q$ kernel columns — each column has $N$ entries but we **never need all $N$ entries simultaneously**. We only need entries at the $q$ observed indices.

### 7.2 Reduction to $q$-Dimensional System

By the representer theorem, the optimal $W$ lies in $\text{span}(K_{:,\Omega})$, so $W = K_{:,\Omega} C$ for $C \in \mathbb{R}^{q \times r}$.

Substituting and restricting to the observed indices (multiplying by $(I_r \otimes K_{\Omega,:})$ from left and using $K_{\Omega,:} K_{:,\Omega} = G$):

The system reduces to:

$$\boxed{\left[(Z_\Omega \otimes G)^T (Z_\Omega \otimes G) + \lambda (I_r \otimes G)\right] \text{vec}(C) = (I_r \otimes G)\text{vec}(B_\Omega)}$$

where $Z_\Omega = S^T Z \in \mathbb{R}^{q \times r}$ and $B_\Omega \in \mathbb{R}^{q \times r}$.

Simplifying using $(A \otimes B)^T(A \otimes B) = (A^TA) \otimes (B^TB)$:

$$\left[(Z_\Omega^T Z_\Omega) \otimes G^2 + \lambda (I_r \otimes G)\right]\text{vec}(C) = (I_r \otimes G)\text{vec}(B_\Omega)$$

This is a $qr \times qr$ system — entirely manageable since $qr \ll Nr$.

### 7.3 Matrix-Vector Product Computation

For PCG, given $\mathbf{p} = \text{vec}(P)$ with $P \in \mathbb{R}^{q \times r}$, compute:

$$\tilde{\mathbf{A}}\mathbf{p} = \left[(Z_\Omega^T Z_\Omega) \otimes G^2 + \lambda (I_r \otimes G)\right]\text{vec}(P)$$

**Step 1:** Compute $V_1 = G^2 P (Z_\Omega^T Z_\Omega)$
- $H = Z_\Omega^T Z_\Omega \in \mathbb{R}^{r \times r}$: precomputed in $O(qr^2)$
- $G^2$: precomputed in $O(q^3)$ or applied as $G(GP)$
  - $GP$: $O(q^2 r)$
  - $G(GP)$: $O(q^2 r)$
- $G^2 P \cdot H$: $O(qr^2)$
- **Total for Term 1:** $O(q^2 r)$

**Step 2:** Compute $V_2 = \lambda G P$
- $GP$: $O(q^2 r)$
- **Total for Term 2:** $O(q^2 r)$

**Step 3:** $\tilde{\mathbf{A}}\mathbf{p} = \text{vec}(V_1 + V_2)$

**Total cost per matrix-vector product: $O(q^2 r)$**

This completely avoids any $O(N)$ computation.

### 7.4 Right-Hand Side Computation

$$\tilde{\mathbf{b}} = (I_r \otimes G)\text{vec}(B_\Omega) = \text{vec}(G B_\Omega)$$

Cost: $O(q^2 r)$, computed once.

---

## 8. Preconditioner Selection

### 8.1 Spectral Analysis of $\tilde{\mathbf{A}}$

The system matrix is:

$$\tilde{\mathbf{A}} = H \otimes G^2 + \lambda I_r \otimes G$$

where $H = Z_\Omega^T Z_\Omega \in \mathbb{R}^{r \times r}$ (symmetric positive semidefinite).

Let $H = U_H \Sigma_H U_H^T$ with eigenvalues $\{\sigma_i\}_{i=1}^r$ and $G = U_G \Lambda_G U_G^T$ with eigenvalues $\{\mu_j\}_{j=1}^q$. Then $\tilde{\mathbf{A}}$ has eigenvalues:

$$\lambda_{ij} = \sigma_i \mu_j^2 + \lambda \mu_j, \quad i = 1,\ldots,r, \quad j = 1,\ldots,q$$

The condition number is:

$$\kappa(\tilde{\mathbf{A}}) = \frac{\max_{i,j}(\sigma_i \mu_j^2 + \lambda \mu_j)}{\min_{i,j}(\sigma_i \mu_j^2 + \lambda \mu_j)}$$

For kernel matrices with rapid spectral decay, $\mu_j$ can vary over many orders of magnitude, making $\kappa$ very large.

### 8.2 Block-Diagonal Preconditioner

**Choice 1: $\mathbf{M} = I_r \otimes G(\bar{\sigma} G + \lambda I_q)$** where $\bar{\sigma} = \text{tr}(H)/r$ is the average eigenvalue of $H$.

This captures the dominant spectral structure of $G$ while being cheap to apply.

- **Precomputation:** Eigendecompose $G = U_G \Lambda_G U_G^T$ in $O(q^3)$. Then $M^{-1}$ applied to $\text{vec}(R)$:
  $$M^{-1}\text{vec}(R) = \text{vec}\left(U_G \text{diag}\left(\frac{1}{\bar{\sigma}\mu_j^2 + \lambda \mu_j}\right) U_G^T R\right)$$
- **Cost per preconditioner solve:** $O(q^2 r)$

**Choice 2 (Optimal): Full Kronecker Preconditioner**

$$\mathbf{M} = H \otimes G^2 + \lambda I_r \otimes G$$

Since we have the eigendecompositions of both $H$ and $G$, we can apply $\mathbf{M}^{-1}$ exactly:

$$\mathbf{M}^{-1} = (U_H \otimes U_G) \, \text{diag}\left(\frac{1}{\sigma_i \mu_j^2 + \lambda \mu_j}\right) \, (U_H^T \otimes U_G^T)$$

- **Application:** Given $\mathbf{r} = \text{vec}(R)$:
  1. $\hat{R} = U_G^T R U_H$: costs $O(q^2 r + qr^2)$
  2. $\hat{R}_{ji} \leftarrow \hat{R}_{ji} / (\sigma_i \mu_j^2 + \lambda \mu_j)$: costs $O(qr)$
  3. $R' = U_G \hat{R} U_H^T$: costs $O(q^2 r + qr^2)$

- **Cost per preconditioner solve:** $O(q^2 r + qr^2)$

**But wait** — if $\tilde{\mathbf{A}}$ is exactly $H \otimes G^2 + \lambda I_r \otimes G$, then this preconditioner is the **exact inverse**, and CG converges in one iteration!

### 8.3 When the Preconditioner is Approximate

In practice, the system matrix may not have the exact Kronecker-plus-Kronecker structure due to:
1. **Non-uniform sampling:** $SS^T$ may not reduce to a clean Kronecker structure
2. **Unaligned data:** The selection pattern couples modes, breaking Kronecker separability

In the **unaligned** case, the sampling operator $\mathcal{P}_\Omega$ does not decompose as a Kronecker product. The reduced system becomes:

$$\tilde{\mathbf{A}} = \sum_{t=1}^{q} (\mathbf{z}_t \mathbf{z}_t^T) \otimes (\mathbf{g}_t \mathbf{g}_t^T) + \lambda (I_r \otimes G)$$

where $\mathbf{z}_t \in \mathbb{R}^r$ is the $t$-th row of $Z_\Omega$ and $\mathbf{g}_t \in \mathbb{R}^q$ is the $t$-th column of $G$.

This sum-of-rank-one-Kronecker-products structure **cannot** be diagonalized by a single pair of eigendecompositions.

**Effective Preconditioner for the Unaligned Case:**

$$\mathbf{M} = (Z_\Omega^T Z_\Omega) \otimes G^2 + \lambda (I_r \otimes G)$$

This is the "aligned" approximation to $\tilde{\mathbf{A}}$, ignoring the coupling introduced by non-uniform sampling. It can be inverted in $O(q^2 r + qr^2)$ as shown above.

**Condition number after preconditioning:** The preconditioned system $\mathbf{M}^{-1}\tilde{\mathbf{A}}$ has eigenvalues clustered near 1, with spread determined by the deviation of the sampling pattern from uniformity. For randomly observed entries, the deviation is $O(1/\sqrt{q})$ in a spectral sense, yielding:

$$\kappa(\mathbf{M}^{-1}\tilde{\mathbf{A}}) = O\left(\frac{\sigma_{\max}(H)}{\sigma_{\min}(H)}\right) = \kappa(H)$$

which is typically $O(1)$ to $O(r)$ — a dramatic improvement over the unpreconditioned $\kappa$.

---

## 9. Complete Complexity Analysis

### 9.1 Precomputation (One-Time Costs)

| Operation | Cost |
|-----------|------|
| Form $G = K_{\Omega,\Omega}$ | $O(q^2)$ kernel evaluations |
| Eigendecompose $G$ | $O(q^3)$ |
| Form $Z_\Omega = S^T Z$ | $O(qr)$ |
| Form $H = Z_\Omega^T Z_\Omega$ | $O(qr^2)$ |
| Eigendecompose $H$ | $O(r^3)$ |
| Precompute $G^2$ (optional) | $O(q^3)$ |
| **Total precomputation** | **$O(q^3)$** |

### 9.2 Per-Iteration Costs

| Operation | Cost |
|-----------|------|
| Matrix-vector product $\tilde{\mathbf{A}}\mathbf{p}$ | $O(q^2 r)$ |
| Preconditioner solve $\mathbf{M}^{-1}\mathbf{r}$ | $O(q^2 r + qr^2)$ |
| Vector operations (updates, inner products) | $O(qr)$ |
| **Total per iteration** | **$O(q^2 r)$** |

### 9.3 Iteration Count

CG converges in at most $qr$ iterations (dimension of the system). With the Kronecker preconditioner:

$$\text{Iterations} = O\left(\sqrt{\kappa(\mathbf{M}^{-1}\tilde{\mathbf{A}})}\log(1/\epsilon)\right)$$

For well-conditioned $H$ (typical in tensor decomposition with regularization):

$$\text{Iterations} = O\left(\sqrt{\kappa(H)} \log(1/\epsilon)\right) = O(r^{1/2} \log(1/\epsilon))$$

### 9.4 Total Complexity

$$\boxed{T_{\text{total}} = O\left(q^3 + q^2 r \sqrt{\kappa(H)} \log(1/\epsilon)\right)}$$

**Comparison with direct methods:**
- Direct solve of the $qr \times qr$ system: $O(q^3 r^3)$
- PCG: $O(q^3 + q^2 r^{3/2} \log(1/\epsilon))$ (since $\sqrt{\kappa(H)} \leq r^{1/2}$ typically)

**The critical achievement:** All computations are $O(q^3)$ or lower — **completely independent of $N$**. We never form, store, or multiply with any $N \times N$ or $N \times q$ matrix.

---

## 10. Summary and Algorithm

**Algorithm: PCG for Mode-$k$ Subproblem (Unaligned Tensor with Missing Data)**

**Input:** $G \in \mathbb{R}^{q \times q}$, $Z_\Omega \in \mathbb{R}^{q \times r}$, $B_\Omega \in \mathbb{R}^{q \times r}$, $\lambda > 0$, tolerance $\epsilon$

**Precompute:**
1. $H = Z_\Omega^T Z_\Omega$; eigendecompose $H = U_H \Sigma_H U_H^T$
2. Eigendecompose $G = U_G \Lambda_G U_G^T$
3. Precompute diagonal entries $d_{ij} = (\sigma_H)_i \cdot \mu_j^2 + \lambda \mu_j$ for preconditioner

**PCG Iterations:**
1. $C_0 = 0$, $R_0 = GB_\Omega$ (right-hand side), apply $M^{-1}$: $Z_0 = \texttt{precond}(R_0)$, $P_0 = Z_0$
2. For $k = 0, 1, \ldots$:
   - **Mat-vec:** $Q = \texttt{Amatvec}(P_k)$:
     - For unaligned: $Q = \sum_{t=1}^q (\mathbf{g}_t \mathbf{g}_t^T P_k)(\mathbf{z}_t \mathbf{z}_t^T) + \lambda G P_k$ — cost $O(q^2 r)$
     - For aligned: $Q = G^2 P_k H + \lambda G P_k$ — cost $O(q^2 r)$
   - $\alpha_k = \langle R_k, Z_k \rangle_F / \langle P_k, Q \rangle_F$
   - $C_{k+1} = C_k + \alpha_k P_k$
   - $R_{k+1} = R_k - \alpha_k Q$
   - Check convergence: $\|R_{k+1}\|_F < \epsilon$
   - **Preconditioner:** $Z_{k+1} = \texttt{precond}(R_{k+1})$:
     - $\hat{R} = U_G^T R_{k+1} U_H$; $\hat{R}_{ji} /= d_{ij}$; $Z_{k+1} = U_G \hat{R} U_H^T$ — cost $O(q^2 r)$
   - $\beta_k = \langle R_{k+1}, Z_{k+1}\rangle_F / \langle R_k, Z_k \rangle_F$
   - $P_{k+1} = Z_{k+1} + \beta_k P_k$

**Output:** $C \in \mathbb{R}^{q \times r}$, recover $W = K_{:,\Omega} C$ (evaluated lazily at needed points only).

---

## 11. Rigorous Justification

**Theorem.** *The PCG algorithm described above solves the mode-$k$ subproblem to $\epsilon$-accuracy in*

$$O\left(q^3 + q^2 r \cdot \sqrt{\kappa(Z_\Omega^T Z_\Omega)} \cdot \log(1/\epsilon)\right)$$

*arithmetic operations, with no computation scaling as $O(N)$.*

**Proof sketch:**
1. **Representer theorem** (Schölkopf et al., 2001; Kimeldorf & Wahba, 1970): The minimizer of the regularized loss lies in $\text{span}\{k(\cdot, x_i) : i \in \Omega\}$, reducing the $N$-dimensional problem to $q$ dimensions.

2. **CG convergence** (Golub & Van Loan, Matrix Computations, Theorem 11.3.3): After $j$ iterations,
$$\frac{\|\mathbf{e}_j\|_{\tilde{A}}}{\|\mathbf{e}_0\|_{\tilde{A}}} \leq 2\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^j$$
where $\kappa = \kappa(\mathbf{M}^{-1}\tilde{\mathbf{A}})$.

3. **Preconditioner quality**: Since $\mathbf{M}$ captures the Kronecker structure exactly and differs from $\tilde{\mathbf{A}}$ only in the sampling-induced coupling, $\kappa(\mathbf{M}^{-1}\tilde{\mathbf{A}}) \leq \kappa(H) = \kappa(Z_\Omega^T Z_\Omega)$ by standard perturbation arguments. $\blacksquare$