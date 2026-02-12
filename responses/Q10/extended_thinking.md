# Q10 - Extended Thinking

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T23:17:30.503644+00:00
**Temperature:** 1
**Thinking Effort:** max
**Response Hash:** `01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`

---

## Internal Thinking

<details>
<summary>Click to expand thinking process</summary>

Let me analyze this research-level problem about solving mode-k subproblems in tensor decomposition with missing data. This relates to work on unaligned tensor data, likely in the context of coupled or multi-modal tensor factorization where observations are not on a regular grid.

Let me carefully parse the problem. We have the system:

$$[(Z \otimes K)^T S S^T (Z \otimes K) + \lambda (I_r \otimes K)] \text{vec}(W) = (I_r \otimes K) \text{vec}(B)$$

where:
- $K$ is some kernel matrix (likely $q \times q$ or related to basis functions)


- $Z$ is a factor or coefficient matrix
- $S$ is a selection or sampling matrix that handles missing entries
- $\otimes$ denotes the Kronecker product
- $\lambda$ is a regularization parameter
- $I_r$ is the $r \times r$ identity matrix
- $W$ is the unknown we're solving for
- $B$ is some right-hand side data

The critical constraint is $n, r < q \ll N$, which means we need to avoid $O(N)$ computations and exploit the low-rank structure of the problem.

Now I'm reconsidering what these dimensions actually represent. In the context of unaligned tensor data with missing entries, $N$ is probably the total number of observations, $q$ is the number of basis functions or grid points, $r$ is the tensor rank, and $n$ relates to a mode dimension. The selection matrix $S$ picks out observed entries, while $K$ likely evaluates kernel or basis functions, and $Z$ probably contains Khatri-Rao products of other factor matrices. This looks like a functional tensor decomposition problem where the data aren't on a regular grid, so we need basis function interpolation to handle the unaligned observations. where each $u_k$ is represented as a linear combination of basis functions with coefficients $w_{lj}^{(k)}$. For the mode-$k$ subproblem, I need the kernel matrix $K$ (the Gram matrix of basis functions, sized $q \times q$) and $Z$ as the Khatri-Rao product of coefficient matrices from the other modes. Let me work through the dimensions more carefully—I'm tracking the number of observed entries $N$, basis functions $q$, CP rank $r$, and unique observation points $n$ in each mode to make sure everything aligns properly.

Now I'm examining the linear system structure. The selection matrix $S$ is either a diagonal matrix of size $N \times N$ or a rectangular selection matrix picking out observed entries, and the key computational challenge is that forming $SS^T$ or the full Khatri-Rao product scales as $O(N)$, which I want to avoid. Looking at the system more carefully, the coefficient matrix involves $(Z \otimes K)^T SS^T (Z \otimes K) + \lambda(I_r \otimes K)$ acting on $\text{vec}(W)$, where $W$ is $q \times r$ so the vectorized form has dimension $qr$.

For the preconditioned conjugate gradient approach, the critical operation is computing matrix-vector products $Av$ efficiently. I need to figure out how to apply $(Z \otimes K)v$ without explicitly forming the Kronecker product, which means understanding how to reshape $v$ as a matrix and use the properties of Kronecker products to avoid the $O(N)$ cost. I need to work through the dimensions more carefully here. If $Z$ is $m \times r$ and $K$ is $q \times q$, then $Z \otimes K$ has dimensions $mq \times rq$. Let me verify the Kronecker product identity with these specific dimensions to make sure the vectorization formula is correct. I need to figure out what $p$ represents in this context. Looking at the CP decomposition setup, I'm realizing that $S$ is probably related to the observed data structure, and I should think through the mode-$k$ update more carefully—the Khatri-Rao product of the other factor matrices is what I need to focus on here.

For the unaligned case with basis functions, each factor is represented as $U^{(k)} = \Phi^{(k)} W^{(k)}$, where $\Phi^{(k)}$ is the basis evaluation matrix and $W^{(k)}$ holds the coefficients. I'm thinking $K$ is likely a kernel matrix—probably the $q \times q$ Gram matrix from the kernel evaluations—and the whole model is built on kernel or GP-based representations for the factor functions.

Now I'm working through the mode-$k$ subproblem where I fix all other factors and solve for $W^{(k)}$. The observation model expresses each entry as a sum over components of products of factor function evaluations, and I need to set up the optimization structure for this system.

I'm reformulating this as a linear system where the matrix $A$ combines the data term $(Z \otimes K)^T S S^T (Z \otimes K)$ with a regularization term $\lambda (I_r \otimes K)$, and I need to solve for the vectorized weights. For efficient computation using preconditioned conjugate gradient, I need to work out how to compute matrix-vector products with this structure.

Computing matrix-vector products with Kronecker products... I need to reconsider the structure for the unaligned case—here the observations are scattered at arbitrary points rather than on a grid, so $Z$ becomes an $N_{\text{obs}} \times r$ matrix where each row is the Hadamard product of the other factors evaluated at that observation's indices, while $K$ is the $q \times q$ kernel matrix and each observation $i$ has its own kernel evaluation $K_{x_i}$ at the observation point. But I'm getting confused about how the Kronecker product actually applies in this setting.

Let me reconsider the dimensions more carefully. If we have $N$ observation points for mode $k$ and $K$ is the kernel evaluation matrix $K_{ij} = k(x_i, z_j)$, then $K$ should be $N \times q$, but the regularization term $I_r \otimes K$ multiplied by $\text{vec}(W)$ (which is $qr \times 1$) means $(I_r \otimes K)$ must be $qr \times qr$, so $K$ itself needs to be square.

So $K$ is indeed $q \times q$—the kernel Gram matrix at inducing points. This means $(Z \otimes K)$ with $Z$ being $p \times r$ gives us a $pq \times rq$ matrix, and $(Z \otimes K)^T S S^T (Z \otimes K)$ is $rq \times rq$, matching the dimensions of $(I_r \otimes K)$. For this to work, $S$ must be $pq \times m$ for some $m$, and it's likely a selection or masking matrix.

In the missing data case, $S$ selects observed entries—either as a diagonal 0/1 projector where $S S^T = S$, or more typically as a tall thin matrix of size $N_{\text{obs}} \times pq$ that picks out the observed positions, making $S S^T$ a $pq \times pq$ diagonal matrix with 1s at observed locations.

Looking at the expression $(Z \otimes K)^T S S^T (Z \otimes K)$, if $S$ is diagonal then this simplifies to $(Z \otimes K)^T S (Z \otimes K)$, which matches the standard missing data formulation where we sum squared errors only over observed entries—equivalent to having a diagonal indicator matrix $\Omega$ in the loss.

I'm getting bogged down in the dimension details here, so let me step back and focus on what the algorithm actually needs to do.

I think this might be related to work on scalable GP regression for unaligned tensor data, where the tensor is decomposed as a sum of rank-1 functions with GP priors on each mode, and observations come at arbitrary locations with missing entries. In that setting, the mode-$k$ update would involve the kernel matrix $K$ at inducing points, a matrix $Z$ capturing contributions from other modes via Khatri-Rao products, a selection operator $S$ for observed entries, and the weight matrix $W$ for that mode.

For the PCG solver, I'm working with a system $A \cdot \text{vec}(W) = b$ where $A$ involves the Kronecker product $(Z \otimes K)$ combined with the observation operator and a regularization term. The key insight is that while the system dimension $qr$ is moderate (since $q$ is large relative to data but small relative to the full tensor), computing matrix-vector products with $A$ efficiently is the bottleneck—I need to avoid forming $A$ explicitly and keep the cost below $O(N)$ per iteration.

Now I'm reconsidering the dimensions more carefully. The matrix $S$ encodes which entries are observed, and $N$ represents the total possible entries in the tensor, which could be enormous. But the actual number of observed entries is much smaller, so I should leverage sparsity in $S$ rather than treating it as a dense $N \times N$ matrix. Let me think through the structure: $Z$ likely has dimension related to the observations, and $K$ is the kernel matrix—I need to clarify how these dimensions interact to avoid unnecessary $O(N)$ complexity.

For the CP decomposition with missing data, the mode-$k$ update involves computing a Gram-like matrix from the Hadamard products of the other factors, then solving a system that only touches the observed entries.

When kernelizing this, each factor becomes a linear combination of kernel evaluations, so the prediction becomes a sum over the rank-$r$ components where each component is a kernel evaluation weighted by the learned coefficients. I'm reconsidering the structure here—maybe each mode has its own set of observation points, and the data lies on a grid formed by these points. Let me clarify the distinction between the observation kernel matrix mapping from data points to inducing points, and the inducing point kernel matrix itself, then work through how the Kronecker product structure actually emerges in the full model. Right, so in the unaligned case the Kronecker structure doesn't hold cleanly because observations correspond to different coordinates in mode $k$. The selection matrix $S$ is doing the real work here—it's picking out which entries we actually observe from the full prediction space. Let me think about this more carefully: the design matrix is still $\tilde{K} = Z \otimes K$, where $Z$ captures the other modes and $K$ is the kernel for mode $k$, but now $S$ acts as both a selector and a way to handle the misalignment by only penalizing the observed entries in the data fit term.

When I take the derivative of the regularized least squares objective with respect to $\text{vec}(W)$, I get the normal equations with $S S^T$ weighting the data fit, but the regularization term $(I_r \otimes K)$ doesn't naturally emerge from this setup unless the problem is formulated differently—maybe $B$ is defined in a way that absorbs some of this structure, or there's a variational interpretation I'm missing.

Rather than chase down the exact derivation, let me focus on solving the linear system as stated: I need to handle the matrix equation with the Kronecker product structure efficiently, where the left side combines a data-dependent term $(Z \otimes K)^T S S^T (Z \otimes K)$ with the regularization $(I_r \otimes K)$, and the right side is $(I_r \otimes K) \text{vec}(B)$.

For the preconditioned conjugate gradient approach, I'll need to compute matrix-vector products with the full system matrix $A$, which means reshaping vectors as $q \times r$ matrices and applying the Kronecker products and their transposes in sequence.

The regularization term is straightforward—just applying $K$ to $V$, which costs $O(q^2 r)$. For the data fit term, I'm computing $(Z \otimes K)^T S S^T (Z \otimes K) \text{vec}(V)$ by first forming $KVZ^T$ through two matrix multiplications, but if $p$ is large this becomes expensive.

Let me reconsider the problem structure. Maybe $Z$ doesn't actually have $N$ rows, or perhaps $S$ is sparse. The key insight is that if $S$ is a selection matrix for observed entries with only $|\Omega|$ nonzeros, I can decompose the Kronecker product term using this sparsity structure rather than materializing the full $N$-sized operations.

Using the vec-Kronecker identity, I can express the matrix-vector product as a sum over observed entries, where each term involves the outer products of the corresponding $z$ and $k$ vectors. But I need to be careful about how the vectorization interacts with the Kronecker structure here.

The sum has $|\Omega|$ terms which could be as large as $N$, so I need to think about whether there's a way to exploit the structure of $SS^T$ to avoid computing the full system. If $S$ is a binary selection matrix, then $SS^T$ would be diagonal, which might help. Let me reconsider how to compute $(Z \otimes K)^T SS^T (Z \otimes K)$ more efficiently by leveraging this structure.

Actually, I'm wondering if the key insight is that when observations are at specific locations for each mode, I could work with a reduced kernel matrix $\tilde{K}$ evaluated only at those observation points rather than the full kernel matrix. This would suggest using the Khatri-Rao product instead of the standard Kronecker product, but the problem explicitly uses $Z \otimes K$. Let me step back and focus on what actually makes this tractable—there must be some structural property I'm missing that prevents this from requiring $N$ separate computations.

The constraint $n, r < q \ll N$ is the key—I need to solve a $qr \times qr$ system without ever touching the full $N$-dimensional space. In a preconditioned conjugate gradient approach, each iteration just needs one efficient matrix-vector product with $A$, which I can achieve by exploiting the Kronecker structure, sparsity in $S$, and any low-rank properties. If the observations concentrate at a small number of unique locations per mode with a cross-kernel matrix relating observations to inducing points, I could potentially work entirely in the reduced space defined by $q$ and $r$.

But I'm getting caught up in the inducing point framework when I should focus on what the problem actually asks—how to solve the stated mode-$k$ subproblem efficiently using PCG without forming the full system explicitly.

The key is that $(Z \otimes K)^T S S^T (Z \otimes K)$ has structure I can exploit. If $S$ is a masking operator for missing entries, then $S S^T$ is likely a diagonal matrix $\Omega$ with 0/1 indicators. This means I need to think about how to compute matrix-vector products with this system efficiently while respecting the constraint that $n, r < q \ll N$, and I should avoid any operations that scale with the full dimension $N$.

When I partition observations by their mode-$k$ index, each location $i$ (out of $n_k$ locations) has associated observations, and I can express the contribution to the Gram matrix as a sum over observations grouped by their mode-$k$ position, where each observation contributes a rank-1 outer product of the corresponding latent factor and kernel evaluation. I'm working through the matrix-vector product by applying the Kronecker product properties, which lets me factor out the kernel vectors and reorganize the computation as a sum over locations. Now I need to verify the computational complexity for each term—specifically checking whether multiplying the intermediate result by $M_i$ gives the dimensions I expect. I'm working through the complexity analysis more carefully now. Let me reconsider using the Kronecker product identity to simplify $(M_i \otimes k_i k_i^T) \text{vec}(V)$ and properly account for the computational costs at each step. I'm recalculating the matrix multiplication order—computing $k_i^T V$ first gives a $1 \times r$ vector with cost $O(qr)$, then multiplying by $k_i$ produces the outer product, and finally applying $M_i$ brings the total cost to $O(qr^2)$. ) \in \mathbb{R}^{q \times r}$: cost $O(qr)$ (outer product-like)
- $(k_i k_i^T V) \cdot M_i \in \mathbb{R}^{q \times r}$: cost $O(qr^2)$

But we can be smarter:
$k_i k_i^T V M_i = k_i (k_i^T V M_i)$
- $k_i^T V$: $1 \times r$, cost $O(qr)$
- $(k_i^T V) M_i$: $1 \times r$, cost $O(r^2)$
- $k_i \cdot [(k_i^T V) M_i]$: $q \times r$ (rank-1 outer product extended), cost $O(qr)$

Total per $i$: $O(qr + r^2)$

Summing over all $n_k$ values gives $O(n_k(qr + r^2))$, which simplifies to $O(nqr)$ since $n_k \leq n < q$ and $r < q$. This is much better than $O(N)$ when $N \gg q > n$.

The bottleneck is actually precomputing the $M_i$ matrices themselves. Each $M_i = \sum_{\omega: \omega_k = i} z_\omega z_\omega^T$ requires iterating through all observations with mode-$k$ index $i$, and doing this for all $M_i$ means scanning the entire dataset of $|\Omega|$ observations.

Precomputing all $M_i$ costs $O(|\Omega| r^2)$. If $|\Omega| < N$ due to missing data and is on the order of $n_1 \cdot n_2 \cdots n_K$ or smaller, this is acceptable. But if $|\Omega|$ could approach $O(N)$, I need to reconsider the approach.

Actually, I think the key distinction is that in the unaligned setting, we have $N$ observations at arbitrary points, each with coordinates across modes. For mode $k$, there are only $n_k$ unique locations, and similarly for other modes. The total possible aligned entries would be much smaller than $N$.

Re-reading the problem constraints: $n, r < q \ll N$ suggests that $n$ is the number of unique observation points per mode, $r$ is the rank, $q$ is the number of basis functions, and $N$ is the full tensor size. With $q \ll N$, the inducing point approach gives us a computationally tractable reduced representation.

Now I'm setting up the precomputation phase. For each unique mode-$k$ index, I need to aggregate the outer products of latent vectors into matrices $M_i$ that are $r \times r$, which costs $O(|\Omega| r^2)$ time and $O(n r^2)$ storage. Then I'm computing kernel evaluations between each unique mode location and the inducing points, producing vectors of size $q$ for each of the $n$ unique locations.

Actually, let me reconsider the structure here. I have the Kronecker product $(Z \otimes K)$ where $K$ is $q \times q$, and I'm looking at $(Z \otimes K)^T S S^T (Z \otimes K)$. If $Z$ is $n \times r$, then the Kronecker product expands to something much larger, and I need to think through what the actual dimensions are.

The key insight is that $(Z \otimes K) \text{vec}(V)$ is equivalent to $\text{vec}(KVZ^T)$, which transforms a $qr$-dimensional vector into an $nq$-dimensional space. But I'm getting confused about what $S$ is operating on and whether the dimensions actually align. Let me step back and reconsider whether I'm mixing up different formulations here—maybe $K$ isn't the inducing kernel matrix but rather something else entirely in this context.

Actually, looking at the regularization term with $I_r \otimes K$, that constrains what $K$ can be. If $K$ is $q \times q$ as the inducing point kernel, then in the tensor framework with $q_k$ inducing points per mode, each factor would be built from these kernel matrices, and the cross-kernels between observations and inducing points would give us the rectangular matrices we need for the approximation.

But wait—if $K$ appears in the regularization through the Kronecker product structure, then the original system might actually come from substituting the inducing point parameterization directly into a regularized least squares problem, where $\Sigma$ gets replaced by something involving these kernel matrices.

Let me just focus on the three main points I need to address.

For using PCG on this system, I need to verify that $A$ is positive definite—which it should be if $K$ is positive definite—and then apply a preconditioner to speed up convergence. For the matrix-vector products, I can exploit the Kronecker structure and avoid materializing the full matrix by precomputing key intermediate results. The preconditioner could be the regularization term itself or a block-diagonal approximation, and the per-iteration complexity should be manageable given the structure.

Now I'm working through the actual computation of $Ax$ by breaking it into the regularization and data fit components, using the Kronecker product properties to keep costs down.

For the data fit term, I can compute $(Z \otimes K)^T S S^T (Z \otimes K) \text{vec}(V)$ efficiently by first applying $(Z \otimes K)$ to get $\text{vec}(KVZ^T)$, which costs $O(q^2r)$ for the matrix product $KV$ and then $O(qrp)$ to multiply by $Z^T$.

Then I apply the selection operator $S S^T$, which is $O(pq)$ if $S$ has a simple structure like being diagonal. Finally, I transpose back through $(Z \otimes K)^T$ by reshaping and computing $K^T W_{\text{mat}} Z$, costing $O(q^2p)$ and $O(qpr)$ respectively.

The total complexity works out to $O(q^2p + qpr)$, which simplifies to $O(qN)$ when $p \sim N$.

Now I'm considering whether to precompute the Gram matrix $\Gamma = (Z \otimes K)^T S S^T (Z \otimes K)$ upfront, though that's a $qr \times qr$ matrix and might require $O(N)$ operations to form. Once I have it, each matrix-vector product would be $O(q^2r^2)$, but the real constraint is avoiding $N$-dimensional computations entirely—either by precomputing sufficient statistics during a preprocessing step that only touches the observed entries, or by finding a way to compute the products without materializing the full $N$-dimensional objects.

I'm now breaking down the structure of this Gram matrix into $r \times r$ blocks of size $q \times q$ each, where the $(i,j)$-th block involves summing over observed indices. But I realize I need to be clearer about what $S$ actually represents—I'm assuming it's a binary selection matrix whose product $S S^T$ gives a diagonal matrix indicating which entries are observed.

Let me reconsider the possibilities: either $S$ selects observed rows from the vectorized data, making $S S^T$ the identity on observed entries, or $\Omega = S S^T$ is some known diagonal matrix encoding the observation pattern. Rather than getting bogged down in the exact form, I'll just treat $\Omega = S S^T$ as a given $pq \times pq$ matrix and proceed from there.

Now I'm thinking about this differently—working directly with the individual observations. For each observed entry, I have the mode-$k$ coordinate, the latent factors from other modes, and the observed value itself. The kernel evaluations at each observation point form a vector, and stacking these across all observations gives me a design matrix where each column is the Kronecker product of the latent factors with the corresponding kernel vector.

The normal equation emerges from this formulation, but it's not quite matching what I expected. The right-hand side suggests there's a prior or regularization term involving $B$ that I need to account for more carefully. Let me focus on understanding the left-hand side structure first.

Now I'm computing the Gram matrix $\Phi^T \Phi$ by expanding the Kronecker products—each pair of observations contributes a rank-one update in the Kronecker product form. The key insight is that since the mode-$k$ locations repeat across observations, I can group by unique locations to reduce the computational cost from $O(|\Omega| q^2 r^2)$ down significantly.

For each unique location $i$, I precompute $M_i$ as the sum of outer products $z_\omega z_\omega^T$ over all observations sharing that location, which takes $O(|\Omega| r^2)$ total. Then the full Gram matrix becomes a sum of $n$ Kronecker products between these $r \times r$ matrices $M_i$ and the rank-one matrices $\kappa_i \kappa_i^T$.

Now I'm checking whether the expression $(Z \otimes K)^T SS^T (Z \otimes K)$ matches this structure—it seems like $S$ should aggregate contributions from observations at the same mode-$k$ location, effectively encoding the same computation through the Kronecker product structure.

When there's no missing data, $SS^T$ becomes the identity matrix, which gives us the clean Kronecker factorization $(Z^T Z) \otimes (K^T K)$. But with missing entries, $SS^T$ deviates from identity and breaks that nice structure. The key efficiency gain comes from precomputing sufficient statistics instead of working directly in the full $N$-dimensional or $nq$-dimensional space—I can capture everything needed through aggregated computations across the observations.

For the matrix-vector product, I'm decomposing it into a sum over individual observations where each term involves computing $\kappa_i^T V$ first, then multiplying by $M_i$, and finally accumulating the results with the $\kappa_i$ vectors. I'm finishing the dimension analysis for the outer product operation, then realizing the total cost is $O(nqr)$ for the main computation. But I also need to account for precomputing the kernel vectors and the $M_i$ matrices—the kernel vectors take $O(nq)$ and the $M_i$ matrices take $O(|\Omega| r^2)$, which are both manageable since we're working with much smaller dimensions than the full dataset size $N$. As long as $|\Omega| \ll N$ (which is the case with missing data) or $|\Omega|$ is polynomial in $n$ and $r$ (not $N$), this is fine.

**But wait:** In a tensor of $K$ modes with $n_k$ entries each, $N = \prod_k n_k$, which is exponential in $K$. The number of observations $|\Omega|$ might be $O(\text{poly}(n_k))$, which is much less than $N$.

Actually, in many applications, $|\Omega| \leq N$ but the saving comes from not iterating over all $N$ possible entries.

The precomputation of $M_i$ iterates over $|\Omega|$ entries at cost $O(|\Omega| r^2)$, while each PCG iteration costs $O(nqr + q^2r)$ independent of $|\Omega|$. Since $|\Omega|$ is typically manageable and much smaller than $N$, this avoids the exponential blowup.

Now I need to think more carefully about what $Z$ represents in the $Z \otimes K$ term and how the dimensions work out in the CP decomposition. - Each mode $k$ has a factor matrix $U^{(k)} \in \mathbb{R}^{n_k \times r}$
- The Khatri-Rao product of all factors except mode $k$: $Z = U^{(K)} \odot ... \odot U^{(k+1)} \odot U^{(k-1)} \odot ... \odot U^{(1)}$
- $Z$ has $\prod_{m \neq k} n_m$ rows and $r$ columns

Now I'm realizing the Khatri-Rao product is actually the column-wise Kronecker product, which is different from the full Kronecker product. If $Z$ is an $n' \times r$ matrix, then $Z \otimes K$ would be $n'q \times rq$, but I'm wondering if $Z$ in this context refers to something smaller than the full Khatri-Rao product, or if the notation means something different entirely.

Let me just work with the most reasonable interpretation given the constraints that $n, r < q \ll N$. I'll set up the problem assuming there are $n$ unique observation points in mode $k$, $K$ is the $q \times q$ kernel matrix at inducing points, $Z$ captures contributions from the other modes, $S$ handles missing entries, and the overall system matrix has dimensions $qr \times qr$.

For the mode-$k$ subproblem solved with PCG, the system $Ax = b$ has a symmetric positive definite matrix $A$ when $K$ is positive definite, which makes conjugate gradient applicable. The key insight is decomposing the data-fit Gram matrix as a sum over the $n$ unique observation points, where each term involves the outer product of kernel vectors evaluated at those points.

Before running CG iterations, I precompute the kernel vectors $\kappa_i$ for all unique mode-$k$ locations and aggregate the corresponding Gram matrices $M_i$ that collect contributions from observations at each location.

For the matrix-vector product during CG, I need to handle both the regularization term (which applies the kernel matrix to the vectorized coefficient matrix) and the data-fit term (which sums contributions from each location weighted by the aggregated Gram matrices).

The algorithm iterates through each location, computing intermediate products efficiently: first contracting the kernel vector with the coefficient matrix to get a row vector, then multiplying by the location's matrix, and finally accumulating the outer product back into the result matrix. This avoids explicitly forming the large Kronecker product and instead leverages the structure to compute the result in $O(nqr)$ time.

For the preconditioner, I'm considering a regularization-based approach using a Kronecker structure with the kernel matrix. The key advantage is that solving the preconditioner system reduces to applying the inverse of the kernel matrix to each column of the residual, which costs $O(q^2 r)$ per solve after precomputing the Cholesky factorization.

Alternatively, I could use a block-diagonal preconditioner that aggregates contributions across all samples into a regularized Gram matrix, then combines it with the kernel inverse via Kronecker product. This gives me a closed form for the inverse that's efficient to apply.

The computational strategy is to precompute the matrix inverses upfront—the regularized Gram matrix takes $O(r^3)$ and the kernel inverse takes $O(q^3)$—then each solve applies these precomputed factors through a sequence of matrix multiplications that costs $O(q^2 r)$ total.

For the preconditioner, I'm considering a few options: the full system approximation works well when data is complete but ignores missing entries, while a simpler diagonal preconditioner is cheaper but less effective. The overall complexity breaks down into precomputation costs for the kernel vectors, Gram matrices, and matrix factorizations, followed by RHS assembly.

Each PCG iteration involves a matrix-vector product, preconditioner solve, and vector operations, totaling $O(q^2 r + nqr)$ per step. Over $T$ iterations this scales as $O(T(q^2 r + nqr))$, which simplifies to roughly $O(q^3)$ worst-case but typically much better since $r \ll q$. Now I'm comparing this against the cost of forming and solving $A$ directly. I need to be more careful about the decomposition structure here. Let me reconsider what's happening with the Kronecker product and how the factor matrices actually interact with the sampling operator $S$ in this formulation. Now I'm moving to the unaligned case where the factor vectors are represented as kernel expansions over anchor points, and the model predicts observations at arbitrary continuous locations by evaluating these kernel-based factors and taking their element-wise product. I'm expressing the prediction as a vectorized form using the Kronecker product, then constructing the design matrix for all observations by combining the kernel evaluations with contributions from the other modes. The Gram matrix accumulates these outer products across all observations.

Now I'm grouping observations by their unique mode-1 locations to simplify the computation, where each group's contribution is weighted by the sum of outer products of the mode contributions. For regularization in this kernel framework, I'm applying the standard RKHS penalty that penalizes the weight vector in the dual space using the inverse kernel matrix.

Looking at how the term $(Z \otimes K)^T SS^T (Z \otimes K)$ connects to my grouped structure, I'm setting up $Z$ as the matrix of mode contributions and examining whether $K$ represents the kernel matrix or its inverse depending on the specific formulation being used. I'm working through whether the Kronecker product formula actually applies here, since the standard property $(Z \otimes K)^T (Z \otimes K) = (Z^T Z) \otimes (K^T K)$ doesn't seem to match the structure when observations are scattered across different mode-1 locations. Maybe the notation is using $\otimes$ to denote the Khatri-Rao product instead, or perhaps the problem assumes a regular grid where I can reformulate $Z$ as a Khatri-Rao product of the other mode factors.

If I set up the full design matrix as $Z \otimes K$ with $N = n_{-1} n_1$ total rows, then apply a selection matrix $S$ to extract only the observed entries, I get $(Z \otimes K)^T S S^T (Z \otimes K)$ as an $rq \times rq$ Gram matrix. The challenge is that computing this naively requires iterating over all $N$ entries, but I can decompose $SS^T$ to avoid that cost.

Since $SS^T$ is diagonal with 1's at observed positions and 0's elsewhere, I can rewrite the product as a sum over just the observed indices: $(Z \otimes K)^T S S^T (Z \otimes K) = \sum_{\alpha \in \Omega} (Z \otimes K)_\alpha^T (Z \otimes K)_\alpha$, which only touches the rows corresponding to observed entries. I'm working through the algebra and realizing this matches what I derived earlier—grouping the sum by the mode-1 index $j$ gives me $M_j \otimes (k_j k_j^T)$ where $M_j$ aggregates the outer products $z_i z_i^T$ for all observations paired with that mode-1 point.

Now I need to clarify what $k_j$ actually represents in the tensor product structure. If $K$ is $q \times q$ at the inducing points, then the dimensions don't quite line up the way I initially thought—I need to be more careful about whether $k_j$ is a row of $K$ or something else, and how the Kronecker product actually maps the indices. I'm reconsidering the structure—$K$ should be the cross-kernel matrix $K_{nq}$ from observation points to inducing points rather than the kernel between inducing points, which changes the dimensions so that $Z \otimes K$ becomes $n_{-1}n \times rq$, and the row indexing now corresponds to actual observation points in mode $k$.

But this creates a problem: if $K = K_{nq}$ in the data fit term, then $(I_r \otimes K)$ in the regularization would be $rn \times rq$, which can't work as a $rq \times rq$ matrix, so maybe $K$ means something different in each context, or there's a transformation I'm missing.

Looking at the full equation again, the same $K$ appears in both the data fit and regularization terms, so it has to be $q \times q$ consistently. Perhaps in a multi-mode GP tensor setup with inducing points, $Z$ already encodes the cross-kernel mappings for the other modes, and what we're seeing is the isolated mode-$k$ subproblem where $K$ represents the inducing-point kernel for that specific mode.

Given the constraint that $n, r < q \ll N$ and the system is $qr \times qr$, let me work with this interpretation and focus on the key structural insights rather than speculating further about the exact dimensionality of intermediate spaces.

The main computational bottleneck is evaluating $(Z \otimes K)^T SS^T (Z \otimes K) v$ efficiently without incurring $O(N)$ cost. I can define $G = (Z \otimes K)^T SS^T (Z \otimes K)$ as the $qr \times qr$ matrix and precompute it using sufficient statistics—if I can express $G$ as a sum of $n$ rank-1 terms (where $n \ll N$), then I only need $O(|\Omega| r^2)$ work to compute the necessary statistics and $O(n \cdot q^2 \cdot r^2)$ to assemble $G$ explicitly.

Once $G$ is formed, a direct solve costs $O(q^3 r^3)$ while each PCG iteration requires $O(q^2 r^2)$ per matvec. Alternatively, I can avoid forming $G$ entirely and compute the matvec implicitly by summing the contributions from each of the $n$ Kronecker terms, bringing the cost down to just $O(nqr)$ per iteration—a significant improvement over the explicit approach.

The full matvec for $A$ combines this with the regularization term, giving $O(q^2 r + nqr)$ total. Since $n < q$, the regularization dominates at $O(q^2 r)$. I'm wondering if I can exploit structure in $K$ itself—like sparsity, bandedness, or an eigendecomposition—to reduce that cost further.

For a general dense $K$, the matvec stays $O(q^2 r)$, but if $K$ has special structure like fast multipole or FFT-based kernels, I could potentially drop it to $O(q \log q)$ per column.

Now I'm laying out the PCG algorithm with all the precomputation steps: storing the local matrices $M_i$, the kernel evaluations $\kappa_i$, a Cholesky factorization of $K$, the inverse of the regularized Gram matrix, and the right-hand side vector.

Then in the main iteration, I initialize the residual and search direction, and for each step I compute the matrix-vector product by reshaping the search direction into a matrix, applying the data-fit term through a loop over all $n$ samples, adding the regularization contribution, and vectorizing the result.

Now I'm computing the conjugate gradient updates: the step size, the new solution and residual, applying the preconditioner solve, and the search direction coefficient before updating the search direction itself.

For the preconditioner solve...

Actually, I need to reconsider how $\hat{\Gamma}$ is constructed. It's not directly $Z^T Z$ since $Z$ could be prohibitively large. Instead, it's the sum of the mode-specific Gram matrices, which equals the full Gram matrix $C^T C$ where $C$ contains all the coefficient vectors. So $\hat{\Gamma}$ is an $r \times r$ matrix representing the aggregated information across all observed entries, and the preconditioner combines this with a regularization term and the kernel matrix.

The preconditioner applies via the Kronecker product structure, so inverting it reduces to solving two smaller systems—one with $\hat{\Gamma} + \lambda I_r$ and one with $K$—giving us $O(q^2 r + qr^2)$ complexity with precomputed factorizations. In the fully observed case where there's no missing data, I can verify this is effective by checking how the Hessian decomposes under the Kronecker structure. I'm realizing the Kronecker products don't factor cleanly with that approach, so let me reconsider the preconditioner strategy. Using just the regularization term $\lambda(I_r \otimes K)$ as the preconditioner might be more practical—it's a common choice in iterative methods when the regularization parameter isn't too small.

With this preconditioner, applying the inverse amounts to solving a system with $K^{-1}$, which costs $O(q^2 r)$ operations. It's straightforward but may not give optimal convergence, so I'm thinking about whether I can construct something better by considering what the Gram matrix structure would look like without missing data—that would reveal the natural Kronecker factorization to approximate.

Looking at the system matrix more carefully, I can construct a diagonal preconditioner in the Kronecker sense by averaging the $M_i$ contributions and combining them with the regularization term. This gives me a block structure $I_r \otimes K_{prec}$ where the preconditioner matrix is built from the trace-weighted sum of the kernel outer products plus the regularization.

The key advantage is that inverting this preconditioner becomes efficient—I just need to invert the smaller $q \times q$ matrix $K_{prec}$ once, then apply it costs only $O(q^2 r)$ per iteration. But this approach loses the off-diagonal coupling information from the original $M_i$ blocks. A better strategy might be to use a Kronecker product of averaged terms instead, like combining the sum of all $M_i$ with an average of the kernel outer products, which would better capture the interaction structure while staying computationally tractable. Now I need to think more carefully about when this preconditioner actually approximates the full system well. The matrix $A$ is a sum of Kronecker products from the data plus a regularization term, and if the data were complete with orthogonal factors, I could express it as a product of the mode-$r$ covariance and the mode-$k$ Gram matrix. The key is whether uniform missingness patterns across the spatial dimension would make this approximation hold. Now I'm thinking through the convergence analysis for the preconditioned conjugate gradient method. With the preconditioner $M = (\hat{\Gamma} + \lambda I_r) \otimes K$, the convergence rate depends on the effective condition number $\kappa(M^{-1}A)$, which improves when $M$ approximates $A$ well—ideally approaching identity in the best case with complete, uniformly sampled data.

The total iteration count scales as $O(\sqrt{\kappa(M^{-1}A)} \log(1/\epsilon))$, and when I work through the overall complexity, the dominant terms are $O(|\Omega|r^2 + q^3 + T \cdot q^2 r)$, which crucially avoids any dependence on $N = \prod_k n_k$. Now I need to think about how to compute the right-hand side $b$ by applying the Kronecker product structure to vectorized $B$.

Computing $b = \text{vec}(KB)$ costs $O(q^2 r)$, which is manageable. The matrix $B$ itself likely comes from sufficient statistics in the CP-ALS framework, where each column involves summing over observations weighted by kernel evaluations—an $O(|\Omega| qr)$ operation. Let me double-check my interpretation of the Kronecker product $Z \otimes K$ to make sure I'm handling the structure correctly.

Looking at the full expression, if $K$ is $q \times q$ and $Z$ is $p \times r$, then $(Z \otimes K)^T SS^T (Z \otimes K) + \lambda(I_r \otimes K)$ both yield $rq \times rq$ matrices as expected. The dimension $p$ represents the product of all modes except $k$, which could easily exceed the total number of observations $N$.

The crucial observation is that $SS^T$ is sparse—only $|\Omega|$ entries are non-zero corresponding to observed data points. Rather than forming this massive matrix explicitly, I can exploit the sparsity by grouping terms according to their mode-$k$ index, so the computation scales with the number of observations rather than the full tensor dimension. I'm reorganizing this sum by grouping terms according to the mode-$k$ index $j$, which gives me a Kronecker product structure where each term pairs the aggregated outer products of the $z_i$ vectors with the outer products of the kernel vectors $k_j$. The kernel matrix $K$ has $q$ rows corresponding to the $q$ inducing points, but I need to be careful about what the actual mode-$k$ observations are indexed by.

I'm realizing there's a mismatch here—observations should be at the $n$ data locations, not at the $q$ inducing points. This suggests the formulation implicitly uses a Nyström approximation where observations at the $n$ mode-$k$ locations get mapped to the $q$ inducing points through a cross-kernel matrix, so the effective kernel in the equation is really the $q \times q$ inducing point kernel with an implicit design matrix that handles the mapping from data points.

So $Z$ is actually a transformed Khatri-Rao product that incorporates this cross-kernel mapping, giving it $q^{K-1}$ rows instead of the full $\prod n_m$ rows. With $K$ modes and $q$ inducing points per mode, the full inducing grid has $q^K$ points, which can still explode—like $q = 100$ and $K = 3$ giving a million points.

Now I'm realizing there's a constraint I missed: $n < q$, so the full data grid $n^K$ is actually smaller than $q^K$. This is counterintuitive to what I was thinking about avoiding large $N$. Let me reconsider what the problem is actually trying to optimize for. This notation and structure feel like they're from a specific paper on Gaussian process tensor decomposition or functional tensor methods, possibly something like Gardner et al.'s work on scalable log determinants or a Bayesian tensor approach.

The equation with $(Z \otimes K)^T SS^T (Z \otimes K) + \lambda(I_r \otimes K)$ and the constraint that $n, r < q \ll N$ while avoiding $O(N)$ computations suggests this is about inducing point methods for tensor GPs, where each tensor entry is modeled through a Gaussian process.

In this framework, each mode $k$ has its own set of inducing points $\mathbf{z}^{(k)}$ with $q$ points, and the variational parameters $\mathbf{u}_j^{(k)}$ represent the function values at those inducing locations for each rank component $j$.

Now I'm applying the inducing point approximation to evaluate each factor at any test point $x$, using a low-rank representation that projects through the inducing points. I can reparameterize the variational parameters in terms of weight vectors $\mathbf{w}_j^{(k)}$ to simplify the computation, which gives me a cleaner form for evaluating the factors across all observation points in each mode.

For the regularization, I'm using the RKHS norm of the function, which under this parameterization becomes a quadratic form in the weights. Summing across all components in a given mode, the total regularization penalty is expressed as a sum of these quadratic forms.

Now for the data fit term, I'm looking at how predictions are made at each observation point as a sum over components, where each component is a product of mode-specific functions evaluated at the corresponding coordinates. When updating a particular mode while holding others fixed, the prediction simplifies to a weighted sum where the weights depend on the other modes and the kernel evaluations for the current mode.

But I'm noticing an inconsistency in the notation—there's a $K$ appearing in both the $Z \otimes K$ term and the $I_r \otimes K$ term, and I need to clarify whether these refer to the same matrix. If $K = K_{zz}^{(k)}$ is the $q \times q$ inducing point kernel matrix, then what exactly is the $K$ in the Kronecker product with $Z$?

Let me step back and work through the prediction formula more carefully. The prediction at observation $\omega$ should follow from the parameterization, where I'm computing a weighted sum using the cross-kernel relationships. Rather than getting bogged down in the notation without the original paper in front of me, I should just lay out a clean derivation of the answer.

Looking at the core equation again, I can reframe it as a linear system $\mathcal{A} \text{vec}(W) = \mathbf{b}$ where the left side involves the Kronecker product of $Z$ and $K$ with the data matrix $S$. I'm wondering if $Z$ and $K$ might actually be small matrices while $S$ introduces the large dimension—that would change how I think about the computational complexity and what kind of preconditioner would be effective. So if $SS^T$ is $pq \times pq$ and $pq \leq q^2$, that's already tractable. The constraint about avoiding $O(N)$ computations suggests $N$ is the large dimension, so if $pq \ll N$, forming $SS^T$ directly might be acceptable. But if $S$ is implicitly defined or sparse, computing $SS^T$ could still be expensive, which means I probably need to work with the product $(Z \otimes K)^T S$ directly without materializing $SS^T$.

Let me reconsider the dimensions: if $S$ is $N \times pq$, then $SS^T$ is $pq \times pq$, and $(Z \otimes K)^T SS^T (Z \otimes K)$ gives an $rq \times rq$ result. The challenge is that forming $SS^T$ explicitly requires $O(N)$ work, so I need a way to compute the final product while avoiding that intermediate step.

The key insight is that $S$ is extremely sparse—each column corresponds to a single observation, so there's only one nonzero per column. This means $SS^T$ is also sparse, and I can compute $(Z \otimes K)^T SS^T (Z \otimes K)$ by iterating only over the observed entries rather than materializing the full matrix. So each row of the Kronecker product corresponds to a pair of indices, and when I expand the matrix product, I get a sum over observations where each term factors into the outer product of the latent vectors times the outer product of the mode-$k$ rows from $K$.

Grouping by the mode-$k$ index, I can rewrite this as a sum over the $q$ inducing points, where each term combines all observations that map to that inducing point. But this raises a question—the index $j$ now ranges over inducing points rather than actual observations, which only makes sense if the inducing points coincide with the observation points for mode $k$.

The problem states $n < q$, meaning there are more inducing points than observations, so that interpretation doesn't work. I'm wondering if $K$ is being used to denote different matrices in different contexts—perhaps $K_{nq}$ (the cross-kernel between observations and inducing points) in one place and $K_{qq}$ (the inducing kernel matrix) in another, even though the notation uses the same symbol. Let me go back and parse the problem statement more carefully to see which kernel matrices are actually involved. I'm realizing the key insight is that if we can decompose the matrix-vector product into a sum of Kronecker products with only $n$ terms instead of $N$, we avoid the expensive full computation. The precomputation cost stays manageable as long as the observed entries are sparse relative to the full matrix size. Now I should step back and address what the question is actually asking about using an iterative preconditioned conjugate gradient solver. and $K$ is $q \times q$, then $Z \otimes K$ becomes $nq \times rq$, while $SS^T$ is $nq \times nq$. I'm wondering if $N$ represents the total tensor entries and whether $S$ is a sparse selection matrix of size $nq \times nq$ or $N_{obs} \times nq$, which would explain why computing $SS^T$ or matrix-vector products directly could be expensive without exploiting sparsity.

But I'm realizing the real issue: for a $K$-way tensor, the Khatri-Rao product of factors from all modes except $k$ has $\prod_{m \neq k} n_m$ rows, which for a 3-way tensor with equal dimensions $n$ gives $n^2$ rows. This means $Z \otimes K$ actually has $n^2 q$ rows, and this grows exponentially with the tensor order, which is where the computational burden really comes from. I'm getting caught up in the dimensional analysis here—the key point is that the intermediate matrix could scale with $N$ depending on how $q$ relates to the mode sizes. Rather than continue down this rabbit hole, let me focus on the actual solution: decomposing the Gram matrix through the Kronecker structure to avoid materializing the full matrix.

The crucial insight is that each matrix-vector product needed for conjugate gradient can be computed efficiently by exploiting the Kronecker product structure, taking $O(nqr)$ time per iteration without ever forming the large intermediate matrices explicitly. Now I'll lay out the complete setup with the system definition and the key matrices involved.

The matrix $A$ is symmetric positive definite when the kernel $K$ is positive definite and the regularization parameter $\lambda$ is positive, which guarantees convergence of the conjugate gradient method. The main computational trick is decomposing the data-fit term as a sum of Kronecker products indexed by the unique mode-$k$ observations, allowing each matvec to be computed efficiently by processing these smaller components separately. Now I'm laying out the precomputation steps: first aggregating the mode-specific matrices, computing the kernel vectors, factorizing the kernel matrix, and then combining everything to set up for the final factorization step.

For the matrix-vector product, I'm implementing an efficient algorithm that applies the operator to a reshaped matrix by computing scaled kernel contributions and aggregating them with the regularized kernel term.

The computational cost breaks down to $O(q^2r + nqr)$, which simplifies to $O(q^2r)$ since the loop only iterates $n$ times rather than $N$, keeping all intermediate matrices bounded by $q \times r$ dimensions.

Now I'm considering a preconditioner using a Kronecker product approximation that combines the regularized Gram matrix with the kernel matrix.

</details>

---

## Response


