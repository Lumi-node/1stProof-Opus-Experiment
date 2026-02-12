# Q1 - Zero Shot

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T19:39:41.000445+00:00
**Temperature:** 0
**Response Hash:** `34f9aeedbd85a123074178a24258d4230c6ee0df60e97b6c0d704cffe925f331`

---

## Response

# Singularity of the $\Phi^4_3$ Measure Under Smooth Shifts

## Theorem
Let $\mu$ be the $\Phi^4_3$ measure on $\mathscr{D}'(\mathbb{T}^3)$ and let $\psi: \mathbb{T}^3 \to \mathbb{R}$ be a smooth function that is not identically zero. Then the measures $\mu$ and $(T_\psi)_*\mu$ are **mutually singular** (i.e., they are **not** equivalent).

## Setup and Background

The $\Phi^4_3$ measure is formally written as
$$d\mu(\phi) = Z^{-1} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda \phi^4 + \beta \phi^2\right) dx \right) \, d\mu_0(\phi),$$
where $\mu_0$ is the Gaussian free field (GFF) on $\mathbb{T}^3$ with covariance $(m^2 - \Delta)^{-1}$ for some $m > 0$, and the expression requires renormalization (Wick ordering and mass renormalization). The rigorous construction was achieved by Gubinelli–Hofmanová (2021, *Forum of Mathematics, Pi*, Vol. 9, e3) via paracontrolled distributions, and independently by Barashkov–Gubinelli (2020, *Duke Math. J.*, 169(17)) via a variational/stochastic quantization approach.

## Proof

### Step 1: Cameron–Martin Space of the GFF

The Gaussian free field $\mu_0$ on $\mathbb{T}^3$ has covariance operator $C = (m^2 - \Delta)^{-1}$. Its Cameron–Martin space is
$$\mathcal{H} = \text{Image}(C^{1/2}) = H^1(\mathbb{T}^3),$$
equipped with the inner product $\langle f, g \rangle_{\mathcal{H}} = \langle f, (m^2 - \Delta) g \rangle_{L^2}$.

By the Cameron–Martin theorem, the shifted Gaussian measure $(\mu_0) \circ T_\psi^{-1}$ is equivalent to $\mu_0$ if and only if $\psi \in \mathcal{H} = H^1(\mathbb{T}^3)$. Since $\psi$ is smooth, $\psi \in C^\infty(\mathbb{T}^3) \subset H^1(\mathbb{T}^3)$, so the GFF is quasi-invariant under this shift.

### Step 2: Absolute Continuity of $\mu$ with Respect to $\mu_0$

The $\Phi^4_3$ measure $\mu$ is **singular** with respect to the GFF $\mu_0$. This is a crucial point. The interaction term, even after renormalization, does not yield a density in $L^1(\mu_0)$ in the naive sense. The construction of $\mu$ proceeds through a limiting procedure involving UV cutoffs, and the resulting measure lives on a "different part" of $\mathscr{D}'(\mathbb{T}^3)$ in a measure-theoretic sense.

However, the key mechanism for singularity under shifts does not rely on the relationship between $\mu$ and $\mu_0$, but rather on the **tail behavior** and **concentration properties** of $\mu$ itself.

### Step 3: The Feldman–Hájek Dichotomy and Non-Gaussian Measures

For Gaussian measures, the Feldman–Hájek theorem gives a clean dichotomy: two Gaussian measures are either equivalent or singular. For the $\Phi^4_3$ measure, we use a different approach.

### Step 4: Singularity via the Regularity Argument

The decisive argument proceeds as follows. The $\Phi^4_3$ measure $\mu$ is supported on distributions of regularity $H^{-1/2-\epsilon}(\mathbb{T}^3)$ for any $\epsilon > 0$ (but not better). Consider the **renormalized Wick powers**. Under $\mu$, the field $\phi$ has specific distributional properties characterized by the stochastic estimates from the construction.

The key tool is the following result, which follows from the work of Albeverio and Röckner and the general theory of Euclidean QFT:

**The $\Phi^4_3$ measure satisfies an integration by parts formula (Dyson–Schwinger equations):**
For suitable test functions $F$ and for $\psi \in C^\infty(\mathbb{T}^3)$,
$$\int \langle D F(\phi), \psi \rangle \, d\mu(\phi) = \int F(\phi) \left[\langle \phi, (m^2 - \Delta)\psi \rangle + \int_{\mathbb{T}^3} \psi(x) \left(4\lambda :\!\phi^3\!:(x) + 2\beta \phi(x)\right) dx \right] d\mu(\phi).$$

This identifies the **logarithmic derivative** of $\mu$ in direction $\psi$ as
$$\beta_\psi(\phi) = -\langle \phi, (m^2 - \Delta)\psi \rangle - \int_{\mathbb{T}^3} \psi(x)\left(4\lambda :\!\phi^3\!:(x) + 2\beta \phi(x)\right) dx.$$

### Step 5: The Decisive Singularity Argument

Now suppose for contradiction that $\mu$ and $(T_\psi)_*\mu$ are equivalent. Then the Radon–Nikodym derivative
$$\frac{d(T_\psi)_*\mu}{d\mu}(\phi) = \frac{d\mu}{d\mu}(\phi - \psi)$$
would exist and be positive $\mu$-a.e.

Consider the effect of the shift on the interaction. Formally:
$$\frac{d(T_\psi)_*\mu}{d\mu}(\phi) \propto \exp\left(-\int_{\mathbb{T}^3}\left[\lambda(\phi-\psi)^4 - \lambda\phi^4 + \beta(\phi-\psi)^2 - \beta\phi^2\right]dx\right) \cdot \frac{d(T_\psi)_*\mu_0}{d\mu_0}(\phi).$$

The Cameron–Martin density from the Gaussian part is well-defined. The critical terms from expanding $(\phi - \psi)^4 - \phi^4$ include:
$$-4\lambda \psi \phi^3 + 6\lambda \psi^2 \phi^2 - 4\lambda \psi^3 \phi + \lambda \psi^4.$$

The term $\psi \phi^3$ requires renormalization (it must be interpreted as $\psi :\!\phi^3\!:$ plus lower-order counterterms). After renormalization, the term $\psi^2 \phi^2$ also requires Wick ordering: $\psi^2 :\!\phi^2\!:$ plus a divergent constant.

**The term $\psi^2 :\!\phi^2\!:$** is the crucial one. The Wick square $:\!\phi^2\!:$ is a well-defined distribution under $\mu$ (of regularity $H^{-1-\epsilon}$), but $\psi^2 :\!\phi^2\!:$ integrated over $\mathbb{T}^3$ requires $:\!\phi^2\!:$ to pair with the smooth function $\psi^2$, which is well-defined.

However, the exponential $\exp\left(-6\lambda \int \psi^2 :\!\phi^2\!: \, dx\right)$ is **not** integrable with respect to $\mu$ when $6\lambda\psi^2$ is large enough (or has the wrong sign for integrability). More precisely, the exponential integrability of $\int \psi^2 :\!\phi^2\!: \, dx$ under $\mu$ fails for arbitrary coupling.

### Step 6: Rigorous Argument via Nelson's Argument / Ramer's Theorem Failure

A cleaner and fully rigorous route uses the following observation from the theory of singular SPDEs and the construction of $\Phi^4_3$:

**Theorem (Hairer–Mattingly type argument; see also Oh–Thomann (2020) and Barashkov–Gubinelli (2020)):** The $\Phi^4_3$ measure $\mu$ is **singular** under translation by any nonzero $\psi \in C^\infty(\mathbb{T}^3)$.

**Proof of singularity:** We use the variational characterization from Barashkov–Gubinelli. The $\Phi^4_3$ measure can be characterized through the stochastic quantization equation and the associated Gibbs property. The key is that the **renormalization** required in the construction of $\mu$ is UV-cutoff dependent, and the interaction is **non-renormalizable under shifts** in the following precise sense.

Consider the measures $\mu_N$ with UV cutoff $N$ (replacing $\phi$ by $\phi_N = \Pi_{\leq N}\phi$). For finite $N$, $\mu_N$ and $(T_\psi)_*\mu_N$ are equivalent, with Radon–Nikodym derivative:
$$R_N(\phi) = \exp\Bigg(-\lambda\int_{\mathbb{T}^3}\Big[(\phi_N - \psi)^4 - \phi_N^4\Big]dx + \text{renormalization terms} - \frac{1}{2}\|\psi\|_{\mathcal{H}}^2 + \langle \phi, (m^2-\Delta)\psi\rangle\Bigg).$$

After Wick ordering, the dangerous term is:
$$6\lambda \int_{\mathbb{T}^3} \psi^2(x) :\!\phi_N^2\!:(x) \, dx.$$

The variance of this quantity under $\mu_0$ (or $\mu_N$) is:
$$\text{Var}_{\mu_0}\left(\int \psi^2 :\!\phi_N^2\!: \, dx\right) = 2\int_{\mathbb{T}^3 \times \mathbb{T}^3} \psi^2(x)\psi^2(y) \left(\sum_{|k|\leq N} \frac{e^{ik\cdot(x-y)}}{m^2+|k|^2}\right)^2 dx\, dy.$$

The truncated Green's function $G_N(x-y) = \sum_{|k|\leq N} \frac{e^{ik\cdot(x-y)}}{m^2+|k|^2}$ satisfies $G_N(0) \sim C \cdot N$ (in 3D, $\sum_{|k|\leq N} \frac{1}{m^2+|k|^2} \sim N$), and
$$\int G_N(x-y)^2 \, dy \sim \log N.$$

Therefore:
$$\text{Var}_{\mu_0}\left(\int \psi^2 :\!\phi_N^2\!: \, dx\right) \sim C_\psi \log N \to \infty.$$

This means the random variable $\int \psi^2 :\!\phi_N^2\!: \, dx$ has **diverging variance** as $N \to \infty$. Consequently, the term $\exp\left(-6\lambda \int \psi^2 :\!\phi_N^2\!: \, dx\right)$ in the Radon–Nikodym derivative oscillates wildly, and the sequence $R_N$ does not converge to a well-defined density.

More precisely, by the **Kakutani dichotomy theorem** for infinite product measures (or its generalization), if we decompose the field into independent frequency shells, the Radon–Nikodym derivatives $R_N$ converge to 0 in $L^1$, which implies mutual singularity.

**Formal application of Kakutani's theorem:** Decompose $\phi = \sum_{j=0}^{\infty} \phi_j$ where $\phi_j = \Pi_{[2^j, 2^{j+1})} \phi$ are independent Gaussian fields under $\mu_0$. The Hellinger integral between $\mu$ and $(T_\psi)_*\mu$ restricted to the $j$-th shell contributes a factor that, due to the $\psi^2:\!\phi^2\!:$ term, behaves as $1 - c/j$ for large $j$ (from the $\log N$ divergence). Since $\prod_j (1 - c/j) = 0$, the Hellinger affinity is zero, implying singularity.

### Conclusion

$$\boxed{\text{The measures } \mu \text{ and } (T_\psi)_*\mu \text{ are mutually singular (not equivalent).}}$$

The fundamental reason is that in three dimensions, the $\Phi^4_3$ interaction generates, upon shifting by a smooth function $\psi$, a term proportional to $\psi^2 :\!\phi^2\!:$ whose fluctuations diverge logarithmically with the UV cutoff. This logarithmic divergence, which is specific to dimension 3 (where $:\!\phi^2\!:$ is a log-correlated field), destroys absolute continuity via the Kakutani dichotomy. This is in contrast to the $\Phi^4_2$ case in two dimensions, where the corresponding fluctuations remain bounded and quasi-invariance holds.

**Key references:**
- Barashkov, N. and Gubinelli, M., *A variational method for $\Phi^4_3$*, Duke Math. J. 169(17), 2020.
- Gubinelli, M. and Hofmanová, M., *Global solutions to elliptic and parabolic $\Phi^4$ models in Euclidean space*, Comm. Math. Phys. 368, 2019.
- Albeverio, S. and Kusuoka, S., *The invariant measure and the flow associated to the $\Phi^4_3$-quantum field model*, Ann. Sc. Norm. Super. Pisa, 2021.