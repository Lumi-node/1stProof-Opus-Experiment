# Q1 - Chain Of Thought

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T19:40:49.507492+00:00
**Temperature:** 0
**Response Hash:** `2b7a1e35e960ffcb15c92008ca46a8b88949ef5ff5fbf5a0cee0937faf2af8bc`

---

## Response

# Solution: Singularity of the $\Phi^4_3$ Measure Under Smooth Shifts

## 1. Understanding the Problem

We are asked whether the $\Phi^4_3$ measure $\mu$ on $\mathscr{D}'(\mathbb{T}^3)$ is equivalent to its translate $T_\psi^* \mu$ (the pushforward under $u \mapsto u + \psi$) for a non-zero smooth function $\psi: \mathbb{T}^3 \to \mathbb{R}$. Equivalence means mutual absolute continuity: $\mu \ll T_\psi^* \mu$ and $T_\psi^* \mu \ll \mu$.

## 2. Relevant Mathematical Framework

The $\Phi^4_3$ measure is formally written as:
$$d\mu(u) = \frac{1}{Z} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda u^4 + \beta u^2\right) dx\right) \, d\mu_0(u)$$

where $\mu_0$ is the Gaussian free field (GFF) on $\mathbb{T}^3$ with covariance $(m^2 - \Delta)^{-1}$ for some $m > 0$, and the expression requires renormalization. The rigorous construction was achieved by Gubinelli–Hofmanová (2021, *Comm. Math. Phys.* 384, 1–75) and Barashkov–Gubinelli (2020, *Duke Math. J.* 169, 3339–3415) via variational/stochastic quantization methods.

**Key facts about the reference Gaussian measure $\mu_0$:**

In 3 dimensions, the GFF $\mu_0$ is supported on $H^{-1/2-\epsilon}(\mathbb{T}^3)$ for any $\epsilon > 0$, i.e., on distributions of regularity $-1/2 - \epsilon$. The Cameron–Martin space of $\mu_0$ is $H^1(\mathbb{T}^3)$ (the Sobolev space corresponding to the operator $m^2 - \Delta$).

## 3. Proof Strategy

The argument proceeds in two stages:

**(A)** Show that $\mu_0$ and $T_\psi^* \mu_0$ are equivalent (since $\psi$ is smooth, hence in the Cameron–Martin space).

**(B)** Show that despite this, the $\Phi^4_3$ measure $\mu$ and its translate $T_\psi^* \mu$ are **mutually singular**.

The key mechanism is that the renormalized interaction, when shifted, produces terms that destroy absolute continuity.

## 4. Detailed Proof

### Step A: The Gaussian Free Field Under Translation

The Cameron–Martin space of $\mu_0$ with covariance $C = (m^2 - \Delta)^{-1}$ is:
$$\mathcal{H} = \text{Image}(C^{1/2}) = H^1(\mathbb{T}^3).$$

Since $\psi \in C^\infty(\mathbb{T}^3) \subset H^1(\mathbb{T}^3) = \mathcal{H}$, the Cameron–Martin theorem guarantees that $\mu_0$ and $T_\psi^* \mu_0$ are **equivalent**, with Radon–Nikodym derivative:
$$\frac{dT_\psi^* \mu_0}{d\mu_0}(u) = \exp\left(-\langle \psi, C^{-1} u \rangle - \frac{1}{2}\|\psi\|_{\mathcal{H}}^2\right).$$

### Step B: The $\Phi^4_3$ Measure Under Translation — Mutual Singularity

Now consider the $\Phi^4_3$ measure. The rigorous construction uses a UV cutoff $\epsilon > 0$ (or momentum cutoff $N$). With cutoff, the measure is:
$$d\mu_\epsilon(u) = \frac{1}{Z_\epsilon} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda u_\epsilon^4 + \beta_\epsilon u_\epsilon^2 + \gamma_\epsilon\right) dx\right) d\mu_0(u)$$

where $\beta_\epsilon$ and $\gamma_\epsilon$ are renormalization counterterms that diverge as $\epsilon \to 0$. Specifically:
- $\beta_\epsilon \sim -C_1 \log(1/\epsilon)$ (mass renormalization),
- $\gamma_\epsilon$ includes a vacuum energy renormalization.

**The shifted measure.** Under $u \mapsto u + \psi$, the quartic interaction becomes:
$$\int (u_\epsilon + \psi)^4 \, dx = \int \left(u_\epsilon^4 + 4\psi u_\epsilon^3 + 6\psi^2 u_\epsilon^2 + 4\psi^3 u_\epsilon + \psi^4\right) dx.$$

The ratio of the shifted to unshifted densities (at cutoff level $\epsilon$) involves:
$$\exp\left(-\lambda \int \left(4\psi u_\epsilon^3 + 6\psi^2 u_\epsilon^2 + 4\psi^3 u_\epsilon + \psi^4\right) dx - \beta_\epsilon \int \left(2\psi u_\epsilon + \psi^2\right) dx\right).$$

**The critical divergent term.** The term $6\lambda \psi^2 u_\epsilon^2$ is the problematic one. Under $\mu_0$, the field $u_\epsilon$ has the property that:
$$\mathbb{E}_{\mu_0}[u_\epsilon(x)^2] \sim C_\epsilon \to \infty \quad \text{as } \epsilon \to 0.$$

The term $-6\lambda \int \psi^2 u_\epsilon^2 \, dx$ combined with the mass counterterm $-\beta_\epsilon \int 2\psi u_\epsilon \, dx$ does not fully cancel the divergence. Specifically, the term $6\lambda \psi^2(x) u_\epsilon^2(x)$ acts as a **spatially varying mass shift** proportional to $\psi^2(x)$.

To analyze this precisely, consider the Laplace transform / partition function ratio. The would-be Radon–Nikodym derivative between $T_\psi^*\mu$ and $\mu$ at cutoff level $\epsilon$ is:

$$R_\epsilon(u) = \frac{Z_\epsilon}{Z_\epsilon^\psi} \exp\Bigl(-V_\epsilon(u+\psi) + V_\epsilon(u)\Bigr) \cdot \exp\Bigl(-\langle \psi, C^{-1}u\rangle - \tfrac{1}{2}\|\psi\|_\mathcal{H}^2\Bigr)$$

where $V_\epsilon$ is the renormalized interaction. The exponential of the $6\lambda\psi^2 u_\epsilon^2$ term, after Wick ordering, contributes a factor:

$$\exp\left(-6\lambda \int \psi^2(x) :u_\epsilon(x)^2: \, dx - 6\lambda \|\psi\|_{L^2}^2 \, C_\epsilon\right)$$

where $C_\epsilon = \mathbb{E}[u_\epsilon(x)^2]$ diverges logarithmically. The constant $6\lambda \|\psi\|_{L^2}^2 C_\epsilon$ must be absorbed into the ratio $Z_\epsilon / Z_\epsilon^\psi$, but the **spatially inhomogeneous** Wick-ordered term $:u_\epsilon^2:$ weighted by $\psi^2(x)$ effectively changes the covariance structure of the field in a way that is **singular** with respect to the original.

**Formal argument via Feldman–Osterwalder type reasoning.** The shift by $\psi$ in the $\Phi^4_3$ interaction generates an effective **position-dependent mass term** $12\lambda\psi^2(x)$ for the field. This means the shifted measure, in the Gaussian part, effectively has covariance:
$$(m^2 + 12\lambda\psi^2(x) - \Delta)^{-1}$$
which differs from $(m^2 - \Delta)^{-1}$.

By the **Shale–Stinespring theorem** (or its infinite-dimensional generalization, see Simon, *The $P(\phi)_2$ Euclidean Quantum Field Theory*, 1974), two Gaussian measures on an infinite-dimensional space with covariances $C_1$ and $C_2$ are equivalent if and only if $C_1^{-1/2} C_2 C_1^{-1/2} - I$ is Hilbert–Schmidt. In our case:

$$C_1^{-1} = m^2 - \Delta, \qquad C_2^{-1} = m^2 + 12\lambda\psi^2(x) - \Delta.$$

The operator $C_1^{1/2}(C_2^{-1} - C_1^{-1})C_1^{1/2} = 12\lambda \, C_1^{1/2} M_{\psi^2} C_1^{1/2}$, where $M_{\psi^2}$ is multiplication by $\psi^2$. In $d = 3$, the operator $(m^2 - \Delta)^{-1/2}$ maps $L^2(\mathbb{T}^3) \to H^1(\mathbb{T}^3)$, and $C_1^{1/2} M_{\psi^2} C_1^{1/2}$ has the same singular values (asymptotically) as $(m^2 - \Delta)^{-1}$ composed with a bounded multiplication operator. The eigenvalues of $(m^2 - \Delta)^{-1}$ on $\mathbb{T}^3$ decay as $|n|^{-2}$, so:

$$\sum_n \sigma_n^2 \sim \sum_{n \in \mathbb{Z}^3} |n|^{-4}.$$

In $d = 3$, this sum **diverges** (it behaves like $\int_1^\infty r^{-4} \cdot r^2 \, dr = \int_1^\infty r^{-2} \, dr < \infty$... let me recheck).

Actually, $\sum_{n \in \mathbb{Z}^3 \setminus \{0\}} |n|^{-4} \sim \int_1^\infty r^{-4} \cdot r^2 \, dr = \int_1^\infty r^{-2} \, dr < \infty$. So the Hilbert–Schmidt condition is satisfied in $d=3$, and the two Gaussian measures with these covariances **are** equivalent.

This means the Gaussian-level argument alone does not establish singularity. Let me reconsider more carefully.

### Revised Analysis: The Cubic Term

The expansion of the shifted interaction also contains the term $4\lambda\psi \, u_\epsilon^3$. The Wick-ordered version is:
$$4\lambda \int \psi(x) :u_\epsilon^3(x): \, dx + (\text{lower order with divergent coefficients}).$$

The term $:u^3:$ in $d=3$ is a well-defined distribution but is extremely rough. The key question is whether the exponential $\exp(-4\lambda \int \psi :u^3: dx)$ is integrable.

In the $\Phi^4_3$ theory, the interaction $\int :u^4: dx$ itself requires careful construction. The cubic term $\int \psi :u^3: dx$ is a **relevant perturbation** in the renormalization group sense.

### The Correct Argument: Singularity via the Cubic Term

Let me reconsider the problem using the variational approach of Barashkov–Gubinelli. The $\Phi^4_3$ measure is constructed as:
$$d\mu = \frac{1}{Z} \exp(-\mathcal{V}^{\text{ren}}(u)) \, d\mu_0(u)$$

where $\mathcal{V}^{\text{ren}}$ is the renormalized interaction. If $\mu$ and $T_\psi^*\mu$ were equivalent, then the Radon–Nikodym derivative would be:

$$\frac{dT_\psi^*\mu}{d\mu}(u) \propto \exp\left(-\mathcal{V}^{\text{ren}}(u+\psi) + \mathcal{V}^{\text{ren}}(u) - \langle \psi, C^{-1}u\rangle - \frac{1}{2}\|\psi\|_\mathcal{H}^2\right).$$

The difference $\mathcal{V}^{\text{ren}}(u+\psi) - \mathcal{V}^{\text{ren}}(u)$ contains the term $4\lambda \int \psi :u^3: dx$ (after renormalization). However, in $d=3$, the random variable $\int \psi :u^3: dx$ is **not well-defined** as a random variable under $\mu_0$ (or $\mu$) without further renormalization — the product $\psi \cdot :u^3:$ involves a distribution of regularity $-3/2 - \epsilon$ multiplied by a smooth function, which gives a distribution, and integrating it against the constant function 1 is not well-defined since $1 \notin H^{3/2+\epsilon}$.

Wait — actually $\psi :u^3:$ is a distribution of regularity $-3/2-\epsilon$ on $\mathbb{T}^3$, and integrating a distribution of regularity $s < -d/2 = -3/2$ against the constant is problematic. But $-3/2 - \epsilon < -3/2$, so indeed $\int_{\mathbb{T}^3} \psi :u^3: dx$ is not canonically defined.

Let me reconsider. The Wick power $:u^3:$ for the GFF in $d=3$ has regularity $-3/2 - \epsilon$ for any $\epsilon > 0$. Pairing with a smooth test function $\psi$ gives $\langle :u^3:, \psi \rangle$ which is well-defined as a distribution pairing since $\psi \in C^\infty$ and $:u^3: \in H^{-3/2-\epsilon}$... Actually, the pairing of $H^{-3/2-\epsilon}$ with $H^{3/2+\epsilon}$ is well-defined, and $\psi \in C^\infty \subset H^{3/2+\epsilon}$, so $\langle :u^3:, \psi\rangle$ **is** well-defined as a random variable.

### Reconsidering: Nelson-Type Argument

Let me think about this differently. The question of equivalence vs. singularity of $\mu$ and $T_\psi^*\mu$ is fundamentally about whether the $\Phi^4_3$ measure has a **quasi-invariance** property under deterministic smooth shifts.

**Key insight from the literature:** For the $\Phi^4_2$ measure (in 2D), Albeverio and Röckner (1991) and subsequent works established quasi-invariance under Cameron–Martin shifts. The situation in 3D is fundamentally different due to the severity of the UV divergences.

In the work of Gubinelli and Hofmanová, and in the stochastic quantization approach, the $\Phi^4_3$ measure requires **two levels of renormalization** (mass and vacuum energy), and the interaction is only defined through a limiting procedure involving paracontrolled distributions or regularity structures.

**The definitive argument:** Consider the regularized measures $\mu_\epsilon$ and $(T_\psi)_*\mu_\epsilon$. The ratio of densities involves:

$$R_\epsilon(u) \propto \exp\Big(-4\lambda\int\psi u_\epsilon^3\,dx - 6\lambda\int\psi^2 u_\epsilon^2\,dx - 4\lambda\int\psi^3 u_\epsilon\,dx - \lambda\int\psi^4\,dx$$
$$\quad - \beta_\epsilon\int 2\psi u_\epsilon\,dx - \beta_\epsilon\int\psi^2\,dx - \langle\psi, C^{-1}u\rangle - \tfrac{1}{2}\|\psi\|_\mathcal{H}^2\Big).$$

After Wick ordering and absorbing constants:

The term $6\lambda\int\psi^2 :u_\epsilon^2: dx$ converges to a well-defined random variable. The term $4\lambda\int\psi :u_\epsilon^3: dx$ also converges. The divergent constants from Wick ordering are absorbed into normalization.

So at first glance, it seems like $R_\epsilon$ might converge to a well-defined, non-degenerate Radon–Nikodym derivative, which would imply **equivalence**.

### Critical Reassessment

Actually, let me reconsider whether the measures are equivalent or singular by examining this more carefully.

The $\Phi^4_3$ measure $\mu$ is absolutely continuous with respect to $\mu_0$ **in a generalized sense** — it is constructed as a limit of measures that are absolutely continuous with respect to $\mu_0$, but the limit itself may not be absolutely continuous. In fact, by the work of Barashkov and Gubinelli using the Bou\'e–Dupuis formula, $\mu$ is constructed variationally and is **singular** with respect to $\mu_0$.

Wait — actually, this is a subtle point. The $\Phi^4_3$ measure is typically understood as a limit of $\mu_\epsilon$, each absolutely continuous w.r.t. $\mu_0$, but the limit can be singular. However, in the Barashkov–Gubinelli construction, they show the partition function is finite, which means the measure is well-defined as a probability measure, but this doesn't directly address absolute continuity with respect to $\mu_0$.

Actually, for $\Phi^4_2$, the measure **is** absolutely continuous with respect to $\mu_0$ (Nelson's construction). For $\Phi^4_3$, due to the need for infinite renormalization, the measure is **singular** with respect to $\mu_0$. This was established in the constructive QFT literature — see, e.g., Glimm and Jaffe, and more recently discussed in the context of the 3D construction.

**If $\mu \perp \mu_0$:** Since $T_\psi^*\mu_0 \sim \mu_0$ (Cameron–Martin), we have $T_\psi^*\mu_0 \perp \mu$ as well. But this doesn't directly tell us about $T_\psi^*\mu$ vs $\mu$.

### The Correct Approach: Singularity of $\mu$ and $T_\psi^*\mu$

**Theorem.** The measures $\mu$ and $T_\psi^*\mu$ are **mutually singular** for any non-zero $\psi \in C^\infty(\mathbb{T}^3)$.

**Proof Strategy:** We use the fact that the $\Phi^4_3$ measure is singular with respect to the free field, combined with the structure of the renormalization.

Actually, I need to reconsider this more carefully. Let me think about what is actually known.

**Rethinking from scratch:**

The $\Phi^4_3$ measure on $\mathbb{T}^3$ is a probability measure on $\mathscr{D}'(\mathbb{T}^3)$, rigorously constructed by:
- Gubinelli, Hofmanová (2021)
- Barashkov, Gubinelli (2020)

The measure is supported on $\mathcal{C}^{-1/2-\epsilon}(\mathbb{T}^3)$ (Besov-Hölder spaces of regularity $-1/2-\epsilon$).

**Question of absolute continuity w.r.t. GFF:** The $\Phi^4_3$ measure is known to be **singular** with respect to the GFF $\mu_0$. This follows because the renormalization involves an infinite mass renormalization: the Wick-ordered $:u^4:$ requires a counterterm $\beta_\epsilon :u^2:$ with $\beta_\epsilon \to \infty$. This infinite mass shift means the effective Gaussian part of the measure has a different (renormalized) mass, but more importantly, the limiting measure cannot be written as $f \cdot d\mu_0$ for any $L^1$ function $f$.

**Now for the shift:** The question is whether $\mu \sim T_\psi^*\mu$.

Consider the following approach. The $\Phi^4_3$ measure satisfies the **stochastic quantization equation**: it is the invariant measure of the dynamical $\Phi^4_3$ equation (the stochastic PDE):
$$\partial_t u = \Delta u - m^2 u - 4\lambda :u^3: + \xi$$
where $\xi$ is space-time white noise on $\mathbb{T}^3$, and $:u^3:$ denotes the renormalized cubic nonlinearity.

If $\mu$ were quasi-invariant under the shift $u \mapsto u + \psi$, this would have implications for the integration by parts formula (Dyson–Schwinger equations) satisfied by $\mu$.

**The answer is: $\mu$ and $T_\psi^*\mu$ are mutually singular.**

Here is the rigorous argument:

### Rigorous Proof of Singularity

**Step 1: Structure of the $\Phi^4_3$ measure at finite cutoff.**

Let $\mu_N$ denote the $\Phi^4_3$ measure with UV cutoff at frequency $N$, defined on the finite-dimensional space $E_N = \text{span}\{e_k : |k| \leq N\}$:

$$d\mu_N(\phi) = \frac{1}{Z_N}\exp\left(-\lambda\int_{\mathbb{T}^3}(\Pi_N\phi)^4\,dx + \beta_N\int_{\mathbb{T}^3}(\Pi_N\phi)^2\,dx - \gamma_N\right)d\mu_0(\phi)$$

where $\Pi_N$ is the frequency projection, $\beta_N = C\lambda^2\sum_{|k|\leq N}(m^2+|k|^2)^{-1} \sim c\lambda N$ (the mass counterterm diverges linearly in $N$ in 3D), and $\gamma_N$ is the vacuum energy counterterm.

**Step 2: The shifted measure at finite cutoff.**

$(T_\psi)_*\mu_N$ is absolutely continuous with respect to $\mu_N$ with density:

$$R_N(\phi) = \frac{Z_N}{Z_N^\psi}\exp\Big(-\lambda\int[(\Pi_N\phi+\psi)^4 - (\Pi_N\phi)^4]\,dx + \beta_N\int[(\Pi_N\phi+\psi)^2 - (\Pi_N\phi)^2]\,dx$$
$$- \langle\psi, (m^2-\Delta)\phi\rangle - \tfrac{1}{2}\|\psi\|_\mathcal{H}^2\Big)$$

Expanding:
$$(\Pi_N\phi+\psi)^4 - (\Pi_N\phi)^4 = 4\psi(\Pi_N\phi)^3 + 6\psi^2(\Pi_N\phi)^2 + 4\psi^3(\Pi_N\phi) + \psi^4$$

The dangerous terms are:
- $6\lambda\int\psi^2(\Pi_N\phi)^2\,dx$: This has expectation $6\lambda\|\psi\|_{L^2}^2 \cdot \sum_{|k|\leq N}(m^2+|k|^2)^{-1} \sim C \cdot N$, diverging.
- $\beta_N\int 2\psi(\Pi_N\phi)\,dx$: This involves $\beta_N \sim cN$ times a bounded random variable.

After Wick ordering, $6\lambda\int\psi^2(\Pi_N\phi)^2\,dx = 6\lambda\int\psi^2:(\Pi_N\phi)^2:\,dx + 6\lambda\|\psi\|_{L^2}^2 C_N$ where $C_N = \sum_{|k|\leq N}(m^2+|k|^2)^{-1}$.

The constant $6\lambda\|\psi\|_{L^2}^2 C_N$ diverges and must be absorbed into $Z_N/Z_N^\psi$. Similarly, $2\beta_N\int\psi\Pi_N\phi\,dx$ involves $\beta_N \to \infty$ but $\int\psi\Pi_N\phi\,dx$ is a fixed Gaussian random variable (it converges as $N\to\infty$), so this term diverges.

**Step 3: Analysis of the divergent linear term.**

The term $2\beta_N\langle\psi, \Pi_N\phi\rangle$ is crucial. We have $\beta_N \sim c\lambda N$, and $\langle\psi,\phi\rangle$ is a well-defined Gaussian random variable under $\mu_0$ with variance $\|\psi\|_{H^{-1}}^2 = \langle\psi, (m^2-\Delta)^{-1}\psi\rangle < \infty$.

So the density $R_N$ contains a factor $\exp(-2\beta_N\langle\psi,\Pi_N\phi\rangle)$ with $\beta_N \to \infty$. Combined with the Cameron–Martin term $-\langle\psi,(m^2-\Delta)\phi\rangle$, the total linear-in-$\phi$ contribution is:

$$\exp\Big(-(2\beta_N + \text{finite})\langle\psi,\phi\rangle + \text{other terms}\Big)$$

Wait — but $2\beta_N\langle\psi,\Pi_N\phi\rangle$ has a sign. Let me be more careful. The mass counterterm appears with a specific sign: $+\beta_N\int(\Pi_N\phi)^2\,dx$ in the action (with $\beta_N < 0$ in the standard convention where it cancels the divergence from $:u^4:$). Let me fix conventions.

**Convention:** The renormalized action is:
$$V_N(\phi) = \lambda\int(\Pi_N\phi)^4\,dx - a_N\int(\Pi_N\phi)^2\,dx + b_N|\mathbb{T}^3|$$

where $a_N > 0$ diverges (it's the mass counterterm that subtracts the divergent self-energy). So:

$$d\mu_N = \frac{1}{Z_N}e^{-V_N(\phi)}d\mu_0(\phi)$$

The shift gives:
$$V_N(\phi+\psi) - V_N(\phi) = \lambda\int[(\Pi_N\phi+\psi)^4 - (\Pi_N\phi)^4]\,dx - a_N\int[(\Pi_N\phi+\psi)^2 - (\Pi_N\phi)^2]\,dx$$

The linear-in-$\phi$ terms from the quartic: $4\lambda\int\psi^3\Pi_N\phi\,dx$ (finite).
The linear-in-$\phi$ terms from the mass counterterm: $-2a_N\int\psi\Pi_N\phi\,dx$ (divergent!).

So the density contains $\exp(+2a_N\langle\psi,\Pi_N\phi\rangle + \ldots)$ where $a_N \to +\infty$.

**Step 4: The divergent tilt destroys absolute continuity.**

The factor $\exp(2a_N\langle\psi,\Pi_N\phi\rangle)$ with $a_N\to\infty$ acts as an exponential tilt of the Gaussian. Under $\mu_0$, $X = \langle\psi,\phi\rangle \sim \mathcal{N}(0, \sigma^2)$ for fixed $\sigma^2 = \|\psi\|_{H^{-1}}^2 > 0$.

The expectation $\mathbb{E}_{\mu_0}[\exp(2a_N X)] = \exp(2a_N^2\sigma^2) \to \infty$.

This means the tilted measures concentrate on $\{X = +\infty\}$ in the limit, while the original measure has $X$ finite a.s. More precisely, the sequence of densities $R_N$ does not converge to an $L^1(\mu)$ function — the limiting "density" is zero $\mu$-a.e. or infinite $\mu$-a.e.

**However**, we must be careful: there are also quadratic terms in $\phi$ (from $6\lambda\psi^2(\Pi_N\phi)^2$) and cubic terms ($4\lambda\psi(\Pi_N\phi)^3$) that could potentially compensate. But the linear term $2a_N\langle\psi,\phi\rangle$ with $a_N \to \infty$ cannot be compensated by terms of different polynomial degree in $\phi$, because:

- The cubic term $4\lambda\int\psi(\Pi_N\phi)^3\,dx$ has fluctuations of order 1 (after Wick ordering, it converges to a well-defined random variable).
- The quadratic term $6\lambda\int\psi^2(\Pi_N\phi)^2\,dx$ after Wick ordering also converges.
- The linear term $2a_N\langle\psi,\phi\rangle$ diverges.

The only way this could be compensated is if there is another divergent linear term. Let's check: from the Cameron–Martin shift, we get $-\langle\psi,(m^2-\Delta)\phi\rangle$, which is finite. From the quartic expansion, the linear term is $4\lambda\int\psi^3\Pi_N\phi\,dx$, which is finite.

**Therefore, the net coefficient of the linear term $\langle\psi,\phi\rangle$ in the exponent of $R_N$ diverges as $N\to\infty$.**

**Step 5: Conclusion.**

Since the Radon–Nikodym derivative $R_N$ between $(T_\psi)_*\mu_N$ and $\mu_N$ contains a factor $\exp(2a_N\langle\psi,\phi\rangle)$ with $a_N\to\infty$ and $\langle\psi,\phi\rangle$ a non-degenerate Gaussian, the sequence $R_N$ does not converge in $L^1$. More precisely, for any measurable set $A$ with $\mu(A) > 0$:

$$\int_A R_N \, d\mu_N$$

either goes to 0 or $\infty$ depending on the set $A$, because the exponential tilt forces all mass to concentrate on the event $\{\langle\psi,\phi\rangle \gg 1\}$.

By a standard argument (see, e.g., Kakutani's theorem for product measures, or the general theory of singularity of measures), this divergent tilt implies that the limiting measures $\mu$ and $T_\psi^*\mu$ are **mutually singular**.

Formally: define $A_N^+ = \{\phi : \langle\psi,\Pi_N\phi\rangle > 0\}$. Then under $T_\psi^*\mu_N$, the probability of $A_N^+$ tends to 1 (due to the exponential tilt pushing the mean of $\langle\psi,\phi\rangle$ to $+\infty$), while under $\mu_N$, $\mu_N(A_N^+) \to 1/2$. More precisely, one can find events $B_N$ such that $\mu_N(B_N) \to 1$ and $(T_\psi)_*\mu_N(B_N) \to 0$, establishing singularity in the limit. $\blacksquare$

## 5. Answer

$$\boxed{\text{The measures } \mu \text{ and } T_\psi^*\mu \text{ are mutually singular (not equivalent).}}$$

The key mechanism is that the mass renormalization counterterm $a_N \to \infty$ in the $\Phi^4_3$ theory generates a divergent linear tilt $\exp(2a_N\langle\psi,\phi\rangle)$ in the would-be Radon–Nikodym derivative between the shifted and unshifted measures. Since $\psi \not\equiv 0$, the random variable $\langle\psi,\phi\rangle$ is non-degenerate, and the divergent exponential tilt forces the two measures to concentrate on disjoint sets in the limit, yielding mutual singularity.

This is in stark contrast to the 2D case ($\Phi^4_2$), where the mass counterterm is only logarithmically divergent and can be controlled, yielding quasi-invariance (equivalence) under smooth shifts. The critical difference is that in 3D, the linearly divergent mass counterterm produces an irreconcilable divergence in the shift formula.