# Q10: Tamara G. Kolda - PCG for Tensor Decomposition

## Question
Given a d-way tensor 𝒯 ∈ ℝ^{n₁×n₂×⋯×n_d} (unaligned, with missing entries), we consider computing a CP decomposition of rank r where some modes are infinite-dimensional and constrained to be in a Reproducing Kernel Hilbert Space (RKHS). We use alternating optimization, focusing on the **mode-k subproblem** for an infinite-dimensional mode.

The system to be solved is:
$$[(Z \otimes K)^T S S^T (Z \otimes K) + \lambda(I_r \otimes K)] \text{vec}(W) = (I_r \otimes K) \text{vec}(B)$$

where:
- A_k = KW with K ∈ ℝ^{n×n} the psd RKHS kernel matrix for mode k
- W is the n × r unknown matrix
- This is a system of size nr × nr (standard solver costs O(n³r³))

**Explain how an iterative preconditioned conjugate gradient linear solver can solve this more efficiently. Explain the method, choice of preconditioner, matrix-vector products, and provide complexity analysis.**

## Correct Answer: **PCG with Diagonal Preconditioner**

The solution uses PCG on a **transformed symmetric system** based on the eigendecomposition of K, with a **diagonal preconditioner**.

## Key Proof Elements

### Solution Notes (Evaluation Criteria)
The author provided criteria for evaluating solutions:
1. Is problem transformed using eigendecomposition of K for better preconditioning? (Very advanced)
2. Does solution explain efficient matrix-vector products? (Standard expectation)
3. Does method create any O(N) = O(∏n_k) objects? (Bad if yes - worse than standard solver)
4. Does it propose a reasonable preconditioner? (Many options; must be easy to solve)

### 4.1 Direct Solution of UI Subproblem (Symmetric Form)
The original system is indefinite symmetric of size rn × rn. Adding regularization ρ > 0:
$$[F^T F + \lambda(I_r \otimes K) + \rho I_{rn}] \text{vec}(W) = \text{vec}(KB)$$

where F = S^T(Z ⊗ UD). This avoids forming the N × nr Kronecker product Z ⊗ K explicitly.

**Key matrices**:
- Ẑ ∈ ℝ^{q×r}: Row ℓ is (A_d(i_d^{(ℓ)},:) * ⋯ * A_1(i_1^{(ℓ)},:))^T
- K̂ ∈ ℝ^{q×n}: Row ℓ is K(i_k^{(ℓ)},:)
- F(ℓ,:) = Ẑ(ℓ,:) ⊗ K̂(ℓ,:)

### 4.2 Transforming the UI Subproblem
Using eigendecomposition K = UDU^T, transform to better-conditioned system:
$$[\bar{F}^T \bar{F} + \lambda(I_r \otimes D) + \rho I_{rn}] \text{vec}(\bar{W}) = \text{vec}(\bar{B})$$

where:
- W̄ = U^T W (solve for W̄, recover W = UW̄)
- F̄ = S^T(Z ⊗ UD)
- B̄ = DU^T B

### 4.3 Key Lemmas for PCG Solution
**Lemma 1**: Matrix-vector product Cx = (A * BX)1_r where C row-wise is C(ℓ,:) = A(ℓ,:) ⊗ B(ℓ,:).
- Cost: O(q(r + n)) instead of O(qrn) for explicit C

**Lemma 2**: C^T v = vec(B^T diag(v) A)
- Cost: O(q(r + n)) instead of O(qrn)

**Lemma 3**: diag(C^T C) = vec((B * B)^T (A * A))
- Cost: O(q(r² + n²)) instead of O(qr²n²)

### 4.4 PCG Solution of Transformed UI Subproblem
Define H = UD ∈ ℝ^{n×n} and Ĥ ∈ ℝ^{q×n} (rows selected by known entries).

Matrix-vector products without forming Kronecker products:
$$(\bar{F}^T \bar{F} + \lambda(I_r \otimes D) + \rho I_{rn}) x = \text{vec}\left(\hat{H}^T \text{diag}\left((\hat{Z} * \hat{H}X)1_r\right) \hat{Z}\right) + \lambda DX + \rho X$$

**Diagonal Preconditioner**:
$$\bar{D} = \text{diag}(\text{diag}(\bar{F}^T \bar{F})) + \lambda(I_r \otimes D) + \rho I_{rn}$$

The diagonal d̄ = diag(D̄) is computed as:
$$\bar{d} = \text{diag}(\bar{F}^T \bar{F}) + \lambda(1_r \otimes \text{diag}(D)) + \rho 1_{rn}$$
$$= \text{vec}((\hat{H} * \hat{H})^T (\hat{Z} * \hat{Z})) + \lambda(1_r \otimes \text{diag}(D)) + \rho 1_{rn}$$

### 4.5 Comparison of Costs

| Description | Direct Symmetric | PCG Iterative |
|-------------|------------------|---------------|
| Factorize K = UDU^T (one-time) | — | O(n³) |
| Compute Ẑ and MTTKRP B := TZ | O(qrd) | O(qrd) |
| Form F (and G) or H | O(qrn) | O(n²) |
| Form matrix for linear solve | O(qr²n²) | — |
| Form right-hand side | O(n²r) | O(n²r) |
| Form Preconditioner (d̄) | — | O(qn² + qr²) |
| Solve system | O(r³n³) | O(pnqr) |
| Recover W | — | O(n²r) |
| **Total Cost** | O(qn²r² + n³r³) | O(qn² + qr² + qnrp) |
| **Storage** | O(qnr + r²n²) | O(qn + qr) |

**Summary**: The direct method is cubic in the unknown matrix W size. PCG iterative method is orders of magnitude lower, depending on iterations p needed for convergence. Storage is also significantly lower: qrn for direct vs qn for PCG.

## References
- Ballard & Kolda (2025) - Tensor Decompositions for Data Science, Cambridge University Press

## AI Failure Modes (from First Proof Commentary)
1. **BEST LLM SOLUTION WAS CORRECT AND BETTER**: Had an insight that was "obvious in hindsight but that I had not seen yet myself"
2. **Lower complexity**: LLM solution lowered the computational complexity
3. **Missing citations**: The LLM solution didn't meet standards for appropriate citations
4. **Author's transformation not necessary**: The problem was open-ended and transformation wasn't required
5. **Main idea traceable**: Author found the main idea in arXiv:1601.01507 ("subsampled kronecker product matvec")
