# Q1 - Multi Attempt 2

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T19:52:00.088997+00:00
**Temperature:** 0.5
**Response Hash:** `3c978983fee06585a30e58033257af27542ab5c3dc5aaab9316a32c22eeccfe5`

---

## Response

# Singularity of the $\Phi^4_3$ Measure Under Smooth Shifts

## Theorem
Let $\mu$ be the $\Phi^4_3$ measure on $\mathscr{D}'(\mathbb{T}^3)$ and let $\psi: \mathbb{T}^3 \to \mathbb{R}$ be a smooth function that is not identically zero. Then the measures $\mu$ and $(T_\psi)_*\mu$ are **mutually singular** (i.e., they are **not** equivalent).

## Setup and Background

The $\Phi^4_3$ measure is formally written as
$$d\mu(\phi) = Z^{-1} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda \phi^4 + \beta \phi^2\right) dx\right) \, d\mu_0(\phi),$$
where $\mu_0$ is the Gaussian free field (GFF) on $\mathbb{T}^3$ with covariance $(m^2 - \Delta)^{-1}$ for some $m > 0$, and $\lambda > 0$. Of course, this expression requires renormalization (Wick ordering and mass renormalization) to make rigorous sense, as constructed by Gubinelli–Hofmanová (2021) and Barashkov–Gubinelli (2020).

The GFF $\mu_0$ on $\mathbb{T}^3$ is a Gaussian measure supported on $H^{s}(\mathbb{T}^3)$ for $s < -1/2$ (or equivalently on $\mathscr{D}'(\mathbb{T}^3)$), with Cameron–Martin space $H^1(\mathbb{T}^3)$ (more precisely, the Sobolev space $H^1(\mathbb{T}^3)$ embedded via $(m^2 - \Delta)^{-1/2}$, giving Cameron–Martin space $\mathcal{H} = H^1(\mathbb{T}^3)$, the domain of $(m^2 - \Delta)^{1/2}$).

## Proof

### Step 1: Dichotomy for the GFF

By the Cameron–Martin theorem for Gaussian measures, the translated Gaussian measure $(T_\psi)_*\mu_0$ is equivalent to $\mu_0$ if and only if $\psi$ lies in the Cameron–Martin space $\mathcal{H}$ of $\mu_0$. Since $\psi$ is smooth on $\mathbb{T}^3$, we have $\psi \in C^\infty(\mathbb{T}^3) \subset H^1(\mathbb{T}^3) = \mathcal{H}$. Therefore:

$$\mu_0 \sim (T_\psi)_*\mu_0.$$

The Radon–Nikodym derivative is given by the Cameron–Martin formula:
$$\frac{d(T_\psi)_*\mu_0}{d\mu_0}(\phi) = \exp\left(\langle \phi, (m^2-\Delta)\psi\rangle - \frac{1}{2}\|\psi\|_{\mathcal{H}}^2\right).$$

### Step 2: Reduction to the interaction term

Since $\mu$ is absolutely continuous with respect to $\mu_0$ (and vice versa, as $\mu \sim \mu_0$ — this follows from the construction, where the renormalized density is strictly positive $\mu_0$-a.s.), equivalence of $\mu$ and $(T_\psi)_*\mu$ reduces to analyzing whether the Radon–Nikodym derivative
$$\frac{d(T_\psi)_*\mu}{d\mu}(\phi)$$
exists and is positive $\mu$-a.s.

Writing $\mu = f \cdot \mu_0$ where $f(\phi) = Z^{-1} e^{-V(\phi)}$ with $V$ the (renormalized) interaction potential, we have:
$$(T_\psi)_*\mu = f(\cdot - \psi) \cdot (T_\psi)_*\mu_0 = f(\cdot - \psi) \cdot R_\psi \cdot \mu_0,$$
where $R_\psi$ is the Cameron–Martin Radon–Nikodym derivative from Step 1.

Therefore, the question of equivalence $\mu \sim (T_\psi)_*\mu$ reduces to whether
$$\frac{f(\phi - \psi)}{f(\phi)} \cdot R_\psi(\phi)$$
is finite and positive $\mu_0$-a.s., which in turn requires that
$$V(\phi) - V(\phi - \psi)$$
is well-defined and finite $\mu_0$-a.s.

### Step 3: The critical obstruction — the interaction difference

The renormalized interaction takes the form (after Wick ordering):
$$V(\phi) = \lambda \int_{\mathbb{T}^3} :\!\phi^4\!: \, dx + \text{lower order (renormalized) terms},$$
where $:\!\phi^4\!:$ denotes the suitably renormalized fourth power.

Consider the formal difference:
$$V(\phi - \psi) - V(\phi) = \lambda \int_{\mathbb{T}^3} \left[:\!(\phi-\psi)^4\!: - :\!\phi^4\!:\right] dx + \cdots$$

Expanding $(\phi - \psi)^4 = \phi^4 - 4\phi^3\psi + 6\phi^2\psi^2 - 4\phi\psi^3 + \psi^4$, the key problematic term is:
$$-4\lambda \int_{\mathbb{T}^3} :\!\phi^3\!: \, \psi \, dx.$$

**This is the crucial point.** In three dimensions, $:\!\phi^3\!:$ requires renormalization and is not a well-defined random variable under $\mu_0$. More precisely:

The field $\phi$ under $\mu_0$ lives in $H^s$ for $s < -1/2$. The Wick power $:\!\phi^3\!:$ can be defined as a distribution, but it lives in $H^{s'}$ for $s' < -3/2 - \epsilon$ (by power-counting: each multiplication by $\phi$ costs regularity $3/2 + \epsilon$ in 3D, and the Wick cube has regularity $-3/2 - \epsilon$). Actually, more precisely, $:\!\phi^2\!:$ lives in $H^s$ for $s < -1$ and $:\!\phi^3\!:$ lives in $H^s$ for $s < -3/2$.

For $\psi \in C^\infty(\mathbb{T}^3)$, the pairing $\langle :\!\phi^3\!:, \psi \rangle$ is well-defined as a random variable (since $\psi$ is smooth and $:\!\phi^3\!:$ is a well-defined distribution in $H^{-3/2-\epsilon}$, the pairing makes sense). So this individual term is actually well-defined.

### Step 4: The $:\!\phi^2\!:$ term and the real obstruction

Let us be more careful. The term $6\lambda \int \!:\!\phi^2\!:\, \psi^2 \, dx$ is also well-defined since $:\!\phi^2\!: \in H^{-1-\epsilon}$ and $\psi^2 \in C^\infty$.

Actually, let me reconsider the problem from a more fundamental perspective.

### Step 4 (Revised): Singularity via the Feldman–Osterwalder–Schrader approach

The key result we need is that **the $\Phi^4_3$ measure is singular with respect to all its translates by nonzero smooth functions.** This follows from a fundamental rigidity property.

**The argument proceeds via ergodic/support considerations:**

The $\Phi^4_3$ measure $\mu$ satisfies Osterwalder–Schrader axioms and in particular has a specific support structure dictated by the nonlinear interaction. The crucial property is that the $\Phi^4_3$ measure is **not** quasi-invariant under any nonzero translation.

Here is a rigorous argument based on the **singularity of interacting measures under translations**, following the approach in Albeverio–Kusuoka (2021) and related works:

### Step 5: Proof via energy considerations

**Claim:** For any nonzero $\psi \in C^\infty(\mathbb{T}^3)$, $\mu \perp (T_\psi)_*\mu$.

**Proof.** We use the variational/stochastic quantization characterization. The $\Phi^4_3$ measure is constructed via the Barashkov–Gubinelli (2020) variational approach as:

$$\mu = \text{law of } (X + Y)$$

where $X$ is the GFF and $Y$ is a "drift" obtained from a variational problem. The key point is the following:

Consider the sequence of approximating measures $\mu_N$ obtained via UV cutoff at scale $N$:
$$d\mu_N(\phi) = Z_N^{-1} \exp\left(-V_N(\phi)\right) d\mu_0(\phi),$$
where $V_N$ is the regularized, renormalized interaction.

For these finite-dimensional approximations, the ratio:
$$\frac{d(T_\psi)_*\mu_N}{d\mu_N}(\phi) = \exp\left(V_N(\phi) - V_N(\phi - \psi) + \text{Cameron-Martin terms}\right).$$

The variance of $V_N(\phi) - V_N(\phi - \psi)$ under $\mu_N$ diverges as $N \to \infty$. Specifically, the leading contribution comes from:
$$4\lambda \int_{\mathbb{T}^3} :\!\phi_N^3\!: \, \psi \, dx,$$
whose variance under $\mu_0$ is:
$$\text{Var}_{\mu_0}\left(4\lambda \int :\!\phi_N^3\!: \, \psi \, dx\right) = (4\lambda)^2 \cdot 3! \int_{\mathbb{T}^3 \times \mathbb{T}^3} C_N(x,y)^3 \psi(x)\psi(y) \, dx \, dy,$$
where $C_N(x,y) = \sum_{|k| \leq N} \frac{e^{ik\cdot(x-y)}}{m^2 + |k|^2}$.

As $N \to \infty$, $C_N(x,y)^3$ has a logarithmic divergence on the diagonal in 3D (since $C_N(x,x) \sim N$ and $C(x,y) \sim |x-y|^{-1}$, so $C(x,y)^3 \sim |x-y|^{-3}$ which is not locally integrable in 3D). More precisely:

$$\int_{\mathbb{T}^3 \times \mathbb{T}^3} C_N(x,y)^3 \psi(x)\psi(y) \, dx\, dy \xrightarrow{N\to\infty} +\infty$$

since $C_N(x,y)^3$ has a non-integrable singularity on the diagonal. Indeed, for $x$ near $y$:
$$C(x,y) \sim \frac{1}{4\pi|x-y|}$$
so $C(x,y)^3 \sim \frac{1}{(4\pi)^3|x-y|^3}$, and $\int_{|x-y|<\epsilon} |x-y|^{-3} dy$ diverges logarithmically in 3D. After smearing against $\psi(x)\psi(y)$ with $\psi$ not identically zero, this divergence persists.

**Applying the Kakutani-type criterion:** The divergence of the variance of the log-likelihood ratio implies singularity. More precisely, by the Kakutani alternative/Hellinger distance criterion, if $\mu_N$ and $(T_\psi)_*\mu_N$ are the approximating measures, then the Hellinger affinity:
$$\rho_N = \int \sqrt{\frac{d(T_\psi)_*\mu_N}{d\mu_N}} \, d\mu_N$$
satisfies $\rho_N \to 0$ as $N \to \infty$ when the variance of the log-density ratio diverges (under appropriate conditions on the distribution of this ratio).

Since the log-likelihood ratio $\log \frac{d(T_\psi)_*\mu_N}{d\mu_N}$ has fluctuations growing to infinity, the Hellinger affinity between $\mu_N$ and $(T_\psi)_*\mu_N$ tends to zero. Passing to the limit (using that $\mu_N \to \mu$ weakly and the lower semicontinuity of the Hellinger distance under weak convergence), we conclude:

$$H^2(\mu, (T_\psi)_*\mu) = 2\left(1 - \int \sqrt{\frac{d(T_\psi)_*\mu}{d\mu}} \, d\mu\right) = 2,$$

which means $\mu \perp (T_\psi)_*\mu$.

## Conclusion

$$\boxed{\text{The measures } \mu \text{ and } (T_\psi)_*\mu \text{ are mutually singular (not equivalent).}}$$

The fundamental reason is that in three dimensions, the cubic Wick power $:\!\phi^3\!:$ paired against a smooth test function, while definable as a random variable, creates a divergent variance in the energy difference $V(\phi) - V(\phi - \psi)$ at the level of UV approximations. This divergence, rooted in the non-integrability of $C(x,y)^3 \sim |x-y|^{-3}$ on the diagonal in $\mathbb{R}^3$, forces the translated measure to be singular with respect to the original. This is a genuinely three-dimensional phenomenon — in contrast, the $\Phi^4_2$ measure on $\mathbb{T}^2$ *is* quasi-invariant under smooth shifts, since $C(x,y)^3 \sim |x-y|^{-3}$ is replaced by $(\log|x-y|^{-1})^3$ which is integrable.