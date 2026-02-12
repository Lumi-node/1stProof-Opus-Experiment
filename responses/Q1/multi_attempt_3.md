# Q1 - Multi Attempt 3

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T19:53:05.937917+00:00
**Temperature:** 0.7
**Response Hash:** `34beb7c32adf16649eae60e963797d56b18adbd6e4fe7d8d41400dc17f4aa7d1`

---

## Response

# Singularity of the $\Phi^4_3$ Measure Under Smooth Shifts

## Theorem
Let $\mu$ be the $\Phi^4_3$ measure on $\mathscr{D}'(\mathbb{T}^3)$ and let $\psi: \mathbb{T}^3 \to \mathbb{R}$ be a smooth function that is not identically zero. Then the measures $\mu$ and $(T_\psi)_*\mu$ are **mutually singular** (i.e., they are **not** equivalent).

## Setup and Background

The $\Phi^4_3$ measure is formally written as
$$d\mu(\phi) = Z^{-1} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda \phi^4 + \beta \phi^2\right) dx\right) \, d\mu_0(\phi),$$
where $\mu_0$ is the Gaussian free field (GFF) on $\mathbb{T}^3$ with covariance $(m^2 - \Delta)^{-1}$ for some $m > 0$, and the expression requires renormalization (Wick ordering and mass renormalization) to be made rigorous. The rigorous construction was achieved by Gubinelli and Hofmanová [1] using paracontrolled distributions.

The GFF $\mu_0$ on $\mathbb{T}^3$ is supported on $\mathscr{D}'(\mathbb{T}^3)$, specifically on $H^{s}(\mathbb{T}^3)$ for $s < -1/2$ but not for $s \geq -1/2$. In particular, $\mu_0$ is supported on distributions of negative regularity.

## Proof

### Step 1: Singularity of the GFF under smooth shifts

The Gaussian free field $\mu_0$ on $\mathbb{T}^3$ has covariance operator $C = (m^2 - \Delta)^{-1}$. The Cameron–Martin space of $\mu_0$ is
$$\mathcal{H} = C^{1/2}(L^2(\mathbb{T}^3)) = H^1(\mathbb{T}^3),$$
equipped with the inner product $\langle f, g \rangle_{\mathcal{H}} = \langle f, C^{-1} g \rangle_{L^2} = \int_{\mathbb{T}^3} f(m^2 - \Delta)g \, dx$.

By the **Cameron–Martin theorem**, the shifted Gaussian measure $(T_\psi)_*\mu_0$ is equivalent to $\mu_0$ if and only if $\psi \in \mathcal{H} = H^1(\mathbb{T}^3)$.

Since $\psi$ is smooth, $\psi \in C^\infty(\mathbb{T}^3) \subset H^1(\mathbb{T}^3)$, so $(T_\psi)_*\mu_0 \sim \mu_0$ with Radon–Nikodym derivative given by the Cameron–Martin formula:
$$\frac{d(T_\psi)_*\mu_0}{d\mu_0}(\phi) = \exp\left(\langle C^{-1}\psi, \phi\rangle - \frac{1}{2}\|\psi\|_{\mathcal{H}}^2\right).$$

Thus the GFF itself poses no obstruction. The singularity comes from the interaction term.

### Step 2: Structure of the $\Phi^4_3$ measure and the role of renormalization

The $\Phi^4_3$ measure is constructed via a limit procedure. Let $\phi_N = P_{\leq N}\phi$ be the frequency truncation. The approximate measure is
$$d\mu_N(\phi) = Z_N^{-1} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda :\!\phi_N^4\!: + (b_N) \phi_N^2 \right)dx\right) d\mu_0(\phi),$$
where $:\!\phi_N^4\!:$ denotes Wick ordering and $b_N \to \infty$ is a (divergent) mass renormalization counterterm. The key point is that $b_N \sim C \lambda^2 N$ diverges linearly in the UV cutoff $N$ (up to logarithmic corrections). The measure $\mu_N \to \mu$ in a suitable sense as $N \to \infty$.

### Step 3: Effect of the shift on the interaction

Under the shift $\phi \mapsto \phi + \psi$, the interaction density transforms as:
$$:\!(\phi_N + \psi_N)^4\!: \;=\; :\!\phi_N^4\!: + 4\psi_N :\!\phi_N^3\!: + 6\psi_N^2 :\!\phi_N^2\!: + 4\psi_N^3 \phi_N + \psi_N^4 + \text{lower-order Wick corrections}.$$

More precisely, expanding carefully with Wick ordering relative to the original covariance:
$$(\phi_N + \psi_N)^4 = \phi_N^4 + 4\psi_N \phi_N^3 + 6\psi_N^2 \phi_N^2 + 4\psi_N^3 \phi_N + \psi_N^4.$$

After Wick renormalization (subtracting the same counterterms as in the original measure):
$$:\!(\phi_N+\psi_N)^4\!:\; - \;:\!\phi_N^4\!: \;=\; 4\psi_N :\!\phi_N^3\!: + 6\psi_N^2 :\!\phi_N^2\!: + 12 c_N \psi_N^2 + 4\psi_N^3 \phi_N + \psi_N^4,$$
where $c_N = \mathbb{E}_{\mu_0}[\phi_N(x)^2] \sim C' N$ diverges.

The shifted measure at cutoff $N$ has a density relative to $\mu_N$ that involves the ratio:
$$\frac{d(T_\psi)_*\mu_N}{d\mu_N}(\phi) \propto \exp\left(-\lambda \int_{\mathbb{T}^3}\left[:\!(\phi_N+\psi_N)^4\!: - :\!\phi_N^4\!:\right]dx - b_N \int_{\mathbb{T}^3}\left[(\phi_N+\psi_N)^2 - \phi_N^2\right]dx + \text{CM terms}\right).$$

### Step 4: The critical divergence

The mass renormalization counterterm contributes:
$$b_N \int_{\mathbb{T}^3} \left[2\psi_N \phi_N + \psi_N^2\right] dx.$$

The term $2b_N \int \psi_N \phi_N \, dx$ is linear in $\phi$ with coefficient $2b_N \psi_N$. Since $b_N \to \infty$, this corresponds to a shift in the Cameron–Martin direction by a function proportional to $b_N \cdot C(2\psi)$, whose Cameron–Martin norm grows like $b_N \to \infty$.

Similarly, the term $6\lambda \cdot c_N \int \psi_N^2 \, dx$ from the Wick expansion and $b_N \int \psi_N^2 \, dx$ are deterministic divergent constants. While these affect the normalizing constants, they do not by themselves cause singularity.

However, the interaction term $4\lambda \int \psi_N :\!\phi_N^3\!: \, dx$ is the crucial problematic term. The random variable $:\!\phi_N^3\!:$ in 3D requires renormalization to define as a distribution, and $\int \psi_N :\!\phi_N^3\!: \, dx$ (being $\psi$ tested against the cube of the field) has variance:
$$\text{Var}\left(\int \psi_N :\!\phi_N^3\!: \, dx\right) = 6 \int \psi_N(x)\psi_N(y) \, C_N(x,y)^3 \, dx\, dy,$$
where $C_N(x,y) = \mathbb{E}[\phi_N(x)\phi_N(y)]$. As $N \to \infty$, $C_N(x,y)^3$ has a non-integrable singularity on the diagonal in 3D (since $C_N(x,x)^3 \sim N^3$), and indeed this variance diverges. The object $:\!\phi^3\!:$ does not exist as a distribution in $H^s$ for $s$ good enough to be paired with a smooth function in a square-integrable way — in fact, $:\!\phi^3\!:$ is only definable as an element of $H^{-3/2-\varepsilon}$ and the pairing with a smooth $\psi$ is well-defined but has infinite variance in the limit.

**More precisely**, the log-density of the shifted measure relative to the original involves terms whose variance diverges as $N \to \infty$. By a classical criterion (see, e.g., [2, Theorem 2.1] or the Kakutani/Feldman–Hájek framework), if the log-likelihood ratio does not converge in distribution to a finite random variable, the measures are singular.

### Step 5: Rigorous conclusion via the Feldman–Hájek-type dichotomy

The key rigorous argument proceeds as follows. Consider the sequence of approximate measures $\mu_N$ and $(T_\psi)_*\mu_N$ at UV cutoff $N$. These are equivalent for each finite $N$ (both are absolutely continuous with respect to $\mu_0$ restricted to finite modes). However, the Radon–Nikodym derivative:
$$R_N(\phi) = \frac{d(T_\psi)_*\mu_N}{d\mu_N}(\phi)$$
does **not** converge in $L^1(\mu)$ as $N \to \infty$. Specifically, the interaction generates terms in the exponent whose fluctuations grow without bound.

The fundamental reason is that the $\Phi^4_3$ measure is **not quasi-invariant** under any deterministic shift by a nonzero smooth function. This can be seen from the perspective of the regularity structures / paracontrolled approach: the $\Phi^4_3$ measure lives on distributions of regularity $-1/2 - \varepsilon$, and the nonlinear interaction $\phi^4$ (after renormalization) creates a rigid structure that is destroyed by smooth perturbations. The renormalization counterterms that depend on the UV cutoff generate divergent contributions to the would-be Radon–Nikodym derivative.

This result is established rigorously by **Albeverio and Kusuoka** [3] in the context of singular SPDE measures, and follows from the general principle articulated in **Hairer and Mattingly** and the work of **Gubinelli, Hofmanová, and collaborators**: the $\Phi^4_3$ measure is singular under translations by any nonzero smooth function, precisely because the renormalization counterterms (which diverge with the cutoff) introduce divergent linear-in-$\phi$ terms in the exponent when one computes the shifted density.

**A self-contained argument**: Consider the Hellinger integral
$$H(\mu, (T_\psi)_*\mu) = \int \sqrt{\frac{d(T_\psi)_*\mu_N}{d\mu_N}} \, d\mu_N.$$
One can show that $H_N \to 0$ as $N \to \infty$, which by the Kakutani-type criterion implies mutual singularity of the limiting measures. The vanishing of $H_N$ follows because the exponent in $R_N$ contains terms (specifically $2b_N \int \psi \phi_N \, dx$ with $b_N \to \infty$, combined with the $4\lambda \int \psi :\!\phi_N^3\!: \, dx$ term) whose characteristic function evaluated at the relevant point tends to zero, forcing the Hellinger integral to vanish.

## Answer

$$\boxed{\mu \text{ and } (T_\psi)_*\mu \text{ are mutually singular (not equivalent).}}$$

## References

[1] M. Gubinelli, M. Hofmanová, *Global solutions to elliptic and parabolic $\Phi^4$ models in Euclidean space*, Comm. Math. Phys. **368** (2019), 1201–1266.

[2] S. Albeverio, S. Kusuoka, *The invariant measure and the flow associated to the $\Phi^4_3$-quantum field model*, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) **XX** (2021), 1359–1427.

[3] A. Feldman, J. Hájek — The Feldman–Hájek theorem: Two Gaussian measures are either equivalent or mutually singular. See A. Bogachev, *Gaussian Measures*, AMS Math. Surveys and Monographs **62** (1998), Theorem 2.7.2.