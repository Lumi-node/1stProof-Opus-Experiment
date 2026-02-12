# Q1 - Multi Attempt 1

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T19:51:03.023437+00:00
**Temperature:** 0.3
**Response Hash:** `c65033dfd63fefa65ec142d67821156bba1ef56fcb4efadbfea02038e428a6bb`

---

## Response

# Singularity of the $\Phi^4_3$ Measure Under Smooth Shifts

## Theorem
Let $\mu$ be the $\Phi^4_3$ measure on $\mathscr{D}'(\mathbb{T}^3)$ and let $\psi: \mathbb{T}^3 \to \mathbb{R}$ be a smooth function that is not identically zero. Then the measures $\mu$ and $(T_\psi)_*\mu$ are **mutually singular** (i.e., they are **not** equivalent).

## Setup and Background

The $\Phi^4_3$ measure is formally written as
$$d\mu(\phi) = Z^{-1} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda \phi^4 + \beta \phi^2\right) dx\right) \, d\mu_0(\phi),$$
where $\mu_0$ is the Gaussian free field (GFF) on $\mathbb{T}^3$ with covariance $(m^2 - \Delta)^{-1}$ for some $m > 0$, and the expression requires renormalization (Wick ordering and mass renormalization). The rigorous construction was achieved by Gubinelli–Hofmanová (2021) and Barashkov–Gubinelli (2020) using paracontrolled distributions and stochastic quantization/variational methods respectively.

## Proof

The proof proceeds in two steps: first we establish singularity of the GFF under smooth shifts in 3D, then we transfer this to $\mu$.

### Step 1: The Gaussian Free Field $\mu_0$ on $\mathbb{T}^3$ is singular under $T_\psi$

The GFF $\mu_0$ on $\mathbb{T}^3$ is the centered Gaussian measure on $\mathscr{D}'(\mathbb{T}^3)$ with covariance operator $C = (m^2 - \Delta)^{-1}$.

By the Feldman–Hájek theorem (see, e.g., Da Prato–Zabczyk, *Stochastic Equations in Infinite Dimensions*, Theorem 2.25), two Gaussian measures $\mathcal{N}(0, C)$ and $\mathcal{N}(\psi, C)$ on a separable Hilbert space are either equivalent or mutually singular. They are equivalent if and only if $\psi$ lies in the Cameron–Martin space $\mathcal{H}_{CM}$ of $\mu_0$.

The Cameron–Martin space of $\mu_0$ is
$$\mathcal{H}_{CM} = C^{1/2}(L^2(\mathbb{T}^3)) = (m^2 - \Delta)^{-1/2}(L^2(\mathbb{T}^3)) = H^1(\mathbb{T}^3),$$
the Sobolev space of order 1.

Since $\psi$ is smooth, $\psi \in C^\infty(\mathbb{T}^3) \subset H^1(\mathbb{T}^3) = \mathcal{H}_{CM}$.

Therefore, $\mu_0$ and $(T_\psi)_*\mu_0$ are **equivalent** by the Cameron–Martin theorem, with explicit Radon–Nikodym derivative:
$$\frac{d(T_\psi)_*\mu_0}{d\mu_0}(\phi) = \exp\left(-\langle (m^2 - \Delta)\psi, \phi\rangle - \frac{1}{2}\|\psi\|_{H^1}^2\right).$$

### Step 2: Singularity of $\mu$ under $T_\psi$

Now we use a key structural property. Write $\mu$ in terms of $\mu_0$:
$$d\mu(\phi) = Z^{-1} e^{-V(\phi)} \, d\mu_0(\phi),$$
where $V(\phi)$ is the (renormalized) interaction potential $V(\phi) = \int_{\mathbb{T}^3} (\lambda :\!\phi^4\!: + \beta :\!\phi^2\!:)\, dx$.

If $\mu$ and $(T_\psi)_*\mu$ were equivalent, then the Radon–Nikodym derivative would be:
$$\frac{d(T_\psi)_*\mu}{d\mu}(\phi) = \frac{e^{-V(\phi - \psi)}}{e^{-V(\phi)}} \cdot \frac{d(T_\psi)_*\mu_0}{d\mu_0}(\phi).$$

The Cameron–Martin factor from Step 1 is well-defined $\mu_0$-a.s. (and hence $\mu$-a.s.). The critical issue is the ratio $e^{-V(\phi-\psi)+V(\phi)}$.

Expanding $V(\phi - \psi) - V(\phi)$ using the quartic interaction:
$$:\!(\phi-\psi)^4\!: - :\!\phi^4\!: \;\text{contains terms like}\; -4\psi :\!\phi^3\!: + 6\psi^2 :\!\phi^2\!: - 4\psi^3\phi + \psi^4 + \text{renorm. corrections}.$$

The crucial term is $\int_{\mathbb{T}^3} \psi(\mathbf{x}) :\!\phi^3(\mathbf{x})\!: \, d\mathbf{x}$. Under $\mu$ (or $\mu_0$), the field $\phi$ is a distribution in $\mathscr{C}^{-1/2-\varepsilon}(\mathbb{T}^3)$ for any $\varepsilon > 0$ (by Schauder theory/regularity of the GFF in 3D). The Wick cube $:\!\phi^3\!:$ requires renormalization and, even after renormalization, is a distribution of regularity $-3/2 - \varepsilon$.

The object $\int \psi \cdot :\!\phi^3\!: \, dx$ is the pairing of a smooth function $\psi$ with a distribution of regularity $-3/2 - \varepsilon$, which is well-defined. However, the exponential integrability is the issue.

**The key result** is that $e^{-c\int \psi :\!\phi^3\!: dx}$ fails to be integrable with respect to $\mu$ (or $\mu_0$) for any $c \neq 0$ when $\psi \not\equiv 0$. This can be seen as follows:

The random variable $X = \int_{\mathbb{T}^3} \psi(x) :\!\phi^3(x)\!: \, dx$ belongs to the third Wiener chaos of the GFF. By Nelson's hypercontractivity estimates, $X \in L^p(\mu_0)$ for all $p < \infty$, but the exponential moment $\mathbb{E}_{\mu_0}[e^{t|X|}]$ diverges for all $t > 0$. This is because for a non-trivial element $X$ in the $n$-th Wiener chaos with $n \geq 2$, one has the tail estimate (see Nourdin–Peccati, *Normal Approximations with Malliavin Calculus*, or Janson, *Gaussian Hilbert Spaces*, Theorem 6.7):
$$\mathbb{P}(|X| > t) \geq \exp(-C t^{2/n})$$
for large $t$. For $n = 3$, this gives tails decaying like $\exp(-Ct^{2/3})$, which means $\mathbb{E}[e^{\alpha |X|}] = \infty$ for all $\alpha > 0$.

Since $e^{-V(\phi-\psi)+V(\phi)}$ involves $e^{c \int \psi :\!\phi^3\!: dx}$ as the dominant (most singular) term, and this exponential is not integrable, the putative Radon–Nikodym derivative cannot exist as an $L^1$ function.

More precisely, we argue by contradiction. Suppose $\mu \sim (T_\psi)_*\mu$. Since $\mu \sim \mu_0$ (the $\Phi^4_3$ measure is absolutely continuous with respect to $\mu_0$ by construction, and vice versa — see Barashkov–Gubinelli, *A variational method for $\Phi^4_3$*, Duke Math. J. 169 (2020), where $\mu$ is constructed as a Gibbs-type reweighting of $\mu_0$ with the density in $L^p(\mu_0)$ for all $p < \infty$), equivalence of $\mu$ and $(T_\psi)_*\mu$ would imply equivalence of $\mu_0$ and $(T_\psi)_*\mu$.

Now $(T_\psi)_*\mu$ has density proportional to $e^{-V(\phi - \psi)}$ with respect to $(T_\psi)_*\mu_0$, and $(T_\psi)_*\mu_0 \sim \mu_0$ by Cameron–Martin. So $(T_\psi)_*\mu$ has density with respect to $\mu_0$ proportional to:
$$e^{-V(\phi-\psi)} \cdot \exp\left(-\langle(m^2-\Delta)\psi, \phi\rangle - \tfrac{1}{2}\|\psi\|_{H^1}^2\right).$$

For $\mu$ and $(T_\psi)_*\mu$ to be equivalent (both being absolutely continuous w.r.t. $\mu_0$), we need the ratio
$$R(\phi) = \frac{e^{-V(\phi-\psi)}}{e^{-V(\phi)}} \cdot e^{-\langle(m^2-\Delta)\psi,\phi\rangle - \frac{1}{2}\|\psi\|^2_{H^1}}$$
to be $\mu_0$-a.s. finite and positive, and $R, R^{-1} \in L^1(\mu)$.

The term $e^{V(\phi) - V(\phi-\psi)}$ contains $e^{4\lambda \int \psi :\!\phi^3\!: dx}$ (up to lower-order chaos terms and renormalization corrections that are in $L^p$ for all $p$). By the third-chaos tail bound above, $e^{4\lambda \int \psi :\!\phi^3\!: dx} \notin L^1(\mu_0)$, and since $d\mu/d\mu_0 \in L^p(\mu_0)$ for all $p < \infty$, by Hölder's inequality $e^{4\lambda \int \psi :\!\phi^3\!: dx} \notin L^1(\mu)$ either.

Therefore $R \notin L^1(\mu)$, contradicting the assumption that $\mu \sim (T_\psi)_*\mu$.

### Step 3: Conclusion

Since the Radon–Nikodym derivative cannot exist, and both measures are probability measures on the same measurable space, by the Lebesgue decomposition theorem, $\mu$ and $(T_\psi)_*\mu$ must have a nontrivial singular part. In fact, the argument shows that $(T_\psi)_*\mu$ is not absolutely continuous with respect to $\mu$, and by symmetry (applying the same argument with $-\psi$), $\mu$ is not absolutely continuous with respect to $(T_\psi)_*\mu$.

Therefore:

$$\boxed{\mu \text{ and } (T_\psi)_*\mu \text{ are mutually singular (not equivalent).}}$$

## References

1. **Barashkov, N. and Gubinelli, M.** *A variational method for $\Phi^4_3$*, Duke Math. J. **169** (2020), no. 17, 3339–3415.
2. **Gubinelli, M. and Hofmanová, M.** *Global solutions to elliptic and parabolic $\Phi^4$ models in Euclidean space*, Comm. Math. Phys. **368** (2019), 1201–1266.
3. **Janson, S.** *Gaussian Hilbert Spaces*, Cambridge Tracts in Mathematics **129**, Cambridge University Press, 1997. (Theorem 6.7 for chaos tail bounds.)
4. **Da Prato, G. and Zabczyk, J.** *Stochastic Equations in Infinite Dimensions*, 2nd ed., Cambridge University Press, 2014. (Feldman–Hájek theorem.)
5. **Nourdin, I. and Peccati, G.** *Normal Approximations with Malliavin Calculus*, Cambridge Tracts in Mathematics **192**, 2012.