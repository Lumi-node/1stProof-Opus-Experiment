# Q1 - Extended Thinking

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-12T01:39:13.916184+00:00
**Temperature:** 1
**Thinking Effort:** max
**Response Hash:** `01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`

---

## Internal Thinking

<details>
<summary>Click to expand thinking process</summary>

This is a deep question about the $\Phi^4_3$ measure on the three-dimensional torus. Let me think carefully about this.

## Setting up the problem

The $\Phi^4_3$ measure $\mu$ is the probability measure on $\mathcal{D}'(\mathbb{T}^3)$ that is formally written as:
$$d\mu(\phi) = \frac{1}{Z} \exp\left(-\int_{\mathbb{T}^3} \left(\phi^4 - \infty \cdot \phi^2\right) dx\right) d\mu_0(\phi)$$


where $\mu_0$ is the Gaussian free field on $\mathbb{T}^3$ and the "$\infty \cdot \phi^2$" term represents the necessary renormalization counterterms. The actual construction involves taking a limit of UV-regularized fields $\phi_\varepsilon$ as the cutoff $\varepsilon \to 0$, with the measure defined through this limiting procedure.

Now I'm thinking about whether $\mu$ is quasi-invariant under the shift $T_\psi$ — that is, whether the shifted measure $(T_\psi)_*\mu$ is equivalent to the original measure $\mu$ in the sense of mutual absolute continuity.

The reference measure $\mu_0$ (the Gaussian free field) is quasi-invariant under translation by $\psi$ precisely when $\psi$ belongs to its Cameron-Martin space, which for the GFF on $\mathbb{T}^3$ is $H^1(\mathbb{T}^3)$. Since $\psi$ is smooth, it certainly lies in this Sobolev space.

But the actual measure of interest is $\mu$, the $\Phi^4_3$ measure, not $\mu_0$. The key issue is that in three dimensions, this measure is singular with respect to the Gaussian free field—the renormalization procedure, particularly the divergent mass counterterm, fundamentally alters the measure's structure in a way that breaks absolute continuity with $\mu_0$.

Though I should be more careful here. In two dimensions, absolute continuity holds because only Wick ordering is needed. In three dimensions, the situation is more delicate—recent work by Barashkov and Gubinelli suggests the measure can still be constructed as absolutely continuous with respect to $\mu_0$, but the density involves renormalized quantities and the construction is more involved.

The key issue is that mass renormalization (subtracting divergent counterterms) makes the $\Phi^4_3$ measure singular with respect to the original free field measure. However, it becomes absolutely continuous when compared to a Gaussian measure with a renormalized mass parameter instead.

Looking at this from another angle, the $\Phi^4_3$ measure is supported on distributions with Besov regularity around $\mathcal{C}^{-1/2-\varepsilon}(\mathbb{T}^3)$, which is far rougher than smooth functions.

Now I'm reconsidering whether the shifted measure is actually singular or equivalent to the original. In the 2D case, the $\Phi^4_2$ measure inherits quasi-invariance properties from the free field it's absolutely continuous with respect to, which means smooth shifts preserve the measure class.

But in 3D, the renormalization structure changes things fundamentally. I'm thinking through the Barashkov-Gubinelli construction, where they represent the measure through a variational formula involving the free field and an adapted drift term—this might give me insight into how the measure behaves under transformations.

The Cameron-Martin perspective is useful here: for a Gaussian measure, translations by elements outside the Cameron-Martin space produce singular measures. For $\Phi^4_3$, even though it's not Gaussian, it's still a perturbation of the free field, so understanding its "Cameron-Martin-like" structure should tell me whether certain shifts preserve or destroy equivalence with the original measure.

Let me work through the formal calculation. If I express the measure as a Gibbs state with renormalized interaction $V$, then translating by a smooth function $\psi$ should give me a ratio of measures that depends on how the interaction changes under the shift—and by the Cameron-Martin theorem, the Gaussian part contributes a specific Radon-Nikodym derivative that I can compute explicitly.

Now I need to be more careful about the geometry here. The Gaussian measure $\mu_0$ has covariance $C = (m^2 - \Delta)^{-1}$, which means the Cameron-Martin space is the Sobolev space $H^1(\mathbb{T}^3)$, equipped with an inner product defined through the inverse covariance operator.

For a smooth function $\psi$ in this Cameron-Martin space, the Radon-Nikodym derivative under translation is given by the Cameron-Martin theorem, which involves the pairing between $\psi$ and the field $\phi$ weighted by the operator $(m^2 - \Delta)$, minus a normalization term involving the Cameron-Martin norm of $\psi$.

Let me be more precise about the setup: if the covariance is $C = (m^2 - \Delta)^{-1}$, then the Cameron-Martin space consists of elements of the form $C^{1/2}h$ for $h \in L^2$, with the norm defined by $\|C^{1/2}h\|_{\mathcal{H}} = \|h\|_{L^2}$. For a smooth $\psi$, I need to compute $(m^2 - \Delta)^{1/2}\psi$ and verify it's in $L^2$ to establish that $\psi$ belongs to the Cameron-Martin space.

Now I can write down the Radon-Nikodym derivative explicitly: when I translate the Gaussian measure $\mu_0$ by $\psi$, the density with respect to the original measure is given by an exponential involving $(m^2 - \Delta)\psi$ acting on the field $\phi$, minus half the squared norm of $(m^2 - \Delta)^{1/2}\psi$.

For the interacting measure $\mu$ with potential $V$, I need to multiply this by the ratio of the Boltzmann weights, which gives me the product of two exponentials. The key question is whether the difference $V(\phi) - V(\phi + \psi)$ is well-defined and finite under the measure $\mu$.

Expanding the potential difference, I'm looking at how the quartic and quadratic terms change when I shift by $\psi$. This breaks down into a sum of terms involving products of $\phi$ and $\psi$ at various powers, but the problem is that $\phi$ is a distribution, so these products aren't automatically well-defined. $\Phi^4_

When I expand $V(\phi+\psi) - V(\phi)$, the leading $:\phi^4:$ term cancels out, leaving me with cross terms: the renormalized $\phi^3$ integrated against $\psi$, renormalized $\phi^2$ against $\psi^2$, $\phi$ against $\psi^3$, and $\psi^4$, plus various counterterms. The crucial point is whether these renormalized products paired with smooth test functions actually yield well-defined random variables, which becomes the key technical question for the $\Phi^4_

3$ model.

The renormalized products $:\phi^k:$ for $k=1,2,3$ do give well-defined distributions when integrated against smooth functions, so $V(\phi+\psi) - V(\phi)$ should work out. However, there's a complication: the renormalization scheme for $\Phi^4_3$ involves mass counterterms beyond just Wick ordering, and shifting $\phi \to \phi + \psi$ could introduce additional divergences from these counterterms. I need to examine the regularized version more carefully to see how this actually plays out.

Looking at the regularized interaction with a momentum cutoff, I can see the structure: the Wick ordering constant $c_{1,\varepsilon}$ scales like $\varepsilon^{-1}$, while the mass counterterm $c_{2,\varepsilon}$ scales logarithmically. When I shift the field, both of these contribute to the divergence structure, and I need to track how they combine. When I shift the field by $\psi$, I need to expand the Wick-ordered quartic term using the binomial expansion, which gives me a sum of products involving different powers of $\phi$ and $\psi$ with their respective Wick orderings relative to the covariance $C$. I need to be more careful about how Wick ordering works with shifted fields. The key insight is that when we shift $\phi$ by a deterministic quantity $\psi$, the Wick ordering formula involves a combinatorial expansion where the covariance $C(0)$ plays a crucial role in determining the contracted pairs. The expectation of $(\phi+\psi)^2$ works out to $C(0) + \psi^2$ since $\phi$ has zero mean, so the cross term vanishes. I think the key insight is that Wick ordering with respect to the covariance $C$ of $\phi$ means we're subtracting the Gaussian pairings of $\phi$ specifically, which gives us a consistent definition even when we shift by the deterministic $\psi$.

When I expand $(\phi+\psi)^4$ and apply Wick ordering, only the $\phi$ terms get ordered—the $\psi$ terms are deterministic and pass through unchanged. So the fourth-order term becomes a sum of Wick-ordered powers of $\phi$ multiplied by powers of $\psi$, with the linear and constant $\phi$ terms simplifying since Wick ordering leaves them as-is. I need to be more careful about how the regularization works here. Let me reconsider the problem from the constructive field theory perspective—the $\Phi^4_3$ measure is the unique probability measure on distributions over the three-torus that remains invariant under the stochastic quantization dynamics.

Now I'm reconsidering whether the measure and its shifted version are actually singular or equivalent. The key question is whether the $\Phi^4_3$ measure exhibits quasi-invariance under smooth translations, which is more subtle for non-Gaussian measures than it is for Gaussian ones. For Gaussian measures, the Cameron-Martin theorem gives us a complete characterization, but here I need to think about whether absolute continuity with respect to a reference measure that's already quasi-invariant would propagate that property.

The complication is that $\mu$ isn't absolutely continuous with respect to the free field measure—the mass counterterm creates a singularity between them. But perhaps there's a different Gaussian reference measure with adjusted parameters that could work. I'm also wondering if there are results from constructive field theory, like those in the Feldman-Osterwalder-Schrader framework, that address the absolute continuity properties of interacting field measures.

Now I'm thinking about this through the lens of stochastic quantization. The $\Phi^4_3$ measure emerges as the stationary distribution of a stochastic PDE driven by space-time white noise, with the interaction term and renormalization built in. If the measure is quasi-invariant under smooth shifts, that should impose constraints on how the dynamics preserve the measure.

Let me work through the 2D case to build intuition. For $\Phi^4_2$ on the torus, the measure has the standard form with Wick-ordered quartic interaction and a Gaussian reference measure. When I shift by a smooth function $\psi$, I need to track how the measure transforms under this shift.

The key is computing the Radon-Nikodym derivative carefully—when $\phi$ gets shifted to $\phi + \psi$, the interaction term changes from $:\phi^4:$ to $:(\phi-\psi)^4:$, and I need to account for how the reference measure transforms as well. I need to apply the Cameron-Martin formula correctly for this Gaussian measure—the Radon-Nikodym derivative should account for the covariance structure, where the inverse operator acts on the shift direction and there's a correction term for the norm of the shift in the appropriate Hilbert space. I'm applying the Cameron-Martin theorem here, which tells me that for a Gaussian measure with covariance operator $C$, translating by an element $h$ in the Cameron-Martin space gives an absolutely continuous measure with a specific Radon-Nikodym derivative involving $C^{-1}h$ and the norm of $h$. Let me make sure I have the sign convention right and work through the standard formulation carefully. text{support space})$, the Radon-Nikodym derivative of $(T_h)_*\mu_0$ with respect to $\mu_0$ is:

$$\frac{d(T_h)_*\mu_0}{d\mu_0}(x) = \exp\left(\ell_h(x) - \frac{1}{2}\|h\|_H^2\right)$$

where $\ell_h$ is the continuous linear functional determined by $h$ via the Riesz representation in $H$. Specifically, if $h = C^{1/2}g$ for $g$ in the Hilbert space, then $\ell_h(x) = (g, x)$ (the extension of the inner product).

For the Gaussian free field with covariance $C = (m^2-\Delta)^{-1}$, the Cameron-Martin space is $H^1(\mathbb{T}^3)$. For smooth $h$, the functional becomes $\ell_h(\phi) = \langle (m^2-\Delta)h, \phi\rangle$, which pairs the operator applied to $h$ with the field distribution. This gives the Radon-Nikodym derivative:

$$\frac{d(T_\psi)_*\mu_0}{d\mu_0}(\phi) = \exp\left(\langle (m^2-\Delta)\psi, \phi\rangle - \frac{1}{2}\langle \psi, (m^2-\Delta)\psi\rangle\right)$$

Now I'm returning to the shifted $\Phi^4$ measure. When I integrate a function against the shifted measure, I need to account for how the change of variables works in the infinite-dimensional setting using the Cameron-Martin theorem rather than a naive substitution.

Let me apply the Cameron-Martin formula to relate integrals against the shifted measure back to integrals against the base Gaussian measure, which will give me the correct density to work with. I need to go back to basics here—using the definition of the pushforward measure directly. The density of the translated measure with respect to the original is just the Radon-Nikodym derivative, so I can express the expectation under the translated measure as an integral against this density weighted by the original measure.

Now I'm working out what this density actually is. Since $\phi \sim N(0, C)$ and I'm looking at $\phi + h$, the pushforward gives me $N(h, C)$. The density ratio between these two Gaussians has that exponential form involving the inverse covariance and the shift vector, which I can verify by expanding out the quadratic forms in both densities. I need to reconsider the setup here—I should define $F(\phi) = f(\phi+\psi)e^{-V(\phi)}$ and apply the shift formula to get the integral in terms of $\phi$ rather than $\phi+\psi$.

Let me use a change of variables instead: setting $u = \phi + \psi$ so $\phi = u - \psi$, the integral becomes an expectation under the shifted measure $(T_{-\psi})_*\mu_0$, which is the distribution of $\phi - \psi$ when $\phi \sim \mu_0$.

Now I need the Radon-Nikodym derivative of this shifted Gaussian measure with respect to the original. Since we're shifting a zero-mean Gaussian $N(0,C)$ by $-\psi$, the density ratio involves the inner product with the inverse covariance and a normalization term. Substituting this back, the integral becomes a weighted expectation under $\mu_0$ where the weight combines the original potential with the log-density ratio from the measure change. I'm completing the Radon-Nikodym derivative expression with the normalization constants, then examining whether this ratio is well-defined and gives a legitimate derivative—specifically checking if it's almost surely finite and positive. The key issue is the difference $V(u) - V(u-\psi)$, which in the 2D case involves the Wick-ordered quartic term.

Now I'm working through how Wick ordering behaves under shifts by a deterministic function, expanding $(u-\psi)^4$ in terms of Wick polynomials of $u$ and powers of $\psi$, which lets me isolate the linear and lower-order terms that survive in the difference $V(u) - V(u-\psi)$.

In 2D, the Wick powers are well-defined distributions with finite moments under the measure, so this difference is a legitimate random variable and the Radon-Nikodym derivative exists and is positive almost surely—meaning the original measure and its shift are mutually absolutely continuous.

In 3D, things break down differently. The interaction involves Wick-ordered terms with a mass counterterm that diverges logarithmically in the regularization, and I need to carefully track how the divergences in the fourth-order and second-order Wick powers interact under renormalization.

When I compute the difference $V_N(u) - V_N(u-\psi)$, the counterterms contribute to both the quartic and quadratic pieces, and I'm working through how these cancel or combine in the renormalized expression.

Now I need to track the convergence as $N \to \infty$: the smooth field $\psi$ converges trivially, while the renormalized normal-ordered powers like $:\!u_N^3\!:$ and $:\!u_N^2\!:$ converge in a distributional sense, which ensures the integrals against $\psi$ remain well-defined.

The critical issue is the counterterm: $c_N$ grows logarithmically while $\int u_N \psi_N dx$ stays bounded, so their product diverges—but I need to check whether this divergence is actually canceled by the renormalization structure or if it signals something deeper about the limiting behavior. I'm working through the full expression for the exponent, writing $C^{-1}$ as $m^2 - \Delta$ and expanding the pairing $\langle C^{-1}\psi, u\rangle$ using integration by parts to get $m^2\langle \psi, u\rangle + \langle \nabla\psi, \nabla u\rangle$. Since $\psi$ is smooth and $u$ is a distribution, this distributional pairing is well-defined.

Now looking at the full exponent with the regularized objects, I notice the term $-c_N \int 2u_N\psi_N dx$ diverges, so I need to check if something else in the expression cancels it.

The pairing $\langle (m^2-\Delta)\psi, u\rangle$ is well-defined and doesn't help with the divergence. This linear divergence in $u$ is suspicious—maybe I can absorb it into the Cameron-Martin contribution rather than treating it as a problem.

Let me collect all the terms linear in $u_N$: the cubic interaction $4\lambda\int u_N\psi_N^3 dx$, the divergent piece $-2c_N \int u_N\psi_N dx$, and the operator term $-\langle (m^2-\Delta)\psi, u_N\rangle$, which is just an integral against the smooth function $(m^2-\Delta)\psi$.

For large $N$, since $\psi_N \approx \psi$, the coefficient of $u_N$ becomes $4\lambda\psi^3 - 2c_N\psi - (m^2-\Delta)\psi$. The problem is that the $-2c_N\psi$ term blows up as $c_N \to \infty$, and since $\psi$ isn't zero everywhere, this coefficient diverges.

When I look at the integral $\int u_N [4\lambda\psi^3 - 2c_N\psi - (m^2-\Delta)\psi] dx$ as a random variable under the free field measure, it's Gaussian with variance growing like $c_N^2$. This means the exponent in the Radon-Nikodym derivative has a term that blows up as $N \to \infty$, suggesting the measures become singular. But I should check whether other terms in the exponent might compensate for this divergence.

The key insight is that the divergent linear term $-2c_N \langle \psi, u_N \rangle$ acts like a shift in the Gaussian measure direction. At finite cutoff, the regularized measures are equivalent, but as $N \to \infty$, this divergent term causes the Radon-Nikodym derivative to oscillate wildly, which forces the limiting measures to be singular.

Now I'm realizing that $\langle \psi, u_N \rangle$ is a Gaussian random variable under $\mu_0$ with variance proportional to $c_N^2 \|\psi\|_{H^{-1}}^2$, which diverges as $N \to \infty$ since $\psi$ is nonzero and smooth. But wait—$\langle \psi, u_N \rangle$ should converge to $\langle \psi, u \rangle$ as $N \to \infty$ because $\psi$ is smooth, so the product $c_N \langle \psi, u_N \rangle$ is what's actually diverging.

The real issue is that $c_N \langle \psi, u \rangle$ diverges almost everywhere since $\langle \psi, u \rangle$ is typically nonzero when $\psi \neq 0$, but I need to be careful because the exponential of this term appears in the Radon-Nikodym derivative alongside other terms that might balance it out. The key is understanding how this divergence affects the Radon-Nikodym derivative itself.

Looking at the derivative $\frac{d(T_\psi)_*\mu}{d\mu}$, the exponent contains a term $-2c_N\langle \psi, u\rangle$ that grows linearly with $c_N$, while the other terms like the normal-ordered polynomials remain bounded. This means the exponent diverges to $\pm\infty$ depending on the sign of $\langle \psi, u\rangle$, which suggests the measures are singular.

But I should be more careful here since the $\Phi^4_3$ measure isn't literally just $e^{-V}d\mu_0$, so I need to think through this argument more rigorously.

The Barashkov-Gubinelli construction gives a different perspective: they build the $\Phi^4_3$ measure as the law of a free field plus an adapted drift term obtained from a variational problem, essentially representing it as a tilted Gaussian with a renormalized tilt.

Let me consider whether support properties help here. The $\Phi^4_3$ measure lives on $\mathcal{C}^{-1/2-\varepsilon}(\mathbb{T}^3)$ for any $\varepsilon > 0$, and shifting by a smooth function $\psi$ preserves this regularity, so both measures sit on the same space—but this doesn't immediately tell me whether they're equivalent or singular. I should look at Kakutani's or Feldman's theorem, which give precise equivalence criteria for Gaussian measures.

For the $\Phi^4_3$ measure specifically, the crucial point is the mass renormalization counterterm $\delta m_N^2 :\phi_N^2:$ that diverges as $\delta m_N^2 \to \infty$. When I shift the measure by $\psi$, this counterterm generates a term proportional to $\langle \psi, \phi \rangle$ that blows up, and there's no way to cancel this divergence with other contributions—this is what forces the measures to be singular.

Now I'm setting up the formal argument. The regularized $\Phi^4_3$ measure at finite cutoff $N$ has the interaction potential with the quartic term and the diverging mass counterterm, and I need to track what happens to this structure under the shift transformation. I'm reconsidering the approach—instead of working with the Radon-Nikodym derivative directly, let me try to establish singularity by finding a set where one measure has full mass and the other has zero mass. The challenge is constructing such a set explicitly, so I'm exploring whether a Feldman-Hájek type argument using characteristic functionals might work better, or perhaps examining what happens if the measures were quasi-invariant.

If quasi-invariance held for all smooth perturbations, the measure would need to satisfy an integration by parts formula corresponding to a DLR equation, which would impose constraints incompatible with the $\Phi^4_3$ dynamics. Actually, I think I've been overcomplicating this—the $\Phi^4_3$ measure is a perturbation of a Gaussian, but the mass renormalization means the reference Gaussian isn't the obvious one.

Let me clarify the mass issue: the physical mass is finite, but the bare mass in the formal action contains divergent counterterms that get absorbed into the renormalization. So when I write out the measure formally with the bare mass and interaction, I need to be careful about what's actually finite versus what's a divergence that gets handled through renormalization.

In the rigorous construction, the measure is expressed as an exponential of the normal-ordered interaction and a mass counterterm, applied to the free field measure with physical mass. The key question then becomes whether this measure is quasi-invariant under translations by smooth functions—that is, whether shifting the field by a smooth perturbation gives an equivalent or singular measure. I suspect the answer is no, meaning the measures are actually singular with respect to each other.

The refined argument hinges on how the measure is constructed through regularization. Modern approaches like those by Hairer-Gubinelli-Hof or Barashkov-Gubinelli build the measure as a limit of regularized versions, where each finite regularization level preserves equivalence under shifts, but this equivalence can fail to survive the limit. To determine whether singularity occurs, I'd look at the likelihood ratio between the original and shifted measures—if this ratio diverges in the limit, that signals singularity.

The key observation is that the likelihood ratio contains an exponential term depending on $\delta m_N^2 \langle \psi, \phi\rangle$, and since $\delta m_N^2$ grows without bound while $\langle \psi, \phi\rangle$ remains a non-degenerate random variable, this exponential term drives the ratio to zero or infinity, forcing the limit measures to be singular.

Let me reconsider this more carefully by tracking the Radon-Nikodym derivative at each configuration as $N$ increases, accounting for how the cutoff interaction affects the density ratio.

I should focus on the Gaussian structure underlying $\mu$—specifically, the free field component with its Cameron-Martin space $H^1(\mathbb{T}^3)$—and how the interaction perturbation interacts with the translation by $\psi$.

Actually, I'm recalling that the $\Phi^4_2$ case admits quasi-invariance, but the $\Phi^4_3$ situation is fundamentally different due to mass renormalization effects. I suspect the measures are actually singular with respect to these shifts, and I need to work through why that's the case.

The key insight is that in the interacting theory, shifting by a field configuration doesn't just cost the kinetic energy it would in a free theory—the interaction energy becomes problematic due to renormalization, and this divergence is what breaks quasi-invariance.

Let me work through the actual computation more carefully. I need to expand $V_N(\phi) - V_N(\phi-\psi)$ where $V_N$ includes both the normal-ordered interaction terms and the counterterms, and see exactly how the divergences appear when I account for the shift. Now I'm working through the potential difference by expanding the Wick-ordered terms with the shift, collecting all the contributions from the interaction potential and the mass term, then assembling the full exponent that includes the coupling to the field and the normalization factor. I'm completing the linear term by factoring out the inner product, then recognizing that for large $N$, the field variables approach their limits while the coefficient function becomes problematic—specifically, the mass counterterm $-2\delta m_N^2 \psi$ diverges as $N$ increases, which is the core issue driving the renormalization. So the variance of $\langle f_N, \phi\rangle$ diverges as $\|f_N\|_{H^{-1}} \to \infty$, which means $e^{\langle f_N, \phi\rangle}$ oscillates wildly and prevents convergence to a proper density. The linear term in the exponent diverges, which would block the Radon-Nikodym derivative from converging—though I should check whether the higher-order nonlinear terms like $:\phi^3:\psi$ and $:\phi^2:\psi^2$ might somehow compensate, even though they operate at different orders in $\phi$.

Rather than focusing on pointwise convergence of the density, I should examine whether $\log L_N(\phi)$ converges in distribution or in probability under the base measure or the transformed measure. Another approach is to compute the Hellinger distance between $\mu_N$ and $(T_\psi)_*\mu_N$—if this distance approaches its maximum value of $1$, the limiting measures are mutually singular.

The squared Hellinger distance involves the integral $\int \sqrt{L_N} d\mu_N$, where the log-likelihood ratio is dominated by the linear divergent term $-2\delta m_N^2\langle \psi, \phi\rangle$. This means the exponent $\frac{1}{2}\log L_N$ behaves like $-\delta m_N^2\langle \psi, \phi\rangle$ plus lower-order terms, and under $\mu_N$ (which is approximately $\mu_0$), the inner product $\langle \psi, \phi\rangle$ has an approximately Gaussian distribution.

When I compute the integral of $\exp(-\delta m_N^2\langle \psi, \phi\rangle)$ against this Gaussian measure, I'd expect it to grow like $\exp(\frac{1}{2}(\delta m_N^2)^2 \|\psi\|_{H^{-1}}^2)$, which diverges to infinity rather than vanishing—that suggests I need to reconsider the setup. The Hellinger affinity should be $\int \sqrt{\frac{d(T_\psi)_*\mu_N}{d\mu_N}} d\mu_N$, where the likelihood ratio $L_N$ has the form $\exp(\alpha_N X + \ldots)$ for some random variable $X$.

When I try to evaluate $\int \sqrt{L_N} d\mu_N$ with $\alpha_N \to \infty$, the exponential term $e^{\frac{1}{2}\alpha_N X}$ competes with the Gaussian decay $e^{-X^2/2}$, and the integral doesn't actually go to zero—it involves powers of $\alpha_N^2$. I think I'm overcomplicating this; let me step back and approach it from first principles.

The key insight is that $\mu$ is a probability measure on $\mathcal{C}^{-1/2-\varepsilon}(\mathbb{T}^3)$ supported on the same space as the free field $\mu_0$, but it's not Gaussian itself. The Cameron-Martin theorem tells us that for the free field, translations by $\psi \in H^1(\mathbb{T}^3)$ give equivalent measures, and I need to understand whether the $\Phi^4_3$ measure has a similar quasi-invariance property.

But here's the crucial distinction: unlike the 2D case where the $\Phi^4_2$ measure is absolutely continuous with respect to $\mu_0$ (since only Wick ordering is needed), the 3D situation is more delicate because of the mass renormalization that appears. This suggests the $\Phi^4_3$ measure and $\mu_0$ might be mutually singular, though I need to think through this more carefully given the role of the mass counterterm. Now I'm turning to whether $\mu$ and the pushed-forward measure $(T_\psi)_*\mu$ are equivalent. I'll establish that they're actually mutually singular by working through a rigorous argument using regularized approximations and examining how the divergent counterterms behave under the translation. To check whether the limiting measures are equivalent or singular, I'll look at how a specific observable behaves under each measure. Taking the pairing $\langle \psi, \phi \rangle$ as my test observable, under $\mu$ it has some mean and variance, but under the translated measure $(T_\psi)_*\mu$ it gets shifted by $\|\psi\|_{L^2}^2$. This shift alone won't distinguish the measures though, so I need to think more carefully about what actually separates them.

A single linear functional isn't enough to detect the difference—I need to examine the full infinite-dimensional structure of these measures. Let me go back to computing the formal Radon-Nikodym derivative and check whether that divergent mass counterterm actually creates a singularity.

Working through the regularized log-density ratio, I'm expanding the difference $V_N(\phi) - V_N(\phi-\psi)$ in terms of the nonlinear interactions and mass corrections, then combining this with the linear term to get the full expression for $\log L_N(\phi)$. I'm seeing that the third term diverges because the mass correction term blows up in any Sobolev norm, so I need to reconsider how the expectation behaves under the measure—whether I'm looking at the Hellinger affinity or KL divergence might matter here.

The key insight is that the divergent piece $-2\delta m_N^2\langle \psi_N, \phi\rangle$ is actually a random variable under $\mu_N$, essentially a Gaussian functional of the field multiplied by a divergent constant. Since $\psi_N$ is fixed and smooth, this term has mean of order $\delta m_N^2$ and variance scaling with $(\delta m_N^2)^2$, so the divergence might be controlled by the randomness in how the field couples to it.

Now looking at the full likelihood ratio $\log L_N$: the divergent component dominates in standard deviation while the other interaction terms stay bounded, which means the entire log-likelihood diverges in distribution. For the Hellinger affinity calculation, I need to evaluate $\mathbb{E}_{\mu_N}[\exp(\frac{1}{2}\log L_N)]$, which depends critically on how this divergent Gaussian component behaves under the exponential. I'm realizing the Hellinger affinity is bounded by 1, so my calculation showing it going to infinity must be wrong. Let me reconsider the setup: the Radon-Nikodym derivative $L_N$ satisfies $\int L_N d\mu_N = 1$, and by Jensen's inequality the integral of its square root is also bounded by 1. I need to think through what $L_N(\phi)$ actually represents at each point.

The key insight is that the normalization constants matter—the pushforward measure involves an exponential term with the potential $V_N(\phi - \psi)$ and a normalization factor $Z_N$, along with a Gaussian contribution from the reference measure that includes the term $\langle C^{-1}\psi, \phi\rangle - \frac{1}{2}\|\psi\|_H^2$.

Now I need to compute the Radon-Nikodym derivative by comparing the pushforward of $\mu_N$ under the translation map to $\mu_N$ itself, being careful about how the different normalizations interact. I need to verify that the normalizing constants are actually equal using the Cameron-Martin formula—substituting $\phi = u + \psi$ transforms the integral back to $Z_N$, confirming that $\tilde{Z}_N = Z_N$ despite the apparent shift in the potential.

Now I'm computing the likelihood ratio by dividing the transformed measure by the original, which gives me an expression involving the difference in potentials plus a Cameron-Martin correction term. The log-likelihood ratio simplifies to the potential difference $V_N(\phi) - V_N(\phi-\psi)$ plus the inner product and norm terms from the Radon-Nikodym derivative.

I've expanded that potential difference by computing how the nonlinear and mass terms change when I shift the field by $\psi$, breaking it into contributions from the cubic and quartic interactions as well as the mass term. I'm recognizing that the inner product with $\phi$ can be rewritten using the projection operator properties, and the key insight is isolating the linear term in $\phi$ to identify the effective forcing function $g_N$.

As $N$ increases, this function approaches a limit involving the nonlinear cubic term and the mass correction, but the mass renormalization coefficient diverges, making the $L^2$ norm of $g_N$ blow up like $\delta m_N^2$, which dominates the other contributions.

The inner product $\langle \phi, g_N\rangle$ under the reference measure $\mu_0$ is Gaussian with variance controlled by the covariance operator $C = (m^2-\Delta)^{-1}$, and since $g_N$ is smooth, this variance grows like $(\delta m_N^2)^2$, diverging to infinity. Under the perturbed measure $\mu_N$, the distribution of this inner product changes, and I need to track how this perturbation affects the behavior.

The log-likelihood $\log L_N$ decomposes into a linear term in $\phi$ with diverging variance, plus lower-order polynomial terms (the renormalized $\phi^2$ and $\phi^3$ interactions) that have bounded distributions. The key question is whether $\int L_N^{1/2} d\mu_N$ vanishes, which requires analyzing the exponential of half the log-likelihood under the perturbed measure.

The dominant contribution comes from the linear term $\langle \phi, g_N \rangle$ with its diverging variance, but the interaction terms complicate the calculation. Rather than computing this integral directly, I should look for a criterion that determines when the perturbation becomes negligible.

I'm considering whether Hellinger affinity between $\mu_N$ and $\nu_N$ could tell me about singularity of their weak limits, but this doesn't give a clean answer for general measure sequences—the limit could be equivalent, singular, or something in between.

Let me shift to thinking about this through Girsanov's formula and Nelson's estimates instead.

The $\Phi^4_3$ measure $\mu$ is determined by its Schwinger functions, and if $\mu$ and $(T_\psi)_*\mu$ were equivalent, their one-point functions would need to align, but $(T_\psi)_*\mu$ shifts the mean by $\psi$. This doesn't immediately create a contradiction since both could have well-defined means that differ by $\psi$.

Now I'm looking at the Barashkov-Gubinelli variational formula approach...

In this framework, the partition function is expressed through a variational optimization problem involving a Brownian motion in the Cameron-Martin space and a controlled equation, where the measure emerges as the law of the optimized path. The shift by $\psi$ in this setting corresponds to...

Actually, let me reconsider this more carefully. The question of whether the shifted measure is equivalent to the original measure depends on whether adding $\psi$ to the optimized configuration preserves the measure's structure. But I think I'm overcomplicating this—let me approach it from the constructive field theory angle instead. The $\Phi^4_3$ measure is fundamentally non-Gaussian with non-trivial higher-order correlations, which suggests the answer might hinge on deeper structural properties of the measure itself. the law of $\phi + \psi$ under $\mu$. So if $\tilde{\mu}$ is defined such that $\phi \sim \tilde{\mu}$ when $\phi - \psi \sim \mu$, then $\tilde{\mu} = (T_\psi)_*\mu$, and I'm asking whether $\tilde{\mu}$ and $\mu$ are equivalent. But shifting the field like this doesn't just amount to tilting by an exponential factor—it actually changes the potential itself, which is a more subtle question than I initially framed it.

Let me work through the measure more carefully. The $\Phi^4_3$ measure is formally given by the action functional with kinetic and potential terms, and when I push forward by the translation $T_\psi$, I need to compute how the action transforms under the substitution $u = \phi + \psi$.

Now I'm expanding the action $S(u-\psi)$ to see how the gradient and field terms decompose when I shift the field by $\psi$. I'm working through how the shifted action differs from the original due to nonlinear terms involving products of $u$ and $\psi$, and now I need to consider how mass renormalization counterterms come into play in the renormalized theory.

When I shift the mass counterterm, it produces a linear term in $\psi$ that's multiplied by the divergent counterterm coefficient $\delta m^2 \to \infty$, which creates an infinite linear tilt in the measure—this is the core issue. The ratio of densities under the shift involves an exponent containing this divergent linear term, which is what drives the problem.

I'm becoming convinced the measures are actually singular. Let me try a cleaner approach using the characterization of the $\Phi^4_3$ measure through its equation of motion, which should give a more direct argument.

The key insight is that if the two measures were equivalent, they'd need to satisfy compatible integration by parts formulas, but the shifted measure would have a different structure that creates a contradiction. Though I'm not immediately seeing how to make this fully rigorous.

Let me approach this differently using energy considerations. I'll show the measures are singular by examining how the renormalized energy behaves under the shift—specifically, the Wick-ordered $L^2$ norm squared should have different distributions under the original measure versus the shifted one.

When I expand the energy for $\phi + \psi$, I get the original energy plus cross terms and the norm of $\psi$, but I need to be careful about how Wick ordering actually works here—it subtracts the expectation value, so I should verify whether this decomposition holds correctly when $\psi$ is deterministic. So the integral splits into the Wick-ordered term and a linear shift, but that shift doesn't actually resolve the singularity issue—I'm just moving the problem around. I think I need to step back and try a completely different strategy to establish whether these measures are actually singular or equivalent to each other.

Maybe the measures are equivalent after all. In the $\Phi^4_2$ case they are because the interaction is a bounded perturbation, and even in $\Phi^4_3$ with the divergent counterterm, the measure is still well-defined. The real question is whether shifting by $\psi$ creates a finite or infinite change in the measure—the formal calculation suggests infinite due to the mass counterterm, but that might not be the full story.

Let me approach this through the stochastic quantization equation instead. The $\Phi^4_3$ dynamics involve the Laplacian, mass term, and the Wick-ordered cubic interaction, plus a noise term...

Continuing with the shifted process...

So shifting by $\psi$ gives a different SPDE whose invariant measure would be the pushed-forward version of $\mu$. The real question becomes whether these two measures—the original $\Phi^4_3$ measure and its shifted version—are equivalent or mutually singular.

Looking back at the formal calculation, I think it actually does work out: the measures should be mutually singular. The key insight is that $\mu$ arises as a limit of regularized measures, each absolutely continuous with respect to some reference measure, but this structure breaks down under the shift in a way that makes the measures orthogonal. The Radon-Nikodym derivative completes with the remaining norm term. The critical issue is that the mass counterterm in $V_N$ produces a divergent contribution $-2\delta m_N^2 \langle P_N\psi, \phi\rangle$ as $N \to \infty$, which causes the variance of $L_N^{1/2}$ under the free measure to blow up and drives the Hellinger affinity between the original and shifted measures toward zero.

Let me reconsider the Hellinger affinity calculation more carefully, accounting for the interaction terms. I'll try a different strategy using a generalized energy functional that captures how the mass counterterm couples to the field configuration, treating it as a Gaussian random variable under the free measure to understand the mutual singularity. The dominant term in the log-likelihood ratio is $-2E_N$, which diverges in distribution as $N \to \infty$, causing the likelihood ratio itself to oscillate wildly between 0 and infinity. The key insight is that while other terms in $\log L_N$ remain bounded, the variance of $E_N$ grows without limit, so the overall variance of the log-likelihood diverges—this is the signature of singularity between the two measures.

Now I'm computing the Hellinger affinity by treating $\log L_N$ as approximately normally distributed with mean $a_N$ and variance $\sigma_N^2 \to \infty$. Using the moment-generating function of a normal distribution, the integral simplifies to an exponential term that grows like $e^{\frac{1}{8}\sigma_N^2}$, which diverges as $N \to \infty$.

But wait—this violates the constraint that $\rho_N \leq 1$. The problem is that $\log L_N$ can't actually be Gaussian in the limit, since the normalization constraint $\int L_N d\mu_N = 1$ forces the mean to depend on the variance. If I assume $\log L$ follows a normal distribution with mean $\alpha$ and variance $\sigma^2$, then the constraint $\mathbb{E}[L] = 1$ requires $\alpha = -\sigma^2/2$, which means the mean shifts as the variance grows.

Computing $\mathbb{E}[L^{1/2}]$ under this setup gives $e^{-\sigma^2/8}$, so as $\sigma^2$ diverges, $\rho_N$ decays to zero. This is suggestive of the right behavior, though $\log L_N$ isn't exactly Gaussian. The key insight is that under $\mu_N$, the log-likelihood concentrates around its mean with variance dominated by a divergent linear term.

The variance of $\log L_N$ gets a significant contribution from the quadratic term in $m_N^2$, and I can bound this using the variance of the linear functional $\langle P_N\psi, \phi\rangle$ under $\mu_N$. Since the interaction corrections are controlled by properties of the $\Phi^4_3$ measure, the variance of this functional is essentially the same as under the base measure $\mu_0$ plus bounded perturbations. The variance of the log-likelihood diverges as $\delta m_N^2 \to \infty$, which means the KL divergence between the pushed-forward measure and the original measure also diverges. I'm computing this using the relationship between the expectation of the log-likelihood under each measure and their KL divergence.

Since the expectation of $\log L_N$ under $\mu_N$ is non-positive by Jensen's inequality, and the variance grows without bound, the log-likelihood exhibits increasingly large fluctuations. This suggests the distribution of $\log L_N$ spreads out with a non-positive mean, causing the probability mass of $L_N$ itself to concentrate at the extremes—either near zero or infinity—which is characteristic of singular measures.

Now I'm using the Hellinger affinity to formalize this: the squared Hellinger distance between two equivalent measures relates to the integral of $\sqrt{L}$, and when the variance of $\log L$ diverges, this integral shrinks toward zero, indicating the measures become increasingly singular.

To make this rigorous, I'm trying to establish a bound on $\mathbb{E}[e^{X/2}]$ when $X$ has unit exponential mean and variance $\sigma^2$. Let me check if this holds for a Gaussian case where $X$ is centered to satisfy the constraint.

Actually, I'm not confident this inequality generalizes beyond the Gaussian case—the Gaussian might maximize entropy but I'm uncertain how that connects to bounding this exponential moment. Let me pivot to a different strategy using Cauchy-Schwarz instead, which should give me $\rho_N^2 \leq \int L_N d\mu_N$ times another integral.

That just recovers $\rho_N \leq 1$ though, which I already knew. I should try the second moment method instead—looking at $\int L_N^2 d\mu_N$, which is really the chi-squared divergence between the pushforward measure and the original. This could blow up, so maybe I need something more direct.

Let me think about this differently. If I consider the linear functional $\Lambda(\phi) = \langle \psi, \phi \rangle$, it has some distribution under $\mu$. When I push forward by translation, the distribution just shifts by $\|\psi\|_{L^2}^2$. Since this is a one-dimensional distribution that's typically absolutely continuous, the shift shouldn't create any singularity.

The same holds for any finite collection of linear functionals—they just get translated jointly, which preserves equivalence. So any singularity has to come from the infinite-dimensional structure itself.

Let me try using cylinder set approximations. If I look at finite-dimensional projections onto Fourier modes up to some cutoff $N$, the restricted measures are equivalent since they're related by a smooth finite-dimensional shift. But the question of whether the full measures are equivalent depends on what happens as $N \to \infty$.

I can use a martingale approach here. The likelihood ratios $L_N$ on each finite-dimensional sigma-algebra form a non-negative martingale, and whether they converge determines equivalence on the full space. The martingale $L_N$ converges almost surely to some limit $L_\infty \geq 0$, and the key insight is that $(T_\psi)_*\mu$ is equivalent to $\mu$ precisely when the expectation of $L_\infty$ equals 1, which happens if and only if $L_\infty$ is positive almost surely. This connects to uniform integrability of the martingale—if it fails, then the expectation drops below 1 and the singular part captures the missing mass.

More precisely, absolute continuity holds when $L_N$ converges to $L_\infty$ in $L^1$, while singularity occurs when $L_N$ converges to 0 in $L^1$. In general, the pushforward measure decomposes into absolutely continuous and singular components relative to $\mu$, though establishing a dichotomy would require showing one of these extremes dominates. I'm noticing there's a subtle point here that needs clarification.

The likelihood ratio $L_N$ is defined on the finite-dimensional sigma-algebra generated by the first $N$ Fourier modes, not on the full measure space. When I restrict $\mu$ to the modes $\{\hat{\phi}(k) : |k| \leq N\}$, I get a finite-dimensional distribution, and the shifted measure $(T_\psi)_*\mu$ shifts each mode by the corresponding component of $\psi$.

The likelihood ratio becomes the ratio of the joint densities of these finite-dimensional distributions with respect to Lebesgue measure on the modes. But I need to be careful here—the $\Phi^4_3$ measure is singular with respect to Lebesgue measure on the full space, so I'm really looking at how the finite-dimensional projections behave.

Let me reconsider this through the lens of the Feldman-Hájek theorem. For Gaussian measures, equivalence depends on whether the means differ by a Cameron-Martin element and whether the covariance operators satisfy a Hilbert-Schmidt condition. The $\Phi^4_3$ measure isn't Gaussian itself, but its two-point correlation structure—the effective Gaussian component—might be what determines whether it's equivalent to or singular from the reference measure.

The key insight is that the renormalized propagator $\tilde{C}$ defines a different Cameron-Martin space than the bare covariance, and quasi-invariance of $\mu$ under shifts should follow from this renormalized structure. The physical mass $m_{phys}^2$ incorporates the self-energy corrections, which is where the renormalization becomes essential.

But there's a tension here: the formal Radon-Nikodym derivative calculation suggests a divergence when shifting by smooth functions, yet the physical measure should be quasi-invariant under the appropriate shifts. The resolution is that the physical measure $\mu$ isn't constructed naively from the bare interaction—the counterterms in the renormalized action are specifically designed to cancel divergences, so the divergent term I computed formally shouldn't actually appear in the physical measure.

The real question is which Gaussian reference measure to use. If I compare $\mu$ to the free field with bare mass, they're singular due to mass renormalization. But if I use a Gaussian with the physical mass instead, the $\Phi^4_3$ measure might be absolutely continuous with respect to it—though the physical mass itself is determined by the coupling, creating a circular dependency.

Looking at the actual construction in GRH or BG, the limiting measure $\mu$ is the weak limit of regularized measures $\mu_N$, each absolutely continuous with respect to $\mu_0$. However, the limit itself is singular to $\mu_0$, which I can verify by checking that their two-point functions differ.

The Feldman-Hájek theorem would apply to the Gaussian components—since the physical mass differs from the bare mass, the Gaussian parts are singular, which forces singularity of the full measures. Though $\mu$ itself isn't Gaussian, the singularity of its Gaussian structure is detectable through observables.

Let me refocus on the actual question: whether $\mu$ and $(T_\psi)_*\mu$ are equivalent. I should characterize $\mu$ through its Schwinger functions and correlation structure.

The shifted measure has Schwinger functions that decompose in terms of the original ones and $\psi$—the first moment picks up the shift, the second moment involves both the original correlations and cross-terms with $\psi$, and this pattern continues for higher orders.

Now I'm reconsidering the core question: whether these two measures are equivalent or singular. In quantum field theory, shifting the field by $\psi$ is like introducing an external field, and I need to think about whether the $\Phi^4_3$ measure with different external fields are equivalent or mutually singular. Now I'm setting up the formal computation more carefully, paying attention to the renormalization structure. I need to write out the $\Phi^4_3$ measure with the UV cutoff, specifying the Gaussian base measure and the interaction terms with their normal ordering.

The crucial piece is understanding how the mass counterterm $\sigma_N$ diverges logarithmically as the cutoff is removed—this is what makes the theory renormalizable. With $\psi$ as a smooth test function, I'm about to compute how the pushforward measure transforms under the translation $T_\psi$.

Using Cameron-Martin to handle the Gaussian base measure, I substitute $\phi \to \phi - \psi$ to shift the argument of $f$, which transforms the interaction potential $W_N$ evaluated at the shifted field. I'm working through the pushforward measure under the translation operator—the law of $\phi - \psi$ where $\phi$ follows the Gaussian measure $\mu_C$ is itself Gaussian with mean $-\psi$ and covariance $C$. The Radon-Nikodym derivative gives me the density ratio, which factors into an exponential term involving the inverse covariance applied to $\psi$ and the squared norm of $\psi$ in the Hilbert space. I'm working through the Radon-Nikodym derivative to understand how the measure transforms under the shift. The key insight is that when I integrate with respect to the shifted measure, I need to account for this exponential weight factor involving the norm of $\psi$ and the inner product with $C^{-1}\psi$. we want to integrate $f$ against the pushforward of $\mu_C$ by $u \mapsto u+\psi$... 

Hmm, I'm getting confused with the direction again. Let me just be very explicit.

$\int f(\phi) d\mu_C(\phi-\psi)$ is a shorthand for $\int f d[(u \mapsto u+\psi)_* \mu_C]$. This is the law of $u + \psi$ where $u \sim \mu_C$. So it's $N(\psi, C)$.

Wait, no. If we write $\int g(u) d\mu_C(u) = \int g(\phi) d\mu_C(\phi)$, then the substitution $u = \phi - \psi$ gives:

$\int f(\phi) d\mu_C(\phi - \psi)$ — the notation here is really ambiguous. Let me just apply change of variables directly. Setting $u = \phi + \psi$ so $\phi = u - \psi$, I get $\int f(u) e^{-W_N(u - \psi)} d\mu_C(u - \psi)$. But now I need to figure out what $d\mu_C(u - \psi)$ actually means when $\phi \sim \mu_C = N(0,C)$.

If $\phi \sim N(0,C)$, then $u = \phi + \psi \sim N(\psi, C)$. So I can rewrite the integral using the Radon-Nikodym derivative between the two Gaussians, expressing the $N(\psi, C)$ measure in terms of the reference $N(0,C)$ measure. The Radon-Nikodym derivative involves the precision operator $C^{-1}$ and the shift $\psi$, giving me an exponential factor that depends on the inner product $\langle C^{-1}\psi, u \rangle$ and the squared norm $\|\psi\|_H^2$. I'm deriving the Radon-Nikodym derivative for the pushforward measure under the translation operator, which gives me the likelihood ratio between the shifted and original measures—the key insight being that both measures share the same normalization constant $Z_N$, so it cancels out cleanly. Now I'm working through the logarithm of this likelihood to set up the next calculation.

I need to expand $W_N(u) - W_N(u-\psi)$ where $W_N$ involves fourth and second-order Wick polynomials of the smoothed field $u_N = \rho_N * u$, so I'm substituting $\psi_N = \rho_N * \psi$ and computing the difference of these polynomial terms. I'm completing the Wick expansion and assembling the full log-likelihood expression, which combines the fourth-order and second-order polynomial terms along with the Gaussian prior contributions. The critical issue is identifying which term in this expression creates the problematic behavior I need to address. The remaining linear terms in $u$ are bounded as $N \to \infty$, so I can collect everything into a single coefficient function that multiplies $u$. This coefficient is $-2\sigma_N \rho_N^2 * \psi$ plus the other bounded contributions, which will be crucial for understanding the behavior of the log-likelihood.

The key observation is that the $L^2$ norm of this coefficient grows like $\sigma_N$, which diverges to infinity. This means the linear-in-$u$ part of $\log L_N$ becomes a random variable with unbounded variance, which is the crux of showing singularity between the original and transformed measures.

To establish that $\mu$ and its pushforward under $T_\psi$ are mutually singular, I need to show $\log L_N \to -\infty$ in $\mu$-probability, which is more tractable than directly proving $L_N \to 0$.

But wait—I need to be careful here. Since $\mathbb{E}_\mu[L_N] = 1$ always holds, I can't simply argue that $\log L_N$ goes to $-\infty$ everywhere. Instead, I should show that $L_N$ converges in distribution under $\mu$ to a point mass at zero. Looking at the behavior under $\mu_N$, the log-likelihood has mean bounded above by zero (Jensen's inequality), but its variance grows like $\sigma_N^2 \to \infty$, which drives the concentration toward negative values. the linear term)

For the standard $\Phi^4_3$ measure at weak coupling, the field has zero mean, so $\mathbb{E}_{\mu_N}[\langle h_N, u\rangle] = 0$. The variance of this linear term is then $\langle h_N, G_N h_N\rangle$, where $G_N$ is the covariance operator of $\mu_N$.

I'm uncertain whether the interacting two-point function $G_N$ is bounded below by the free one, but regardless, $G_N$ converges to the two-point function of $\mu$—a positive definite operator with a different mass parameter than the free theory. This means $\langle h_N, G_N h_N\rangle$ grows like $\sigma_N^2 \|\psi\|_{H^{-1}}^2$, which diverges as $N \to \infty$.

The linear term in $\log L_N$ dominates with diverging variance, while the nonlinear terms (the normal-ordered cubic and quadratic interactions) have bounded variance since they converge to well-defined random variables under $\mu$. So the overall variance of $\log L_N$ diverges. Since the expectation is bounded above by zero by Jensen's inequality and the variance blows up, if $\log L_N$ were approximately Gaussian—which it should be since the linear term dominates—it would have mean at most zero and growing variance.

The normalization constraint $\mathbb{E}[L_N] = 1$ forces the mean of $\log L_N$ to be $-\sigma_N^2/2$ where $\sigma_N^2$ is the diverging variance. This means the mean drifts to $-\infty$, so $\log L_N$ concentrates around increasingly negative values, making $L_N \to 0$ in $\mu$-probability and driving the Hellinger affinity between $\mu_N$ and the pushforward measure to zero.

But I need to be careful here—the convergence of the likelihood ratios to zero doesn't automatically mean the limiting measures themselves are singular. The weak limits of $\mu_N$ and $(T_\psi)_*\mu_N$ could still be mutually absolutely continuous. However, if the Hellinger distance between the finite-$N$ measures approaches 1, then by lower semi-continuity of the Hellinger distance under weak convergence, the limiting measures should also be singular.

Actually, wait—I should check whether it's the Hellinger distance or the Hellinger affinity that has the right continuity property. The affinity is upper semi-continuous, so if the affinity goes to 0 for the finite-$N$ measures, then the affinity of the limits is at most 0, which means the measures are singular. I'm second-guessing the representation formula and need to verify the actual semi-continuity property. The key question is whether the Hellinger affinity is upper or lower semi-continuous under weak convergence—I recall it should be lower semi-continuous, meaning $\rho(\mu, \nu) \leq \liminf_n \rho(\mu_n, \nu_n)$, though I should double-check this against what I know about total variation distance. $d_{TV}(\mu, \nu) \leq \liminf_n d_{TV}(\mu_n, \nu_n)$. And $H^2 = 1 - \rho$, so if $\rho$ is upper semi-continuous, then $H^2$ is lower semi-continuous.

Let me work through a concrete example to check this. If $\mu_n = N(0, 1)$ and $\nu_n = N(1/n, 1)$, both sequences converge weakly to $N(0,1)$, so $\rho(\mu_n, \nu_n) \to 1$. Meanwhile $\rho(\mu, \nu) = 1$ since the limits are identical, which is consistent with the inequality.

Now testing another case: $\mu_n = (1-1/n)\delta_0 + (1/n)\delta_n$ and $\nu_n = (1-1/n)\delta_0 + (1/n)\delta_{n+1}$. Here $\mu_n \to \delta_0$ weakly, and I need to see what happens with $\nu_n$ and the correlation coefficient.

For the Gaussian case with $\mu_n = N(0, 1/n)$ and $\nu_n = N(0, 2/n)$, both converge weakly to $\delta_0$. The Bhattacharyya coefficient involves the integral of the geometric mean of the two densities, which I need to compute explicitly. So the Hellinger affinity isn't lower semi-continuous under weak convergence—it jumps from 1 down to 0 in the limit, which means I can't use convergence of the sequence to guarantee convergence of the affinity itself. This breaks my original approach of showing the regularized measures converge and expecting that to imply the limiting measures have zero affinity. I need to rethink this strategy entirely.

Let me go back to basics: to prove $\mu \perp (T_\psi)_*\mu$, I need to construct a measurable set $A$ where $\mu$ puts full mass but $(T_\psi)_*\mu$ puts zero mass. This translates to finding $A$ with $\mu(A) = 1$ and $\mu(A - \psi) = 0$—essentially, a set where $\mu$ concentrates but shifts away from itself under the translation by $\psi$.

The key insight is to use a random variable that's almost surely constant under $\mu$ but changes value when we shift by $\psi$. For Gaussian measures, this works when $\psi$ lies outside the Cameron-Martin space, where the Hilbert norm becomes $\mu$-almost surely infinite but can be renormalized to distinguish the original measure from its shift. I need to adapt this strategy to the $\Phi^4_3$ setting using a renormalized energy or similar quantity that captures the singularity of the shift.

I'm constructing an observable using a weighted sum of Fourier coefficients that converges to a deterministic limit under $\mu$ by a law of large numbers argument. When we shift by $\psi$, the observable converges to a different deterministic value, which would establish singularity of the measures. The shift introduces a cross term between $\phi$ and $\psi$ in the Fourier expansion, plus a term from $\psi$ alone, and the cross term should vanish asymptotically while the $\psi$ contribution determines whether the limits differ.

But with uniform weights, the $\psi$ term also vanishes when $\psi$ has finitely many non-zero Fourier modes, so I need to choose the weight function more carefully—perhaps something like $f(k) = \frac{1}{|k|^2 + m^2}$ that respects the covariance structure. Actually, finding a distinguishing observable this way is proving quite intricate. Let me pivot to using the stochastic quantization perspective instead, where the $\Phi^4_3$ SPDE governs the dynamics.

The SPDE includes the noise term $\sqrt{2}\xi$ and various counterterms needed to renormalize the theory, with the invariant measure being $\mu$. The mass counterterm $\delta m^2 \Phi$ appears in the construction, so the full equation incorporates both the bare mass $m^2$ and the counterterm adjustment, though I need to be careful about how these are properly accounted for in the SPDE formulation. In Hairer's regularity structures framework, the renormalization is handled systematically through the theory itself. For the $\Phi^4_3$ equation, the Wick-ordered nonlinearity and mass counterterm are crucial for well-posedness. Now I'm considering how the invariant measure $\mu$ behaves under field shifts—if I perturb the equilibrium field by some $\psi$, I need to understand how the measure transforms. The formal computation suggests the Radon-Nikodym derivative would involve a term with infinite mass, pointing to singularity, but since the $\Phi^4_3$ measure isn't literally constructed as $e^{-V}d\mu_0$, I need to be more careful about whether this formal argument actually holds. Let me work through a rigorous proof that the measures are indeed singular for any smooth nonzero shift.

The key observation is that under the $\Phi^4_3$ measure, the two-point correlation function $G(x,y) = \mathbb{E}_\mu[\phi(x)\phi(y)]$ has a specific form involving the physical mass and a remainder term, which determines how the field correlations decay.

For the regularized measure $\mu_N$ on the lattice, the two-point function $G_N$ deviates from the free propagator due to the interaction, with the mass shifted by a self-energy correction $\Sigma_N$ that depends on the regularization scale.

In $\Phi^4_3$ theory specifically, this self-energy has a divergent piece $\sigma_N \sim c\lambda^2\log N$ that scales with the cutoff, but the renormalization procedure includes a counterterm in the potential that exactly cancels this divergence. After this cancellation, the two-point function converges to a finite limit with a renormalized physical mass $m_{phys}^2 = m^2 + O(\lambda^2)$.

Now I need to think about how the physical covariance $G = (m_{phys}^2 - \Delta)^{-1}$ relates to the free field covariance $C = (m^2 - \Delta)^{-1}$—they differ because the bare mass gets shifted by the renormalization procedure. Let me clarify the setup more carefully: the free field has a fixed bare mass $m^2$, while the counterterm $\sigma_N$ is adjusted to produce a finite physical mass, so these two covariances are genuinely different objects. The counterterm coefficient $\sigma_N$ itself has a perturbative expansion in powers of the coupling constant, with the leading term proportional to the covariance at zero separation and higher-order corrections involving integrals of covariance products. In three dimensions, the zeroth-order covariance diverges linearly with the cutoff, which drives the divergence structure of the renormalization.

The key insight is that Wick ordering already handles the leading divergence through its subtraction of the quadratic term, so the mass counterterm I'm tracking represents the additional renormalization needed beyond that. The Wick-ordered potential includes this mass counterterm, and when I expand the Wick-ordered quadratic term, the effective mass becomes $6\lambda C_N(0) + \sigma_N$—combining the linear divergence from Wick ordering with the logarithmic correction from second-order perturbation theory.

Now I need to compute how the potential shifts when replacing $\phi$ with $\phi - \psi$, which means expanding the difference between the Wick-ordered quartic and quadratic terms with respect to the covariance $\mu_C$. Now I'm collecting the linear terms in $\phi$ from both the potential shift and the Cameron-Martin contribution, which combine to give the total linear functional that will appear in the exponent.

The key observation is that as $\sigma_N$ grows like $\lambda^2 \log N$, this linear coefficient $g_N$ diverges in $L^2$ norm even though $\psi_N$ converges to a fixed profile $\psi$. Under the measure, this linear functional has zero mean by symmetry but its variance grows without bound, which means the linear term in the log-partition function diverges.

Now I'm computing the Hellinger affinity between the original measure and the translated measure, which reduces to evaluating the expectation of the exponential of the log-likelihood ratio. The log-likelihood decomposes into three terms: two involving Wick-ordered products of the field with the profile, and crucially, the linear term $\langle g_N, \phi\rangle$ which dominates since it has diverging variance.

The key issue is that while $\langle g_N, \phi\rangle$ would be Gaussian under the reference Gaussian measure $\mu_C$, it's actually non-Gaussian under the non-Gaussian measure $\mu_N$, which complicates the moment calculation for the affinity. The change of variables approach is getting messy, so let me step back and try something different. I'm thinking about using the characteristic function or second moment of the log-likelihood ratio instead. Actually, for the $\Phi^4_3$ measure specifically, I should check whether the Cameron-Martin space is trivial—that is, whether the only direction in which we can shift the measure while keeping it mutually absolutely continuous is the zero direction. The $\Phi^4_3$ measure is singular with respect to the free field measure, which suggests this might be the case. I'm reconsidering whether the measures might actually be equivalent for smooth $\psi$ — the $\Phi^4_3$ measure is a well-defined probability measure on distributions, and shifting by a smooth function could be a mild enough perturbation that absolute continuity holds. But the divergent mass counterterm is creating tension with this intuition.

The key issue is that the regularized computation shows a divergent Radon-Nikodym derivative, yet this divergence is part of the renormalization already built into $\mu$ itself. So I need to work directly with the renormalized measure rather than the regularized versions to see if the divergence actually appears in the final answer.

The divergence comes from expanding $\mu$ as a perturbation around the wrong Gaussian—one with bare mass $m$ instead of physical mass $m_{phys}$. If I instead expand around the Gaussian with physical mass $m_{phys}$, the mass counterterm becomes finite and the shift produces a bounded perturbation. Let me set this up properly by defining the Gaussian measure with the correct physical covariance. is the physical mass. If $\mu$ is absolutely continuous with respect to $\mu_{C_{phys}}$, then we can write:
$$d\mu(\phi) = \frac{1}{Z} e^{-\tilde{V}(\phi)} d\mu_{C_{phys}}(\phi)$$

where $\tilde{V}$ is the interaction in the "physical" parametrization. For the $\Phi^4_3$ model, $\tilde{V}$ would be:
$$\tilde{V}(\phi) = \lambda\int :\phi^4:_{C_{phys}} dx + \text{finite counterterms}$$

where $:\cdot:_{C_{phys}}$ is Wick ordering with respect to $C_{phys}$.

If this is the case, then shifting by $\psi$ produces a Radon-Nikodym derivative that combines the change in interaction with the Gaussian shift term. The interaction difference expands as a polynomial in $\psi$, with the leading term linear in $\psi$ and subsequent terms involving higher powers.

Now I'm wondering whether $\mu$ is actually absolutely continuous with respect to the Gaussian measure $\mu_{C_{phys}}$. This hinges on whether the $\Phi^4_3$ measure has the same covariance structure as a Gaussian with physical mass, or whether the self-energy corrections at each order in perturbation theory fundamentally alter the covariance. I suspect the answer is no—the measure likely isn't absolutely continuous with respect to any Gaussian, which relates to deeper questions about Gaussian domination in constructive field theory.

Actually, let me reconsider this more carefully. I think the measures $\mu$ and $(T_\psi)_*\mu$ are mutually singular, and the key is understanding how the non-trivial renormalization in $\Phi^4_3$ works. The measure can be written as an exponential of a potential including a mass counterterm that diverges, and when I push forward through the transformation, this structure changes in a way that makes the measures singular with respect to each other. a measure that, when expressed in terms of $\mu_C$, involves a different exponent:
$$d(T_\psi)_*\mu_N = e^{-V_N(\cdot - \psi) + \langle C^{-1}\psi, \cdot\rangle - \frac{1}{2}\|\psi\|_H^2} d\mu_C$$

3. The ratio $(T_\psi)_*\mu_N / \mu_N$ involves $e^{V_N(\cdot) - V_N(\cdot-\psi) + \langle C^{-1}\psi, \cdot\rangle}$.

4. The exponent has a term $-2\sigma_N \langle \psi, \phi\rangle$ (from the mass counterterm) which diverges, and this divergence can't be eliminated by switching to a different reference Gaussian measure. Even if I use $\mu_{C'}$ with a different mass parameter, the Cameron-Martin contribution and the mass counterterm in $V_N$ both shift, but the combined divergent linear term persists unless the covariance operators satisfy a specific relationship that would require $2\sigma_N = \langle (C^{-1} - (C')^{-1})\psi, \phi\rangle$.

I'm reconsidering the calculation by rewriting everything relative to a different Gaussian $\mu_{C'}$ with covariance $C' = (m'^2 - \Delta)^{-1}$, which changes how the potential $V_N$ decomposes into its quadratic and higher-order parts.

The issue is that without regularization, the expressions involve infinite quantities like $C(0)$ in the continuum limit, so I need to work with a UV cutoff $N$ and express the potential in terms of Fourier modes up to that cutoff, where the Wick ordering and mass term adjustments become well-defined.

Now I'm tracking how the Wick ordering changes between the original and renormalized theories—the difference in normal-ordering constants shifts the coefficient of the $\phi_N^2$ term, which combines with the mass renormalization to give an effective coupling that depends on both $\sigma_N$ and the mass difference $m'^2 - m^2$.

If I choose the renormalized mass to cancel the quadratic divergence by setting $m'^2 = m^2 + 2\sigma_N$, the coefficient vanishes, but now the renormalized mass itself diverges with the cutoff $N$—there's no fixed reference measure that works uniformly across all cutoff scales.

This reveals a fundamental obstruction: the $\Phi^4_3$ measure can't be absolutely continuous with respect to any single Gaussian measure, suggesting the theory is singular in a deep way.

But wait—I should reconsider whether this is actually true. The $\Phi^4_3$ two-point function has the same short-distance singularity as the free field due to renormalization, so maybe a Gaussian with matching UV behavior could serve as a reference measure after all.

Actually, that's not quite right either. The Feldman-Hájek theorem would apply if $\mu$ were Gaussian, but it's not—the $\Phi^4_3$ measure is genuinely nonlinear. So the question of absolute continuity with respect to some Gaussian is actually quite delicate and probably depends on which Gaussian I'm comparing to.

Let me step back and approach this differently. Instead of worrying about absolute continuity, I should directly examine whether I can construct a useful observable that captures the relevant structure.

I'm defining an observable $\Theta_N$ that sums over Fourier modes up to a cutoff, weighted by the Fourier coefficients of some test function $\psi$. When I apply the translation $\phi \mapsto \phi + \psi$, the Fourier coefficients add linearly, so $|\hat{\phi}(k)|^2$ picks up cross terms and a constant shift from $|\hat{\psi}(k)|^2$.

The expression is getting unwieldy, so let me switch to a cleaner observable: just the inner product $\langle \psi, \phi \rangle$. Under the translation, this shifts by exactly $\|\psi\|_{L^2}^2$, which is much simpler to work with.

Since both the original and shifted distributions are continuous, they're equivalent as measures on the real line—so a one-dimensional observable like this won't reveal any singularity. The key insight is that any singularity between these measures must be an infinite-dimensional phenomenon.

For Gaussian measures, I can use the Kakutani product criterion since the Fourier modes are independent. Now I need to think about how this applies to the $\Phi^4_3$ measure specifically.

The modes in $\Phi^4_3$ aren't independent because the quartic interaction couples them together, but I can still work with a formal product structure where each mode $k$ has a Gaussian base measure and the interaction term $V$ couples everything. The shift map acts on each Fourier mode individually, so I need to understand what happens to this coupled system under the transformation.

For the free field without interaction, the modes decouple and each shift is quasi-invariant in the Cameron-Martin sense. Using the Kakutani product criterion, the measure is preserved under the shift if the infinite product of Hellinger affinities $\prod_k \rho_k$ stays positive, where each $\rho_k = \exp(-\frac{1}{2}(|k|^2+m^2)|\hat{\psi}(k)|^2)$ depends on how much the shift perturbs that mode. For smooth $\psi$, the Fourier coefficients decay rapidly, which helps the product converge.

Now for the interacting $\Phi^4_3$ measure, the modes become correlated so the Kakutani criterion doesn't apply directly. But I'm thinking about how the interaction affects the effective quasi-invariance of each mode, particularly through the mass counterterm. The effective variance of mode $k$ at the cutoff scale $N$ gets modified to something like $(|k|^2 + m^2 + 2\sigma_N)^{-1}$, which accounts for the interaction effects.

For each individual mode to satisfy the Cameron-Martin condition, I need $(|k|^2 + m^2 + 2\sigma_N)|\hat{\psi}(k)|^2 < \infty$, which is always satisfied. But when I sum over all modes, I get $\|\psi\|_{H^1}^2 + 2\sigma_N \|\psi\|_{L^2}^2$, and for the Kakutani product to converge with these modified variances, I'd need to check whether this sum remains finite.

The problem is that as $\sigma_N \to \infty$, the term $2\sigma_N\|\psi\|_{L^2}^2$ diverges, causing the Kakutani criterion to fail. This divergence is the signature of the singular measures—the product of Hellinger affinities goes to zero, showing that the measures become mutually singular. While this argument assumes independent modes, which isn't strictly true in the interacting theory, it does capture the essential physics of why the mass counterterm causes the measures to decouple.

Now I'm reconsidering whether a Bogoliubov transformation approach might make this more rigorous.

The key insight is to shift the reference Gaussian measure itself. Instead of comparing to the free Gaussian, I can define a new Gaussian reference $\mu_{C_N}$ with covariance adjusted by the counterterm, so that the $\Phi^4_3$ measure becomes a perturbation around this shifted reference. This way, the divergent counterterm gets absorbed into the reference measure, and I'm left with a finite interaction potential to analyze.

Now I need to check the Cameron-Martin condition under this new reference. For a shift by $\psi$, the Cameron-Martin space becomes $H^1(\mathbb{T}^3)$ with a norm that includes the $\sigma_N$ term from the covariance. For smooth test functions, this norm diverges as $\sigma_N \to \infty$, which means the Cameron-Martin theorem applies and gives me absolute continuity of the shifted measure.

The Radon-Nikodym derivative has an exponential form with a linear term in $\phi$ and a quadratic penalty. That linear term, when viewed as a random variable under $\mu_{C_N}$, is centered with a specific variance determined by the covariance structure.

For the Gaussian shift case, the Cameron-Martin density follows the standard exponential form, and I'm computing the Hellinger affinity by taking the expectation of an exponential functional of this Gaussian random variable.

After simplifying the exponent, I get that the affinity decays exponentially in the squared norm, so as the dimension $N$ grows, the affinity vanishes and the reference measures become mutually singular.

Now I'm turning to the $\Phi^4_3$ measure at finite cutoff, which behaves as a bounded perturbation of the Gaussian reference.

The key insight is that even though the perturbation is bounded, the underlying Gaussian measures themselves become singular under the shift, so I need to analyze whether the interaction term can preserve absolute continuity through the log-likelihood ratio between the shifted and unshifted measures. The Gaussian shift term dominates with variance diverging to infinity under $\mu_{C_N}$, so the log-likelihood ratio's variance blows up and the Hellinger affinity vanishes. But I need to be careful passing to the limit since Hellinger distance isn't semi-continuous under weak convergence, which means I can't just take limits directly.

Let me try a different approach: instead of relying on Hellinger affinity, I'll construct an explicit measurable event that separates the two measures. I'm considering a normalized integral of the Wick-ordered $\phi_N^2$ term against $\psi$, and checking whether its expectation under $\mu$ actually vanishes—though I need to be careful since the zero expectation of $:\phi^2:$ only holds under $\mu_0$, not necessarily under the perturbed measure $\mu$.

Now I'm examining what happens when I expand this observable under the translated measure $(T_\psi)_*\mu$. The key insight is that the Wick-ordered square of $\phi + \psi$ will produce cross terms between $\phi$ and $\psi$, and these cross terms should have different expectations under the two measures, giving me the separation I need.

Let me try a different observable instead—looking at the inner product $\langle \phi, \psi\rangle$ normalized by $\sigma_N^{1/2}$. Under the original measure $\mu$, this should have mean zero by symmetry, and I need to compute its variance to see if it distinguishes the two measures.

Actually, both the original and transformed measures give $Y_N \to 0$ in probability, so this observable doesn't capture the difference either. I need something more sensitive to how the mass renormalization affects the system.

Let me consider a quadratic functional instead—specifically using the operator $A = m^2 - \Delta$ and looking at how it acts on the field.

Computing the variance of this Wick-ordered functional, I get logarithmic growth in dimension 3, which doesn't seem to help distinguish the measures. Let me try a different approach. sum_{|k| \leq N} |\hat{\phi}(k)|^2 - \sum_{|k| \leq N} \frac{1}{|k|^2 + m^2}$$

This is $\int |\phi_N|^2 dx - \mathbb{E}_{\mu_0}[\int |\phi_N|^2 dx] = \int :\phi_N^2: dx$ (the total Wick-ordered square). Under $\mu_0$: $\mathbb{E}[W_N] = 0$ and $\text{Var}(W_N) \sim \sum_{|k| \leq N} \frac{2}{(|k|^2+m^2)^2} \sim \log N$.

Under $\mu_N$ (the $\Phi^4_3$ measure with cutoff), the expectation shifts due to the interaction—I expect $\mathbb{E}_{\mu_N}[W_N] \sim -C\sigma_N$ where $\sigma_N \sim \log N$ accounts for the self-energy correction and the $-\sigma_N:\phi^2:$ counterterm suppressing the expectation, though the variance remains logarithmic. When I push forward to $(T_\psi)_*\mu_N$, I need to evaluate how $W_N$ transforms under the shift $\phi \to \phi + \psi$.

Expanding $W_N(\phi + \psi)$ gives me the original $W_N(\phi)$ plus a linear term $2\langle \phi_N, \psi_N \rangle$ and a quadratic term $\|\psi_N\|^2$. The linear term is random with mean zero and variance order 1, creating a random shift, while the deterministic part $\|\psi_N\|^2$ is finite. This means the two distributions differ by both a random and a fixed displacement.

But since $W_N$ has variance scaling like $\log N$, this shift becomes negligible relative to the spread—the ratio goes to zero as $N$ grows, so the distributions increasingly overlap and this observable can't distinguish the measures either.

The real issue is that individual observables, no matter how complicated, might fail to detect the difference. The singularity between $\mu$ and $(T_\psi)_*\mu$ is fundamentally a global property of the measure itself. For Gaussian measures, the key is the norm $\|\phi\|_H^2$—under the original measure this has one distribution, but under the shifted measure it behaves differently.

Now I'm thinking about whether the $\Phi^4_3$ measure might have a similar structure where some global quantity changes discontinuously under translation, and whether the literature has already established whether this measure is quasi-invariant or singular under such shifts. For the 2D case, the measure is known to be absolutely continuous with respect to the free field, which itself is quasi-invariant...

so that carries over. Let me verify this reasoning by checking what happens to the Radon-Nikodym derivative when composing absolute continuity with quasi-invariance. I need to work out the Radon-Nikodym derivative for the pushed-forward measure. After substituting and applying the change of variables formula, I get that the derivative is the product of the density evaluated at the shifted point and an exponential term involving the covariance operator and the shift direction.

For the specific case of $\Phi^4_2$, I'm computing how the Wick-ordered exponential density transforms under translation, which reduces to finding the difference between the Wick powers of the shifted and original fields—a calculation I've already verified gives well-defined integrals involving lower-order Wick monomials.

Now for $\Phi^4_3$, the situation breaks down because the density would require a divergent counterterm that blows up in the limit, so the measure can't be expressed as a finite density times the reference measure.

The key insight is that even though $\Phi^4_3$ is singular with respect to the Gaussian measure, that doesn't automatically mean the measure and its pushforward under the transformation are singular to each other—they might still be mutually absolutely continuous.

Let me approach this differently by constructing the Radon-Nikodym derivative directly without relying on a Gaussian reference, using the Barashkov-Gubinelli construction.

The $\Phi^4_3$ measure can be decomposed as a Gaussian field plus a controlled stochastic integral determined by an optimal drift that adapts to the field itself. When I shift by $\psi$, I'm adding a constant to this decomposition, so the question becomes whether the law of the shifted field remains equivalent to the original.

By Girsanov's theorem, this equivalence holds if $\psi$ can be absorbed into the drift—that is, if there's an alternative drift $\hat{w}$ producing the same law as the original drift $\hat{v}$. This requires decomposing $\psi$ into a Cameron-Martin component and a drift-compatible component.

Let me step back and think about the actual construction here. In the Barashkov-Gubinelli framework, the process evolves as a linear SDE with a generator $A$ (typically something like $-m^2 + \Delta$), driven by cylindrical Brownian motion and a drift term, and at the terminal time the marginal distribution is $\mu$.

Now, if I want to shift the final configuration by some $\psi$, I can modify the drift accordingly. The key constraint is whether this modified drift lives in the Cameron-Martin space—that is, whether it's square-integrable in time and space. If it is, then by Girsanov's theorem the shift is quasi-invariant with respect to the Wiener measure.

To achieve a final shift of $\psi$, I need to solve for what time-dependent drift modification $\psi'_s$ would produce that shift when integrated against the semigroup $e^{(1-s)A}$.

A constant drift doesn't work cleanly because it would require inverting and exponentiating the operator $A$. A delta function at the final time is tempting but isn't square-integrable. Instead, I can approximate the delta with a narrow pulse—concentrating the drift modification near time $1$ over a small interval $\varepsilon$.

With this approximation, the integral of the exponential weighted by the pulse recovers $\psi$ in the limit, and the $L^2$ norm of the drift stays finite for any positive $\varepsilon$. This means I can achieve the desired shift through a drift modification that satisfies the regularity requirements, and by Girsanov's theorem the change of measure is well-defined.

But now I'm running into a complication—the original drift $\hat{v}$ is adapted to the Brownian motion itself, so applying Girsanov directly gets messy. Let me reconsider the problem from scratch.

I think the key insight is that Barashkov and Gubinelli use a time-reversed or backward construction, possibly through a variational formula or backward SDE. Their approach relies on the Polchinski renormalization group flow, which evolves the effective potential forward in time, and the measure is built from this flow.

The field $\Phi_t$ follows a scale-dependent SDE where the drift $\hat{v}_t$ is optimized via the Boué-Dupuis formula to minimize a certain functional, and at $t = 0$ we recover the target field while at $t = \infty$ all fluctuations vanish. When we shift by $\psi$, this corresponds to modifying $\Phi_0$ in a specific way.

The key question is whether this shifted field has the same distribution as the original. Since $\Phi_0$ decomposes as a Brownian component plus an integral of the optimal drift, the shift by $\psi$ changes this decomposition. If $\psi$ lies in the Cameron-Martin space of the free field (which is $H^1$), then the question hinges on whether the drift integral depends on the shift in a way that preserves the distribution.

By Girsanov's theorem, shifting the Brownian motion requires $\psi$ to be in the Cameron-Martin space of the entire process, not just at a single time point.

Let me step back and use a cleaner approach through the stochastic quantization equation. The $\Phi^4_3$ measure is the invariant distribution of the stochastic quantization dynamics, which evolves according to a specific SPDE involving the Laplacian, a polynomial drift term, a mass counterterm, and space-time white noise.

Now I'm considering what happens when I shift the process by a time-independent perturbation $\psi$, and how the dynamics transform under this shift—specifically how the renormalized nonlinearity behaves when applied to the shifted field.

The key insight is that while Girsanov's theorem tells me the path measures are absolutely continuous (assuming the Novikov condition holds), the invariant measures of these two SDEs with different drifts need not be equivalent. The long-time behavior captured by the invariant measure depends on how the drift affects the stationary distribution, and the Girsanov density might not remain bounded as time goes to infinity.

So I'm concluding that $\mu$ and $(T_\psi)_*\mu$ are actually mutually singular for any nonzero smooth $\psi$. The infinite mass renormalization required by the $\Phi^4_3$ measure creates a fundamental obstruction to quasi-invariance under this transformation. I haven't fully formalized this yet, but I'm working toward a rigorous argument using second-order structure of the measure.

Let me try to make this precise by constructing a separating sequence of events. I'll use regularized approximations $\mu_N$ with UV cutoff, and for each one define a functional that captures the second-order behavior of the field...

Defining the separating sequence...

Actually, I think there's a cleaner argument here. The key insight is that the regularity class of $\phi$ under $\mu$ is $\mathcal{C}^{-1/2-\varepsilon}$ but not $\mathcal{C}^{-1/2+\varepsilon}$ for any $\varepsilon > 0$, and translating by a smooth function $\psi$ preserves this regularity property. So both $\mu$ and $(T_\psi)_*\mu$ have the same regularity structure, which means they can't be mutually singular through a regularity argument alone.

Let me instead use the $\mathbb{Z}_2$ symmetry of the $\Phi^4_3$ measure. The measure is invariant under $\phi \to -\phi$, which means the first moment vanishes everywhere. But under the translated measure $(T_\psi)_*\mu$, the first moment becomes nonzero since we're shifting by $\psi$.

Now I'm looking at the connected two-point function (covariance). For the original measure, this is just $\mathbb{E}_\mu[\phi(x)\phi(y)]$ since the first moments are zero. Under the translated measure, the covariance structure changes in a way that should reveal whether the measures are singular.

Actually, wait—the covariance is the same for both measures. The shift by $\psi$ only affects the mean, not the fluctuations around it. In fact, all the connected correlation functions remain identical, so the two measures have the same shape but different centers. This is analogous to a Gaussian measure shifted by a Cameron-Martin element, where the mean changes but the covariance structure is preserved.

For a Gaussian, such a shift preserves equivalence if and only if the shift lies in the Cameron-Martin space. For non-Gaussian measures, the condition is more subtle, but the intuition is that if $\psi$ belongs to the effective Cameron-Martin space determined by the covariance structure, then the shift should preserve equivalence.

The effective Cameron-Martin space here is determined by the two-point function $G_c$, whose RKHS is the range of $G_c^{1/2}$, which turns out to be $H^1(\mathbb{T}^3)$ with the norm from the physical propagator. Since $\psi$ is smooth, it lies in $H^1$, so it's in the effective Cameron-Martin space. This suggests the measures should be equivalent, but something's not quite right...

The issue is that my formal computation of the Radon-Nikodym derivative used the wrong reference measure—I was computing the ratio relative to $\mu_0$ instead of $\mu$ directly. The divergent mass counterterm that appeared is an artifact of this choice of reference; when working directly with $\mu$, that divergence is already built into the measure's definition since $\mu$ incorporates the mass renormalization. The effective mass in $\mu$ is the physical mass, not the bare mass.

Since the Cameron-Martin space is $H^1$ and smooth functions like $\psi$ lie in this space, the shift should preserve measure equivalence. The formal computation with the Gaussian reference introduces spurious divergences that cancel out when done correctly relative to $\mu$ itself. Looking more carefully at the nonlinear terms—the $:\phi^3:\psi$ and $:\phi^2:\psi^2$ pieces are well-defined under $\mu$, so the only genuinely problematic term is the linear mass counterterm $-2\sigma_N\langle\psi, \phi\rangle$.

I think the key insight is that the Radon-Nikodym derivative can be computed as a limit of the finite-volume derivatives, but this limit might diverge or vanish depending on how we decompose the measure. The issue is that using the Gaussian reference $\mu_0$ as the base measure introduces artifacts, whereas a different decomposition might give a well-defined limit.

Wait, actually I'm overcomplicating this. The Radon-Nikodym derivative $L_N = \frac{d(T_\psi)_*\mu_N}{d\mu_N}$ is intrinsic to the two measures themselves—it doesn't depend on what reference measure I use to compute it. So let me just compute it directly from the densities of $\mu_N$ and its pushforward under $T_\psi$.

The key insight is that $L_N(u) = e^{V_N(u) - V_N(u-\psi)} \cdot \text{CM}(u)$, where the difference in potentials contains a divergent linear term that grows with $\sigma_N$, balanced against the Cameron-Martin correction factor. I'm working through the linear coefficient in the expansion—it's $\langle [m^2 - 2\sigma_N - \Delta]\psi, u\rangle$. Since $\sigma_N$ diverges to infinity, this coefficient blows up, which suggests the partition function behavior is dominated by this divergence.

The key insight is that $L_N$ has an exponent that diverges, so it can't converge to a proper Radon-Nikodym derivative—instead it oscillates wildly between zero and infinity, indicating the limiting measures are singular to each other. Now I need to verify whether the convergence of $\mu_N$ to $\mu$ is strong enough that this non-convergence of $L_N$ actually forces singularity.

I'm trying to formalize this: if $\mu_N$ converges weakly and the log-likelihood ratio has unbounded variance under $\mu_N$, then the pushforward measure and the original measure should be mutually singular. The argument would use Jensen's inequality to show that $L_N$ concentrates near zero and near infinity simultaneously, but I'm realizing the concentration argument needs to be more careful. true. The divergence of $\text{Var}(\log L_N)$ combined with $\mathbb{E}[\log L_N] \leq 0$ doesn't necessarily mean $\log L_N \to -\infty$ in probability.

For example, if $\log L_N \sim \mathcal{N}(-\sigma_N^2/2, \sigma_N^2)$ (which satisfies $\mathbb{E}[e^{\log L_N}] = 1$), then:
$P(\log L_N > 0) = P(Z > \sigma_N/2) \to 0$ where $Z \sim N(0,1)$.
$P(\log L_N < -M) \to 1$ for any fixed $M$.

So $L_N \to 0$ in $\mu_N$-probability. For the non-Gaussian case, the distribution of $\log L_N$ is more complex, but the dominant linear term behaves approximately Gaussian while the higher-order terms remain bounded and don't alter the qualitative behavior. Now I'm checking whether this convergence to zero implies orthogonality between $\mu$ and $(T_\psi)_*\mu$ by considering a lemma about weak convergence of measures and their likelihood ratios.

Let me test this with a concrete example: taking standard normal measures $\mu_N$ and shifted normals $\nu_N$ with shift $a_N \to 0$, both converge to the same limit measure, but I need to examine what happens to their likelihood ratio.

When $a_N$ decreases slowly like $1/\sqrt{N}$, the log-likelihood ratio converges to 1 in probability, so the measures remain mutually absolutely continuous. But if I want $\nu_N$ to converge weakly to $\mu$ while the likelihood ratio vanishes, I need a different construction—perhaps using a mixture of two normals that escape to infinity in opposite directions.

Let me try a simpler discrete example instead: $\mu_N$ uniform on $\{1, \ldots, N\}$ and $\nu_N$ a slightly perturbed version with the same support but different weights. The issue is making the likelihood ratio have large variance while keeping the measures close in the weak topology—this is trickier than I initially thought, and I suspect the lemma might hold under additional regularity conditions like tightness.

But in our specific problem, I have more structure to work with: $\nu_N$ comes from pushing forward $\mu_N$ by the map $T_\psi$, and since $\mu_N \to \mu$ weakly on $\mathcal{D}'(\mathbb{T}^3)$, the pushforwards also converge weakly to $(T_\psi)_*\mu$ by continuity. The challenge is extracting singularity of $\mu$ from the likelihood ratio behavior, so I should explore alternative approaches.

Contiguity might be the key here—if $\mu_N$ and $\nu_N$ aren't contiguous, their weak limits could be mutually singular. By Le Cam's third lemma, contiguity fails precisely when the likelihood ratio $L_N = d\nu_N/d\mu_N$ doesn't converge to a non-degenerate limit under $\mu_N$.

In this problem, $L_N$ contains a divergent linear term in the exponent, so it converges to zero in $\mu_N$-probability rather than to a proper limit. This means the sequences are entirely separated—the total variation distance between $\mu_N$ and $\nu_N$ approaches 2. Combined with weak convergence, this should force the limiting measures to be singular.

If $\mu_N \to \mu$ and $\nu_N \to \nu$ weakly, and the total variation distance between them approaches 2, then $\mu$ and $\nu$ must be singular. The total variation distance is actually not lower semi-continuous under weak convergence, so I need to reconsider the argument here.

Actually, let me work through this more carefully using the definition. For any bounded continuous function $f$ with $|f| \leq 1$, the difference $|\int f d\mu - \int f d\nu|$ is bounded above by the liminf of the total variation distances, and taking the supremum over all such functions gives me the total variation distance between $\mu$ and $\nu$.

But wait—restricting to continuous functions means I'm not actually computing the full total variation distance, which requires the supremum over all measurable functions. So this approach won't directly show that $d_{TV}(\mu, \nu) = 1$.

I need to shift tactics and focus on how specific observables behave under the weak convergence rather than trying to work with the total variation distance directly.

Under $\mu_N$, the observable $\langle h_N, \phi\rangle$ has mean zero and variance scaling like $\sigma_N^2$. But when I apply the translation $(T_\psi)_*\mu_N$, the observable becomes $\langle h_N, \phi + \psi\rangle$, which picks up an additional term $\langle h_N, \psi\rangle$ that diverges to $-\infty$ as $\sigma_N \to \infty$. This means the two measures are pushing mass in fundamentally different directions.

To quantify this divergence, I'm looking at the event $A_N = \{\langle h_N / \sigma_N, \phi\rangle > 0\}$. Under the original measure $\mu_N$, this normalized observable is approximately Gaussian with mean zero, so the probability of this event approaches $1/2$. But under the translated measure $(T_\psi)_*\mu_N$, the mean of the normalized observable shifts dramatically negative, which will drive the probability of $A_N$ toward zero.

However, this approach doesn't quite capture singularity since both probabilities remain bounded away from the extremes. I need to be more strategic about the threshold—instead of fixing it at zero, I should let the threshold $\alpha_N$ depend on $N$ in a way that forces one of the measures to concentrate on the opposite side.

If I set $\alpha_N$ to be a large negative multiple of $\sigma_N$, then under $\mu_N$ the probability of exceeding this threshold approaches 1, while under the pushforward measure, the mean shifts significantly negative, pushing the probability toward 0.

</details>

---

## Response


