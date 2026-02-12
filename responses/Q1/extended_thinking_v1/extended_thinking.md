# Q1 - Extended Thinking

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T19:43:18.841065+00:00
**Temperature:** 1
**Thinking Effort:** max
**Response Hash:** `01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`

---

## Internal Thinking

<details>
<summary>Click to expand thinking process</summary>

Let me think carefully about this problem. We need to determine whether the $\Phi^4_3$ measure $\mu$ on $\mathcal{D}'(\mathbb{T}^3)$ and its translate $T_\psi^* \mu$ are equivalent (mutually absolutely continuous) for a non-zero smooth function $\psi$.

## Background on the $\Phi^4_3$ measure

The $\Phi^4_3$ measure is a probability measure on the space of distributions $\mathcal{D}'(\mathbb{T}^3)$ that is formally given by:

$$d\mu(\phi) = \frac{1}{Z} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda \phi^4 + \alpha \phi^2\right) dx\right) d\mu_0(\phi)$$


where $\mu_0$ is the Gaussian free field on $\mathbb{T}^3$, $\lambda > 0$, and $\alpha \in \mathbb{R}$. The formal expression isn't directly meaningful since the GFF produces distributions rather than functions, making nonlinear expressions like $\phi^4$ ill-defined without proper renormalization through Wick ordering and mass renormalization. The rigorous construction was established by Gubinelli and Hofmanová.

The approach uses paracontrolled distributions to define the measure as a limit of regularized expressions with diverging renormalization constants that cancel the divergences. Now I'm turning to the Cameron-Martin type theorem, which concerns the structure of the Gaussian measure $\mu_0$ on $\mathbb{T}^3$ and its covariance properties.

The Cameron-Martin space for this GFF is the Sobolev space $H^1(\mathbb{T}^3)$ with the appropriate norm. The key insight is that translations by vectors in this space preserve the measure—they're mutually absolutely continuous—while translations outside this space are singular with respect to $\mu_0$.

Since $\psi$ is smooth, it automatically lies in $H^1(\mathbb{T}^3)$, so the translated measure remains equivalent to the original. Now I need to figure out whether this equivalence still holds when we move to the $\Phi^4_3$ measure instead.

For the $\Phi^4_3$ case, I'm reconsidering the relationship between this measure and $\mu_0$. The absolute continuity isn't as straightforward in three dimensions as I initially thought. I need to refocus on the actual question—whether the translated measure $T_\psi^* \mu$ is equivalent to $\mu$, not whether either is absolutely continuous with respect to the free field. The key is understanding how the singular renormalization structure of $\Phi^4_3$ behaves under smooth translations, particularly whether shifting by $\psi$ preserves the null sets of the measure. the Radon-Nikodym derivative when shifting by $\psi$ in the Cameron-Martin space, which gives an exponential factor involving the covariance operator $C = (m^2 - \Delta)^{-1}$ and its inverse applied to $\psi$. So the pushforward measure translates $\mu_0$ by $\psi$, giving $(T_\psi^* \mu_0)(A) = \mu_0(A - \psi)$. By the Cameron-Martin theorem, when $\psi$ lies in the Cameron-Martin space, this translated measure is absolutely continuous with respect to $\mu_0$, and I can express the Radon-Nikodym derivative using an exponential formula involving the operator $(m^2 - \Delta)$.

Actually, let me reconsider this more carefully using the standard Cameron-Martin formulation. For a Gaussian measure with covariance operator $C$, when I translate by an element $h$ in the Cameron-Martin space, the Radon-Nikodym derivative takes the form of an exponential involving the inner product with $h$ and the norm of $h$ in the appropriate space.

For the Gaussian Free Field specifically, the covariance is $(m^2 - \Delta)^{-1}$, which means the Cameron-Martin norm is determined by the inverse square root of the covariance operator—so $\|h\|_{\mathcal{H}} = \|(m^2 - \Delta)^{1/2}h\|_{L^2}$.

Now I'm working through the Radon-Nikodym derivative for the $\Phi^4_3$ measure. The pushforward of the measure under the translation $T_\psi$ gives the law of $\phi + \psi$, and I need to be careful about how the potential term transforms under this shift. I'm completing the Radon-Nikodym derivative calculation by substituting the expressions for the densities, which gives me the ratio of the transformed measure to the original measure in terms of the potential difference and the base measure's transformation properties. But I need to be careful here—this derivation assumes absolute continuity between μ and μ₀, which may not hold in all cases.

Reconsidering the 3D case more carefully: the Φ⁴₃ measure is actually singular with respect to the GFF due to infinite mass renormalization in its construction, which fundamentally changes the measure class. The measure is defined as a limit of absolutely continuous perturbations, but that limit itself may not preserve absolute continuity. So I need to approach this problem differently rather than assuming the standard Radon-Nikodym framework applies directly. In 2D the measure is absolutely continuous with respect to the Gaussian free field, so Cameron-Martin shifts preserve equivalence, but 3D is a completely different story. The $\Phi^4_3$ measure requires renormalization techniques, and I'm recalling the key papers on this—particularly the Barashkov-Gubinelli variational approach to constructing the measure.

The crucial point is that $\Phi^4_3$ is actually singular with respect to the GFF because the renormalization constants diverge, so the Radon-Nikodym derivatives of the approximating measures don't converge in $L^1$. Though I should think more carefully about this—the Barashkov-Gubinelli construction decomposes the measure as the law of the GFF plus a correction term, which suggests there's more subtlety to how the singularity arises.

The infinite mass renormalization in 3D fundamentally alters the covariance structure in a singular way, which is why $\mu$ and $\mu_0$ are mutually singular. But the real question is whether $\mu$ and $T_\psi^* \mu$ can still be equivalent despite both being singular to the reference measure.

The $\Phi^4_3$ measure has translation symmetry in space and the $\mathbb{Z}_2$ flip symmetry, but it's not invariant under constant field shifts because the $\phi^4$ interaction breaks that translation invariance in field space. So I need to determine whether the stronger property of mutual absolute continuity holds between $\mu$ and its transformed version.

Let me reconsider whether these measures might actually be singular. The $\Phi^4_3$ measure lives on distributions with Besov regularity around $-1/2 - \varepsilon$, and shifting by a smooth function preserves this regularity, so both $\mu$ and $T_\psi^* \mu$ have the same support. That means I can't use a support argument to show singularity. I should approach this differently, perhaps by looking at what Feldman's classical result tells us about this situation.

For Gaussian measures, there's a dichotomy—they're either equivalent or singular—but the $\Phi^4_3$ measure is non-Gaussian, so that doesn't directly apply. The real question seems to connect to quasi-invariance properties and the stochastic quantization dynamics that generate this measure. Let me think about the $\Phi^4_3$ stochastic quantization equation and what it reveals about how the measure behaves under perturbations.

The measure $\mu$ is invariant under this dynamics, but if I shift by some function $\psi$, the renormalized $:\phi^3:$ term gets distorted in a way that can't be captured by a simple Radon-Nikodym derivative—the renormalization introduces singular contributions that make the shifted measure fundamentally incompatible with the original. I'm starting to think the measures are actually mutually singular rather than equivalent. To make this rigorous, I'd need to look at regularized versions of the measure and track how the renormalization constants diverge as I remove the cutoff. The cubic term $\phi_\varepsilon^3 \psi_\varepsilon$ creates the main issue—when $\varepsilon \to 0$, the renormalization of $\phi^3$ generates divergences that couple to $\psi$. Looking at how the potential shifts under perturbation, the difference $V_\varepsilon(\phi + \psi) - V_\varepsilon(\phi)$ involves these problematic cross terms, and the counterterm adjustments don't fully cancel them away.

The key is applying Wick renormalization to handle the divergent expectation values. The cubic term decomposes into its normal-ordered part plus a correction involving $\mathbb{E}[\phi_\varepsilon^2]$, which scales with the cutoff and creates additional renormalization requirements that depend on $\psi$. The mass renormalization constant involves the second binomial coefficient times $\lambda$ and the expected value of $\phi_\varepsilon^2$, plus higher-order corrections. In the standard $\Phi^4_3$ construction, the potential includes both a quartic term and a quadratic counter-term with coefficients that depend on the cutoff scale $\varepsilon$ and the field's second moment.

The divergence structure is clear: $a_\varepsilon$ scales like $\varepsilon^{-1}$ while $b_\varepsilon$ has a logarithmic divergence, though the exact form depends on how I'm regularizing. To compute the Radon-Nikodym derivative between the shifted measure and the original, I need to look at how the potential changes under the Cameron-Martin shift, which introduces problematic terms in the quartic interaction.

The cubic term $\int :\phi_\varepsilon^3: \psi_\varepsilon \, dx$ is actually manageable—Wick ordering handles the divergence and the smoothness of $\psi$ ensures convergence. But the linear term $12\lambda a_\varepsilon \int \phi_\varepsilon \psi_\varepsilon dx$ is the real issue since it diverges as $\varepsilon \to 0$ and can't simply be absorbed into a mass renormalization.

Wait, I see it now—the mass counterterm with $c_\varepsilon = 6\lambda a_\varepsilon$ is precisely designed to cancel this divergence, so the two contributions should balance out.

Now I need to look at the quartic term $6\lambda \int \phi_\varepsilon^2 \psi_\varepsilon^2 \, dx$ and figure out what renormalization it requires.

Using the normal ordering decomposition $\phi_\varepsilon^2 = :\phi_\varepsilon^2: + a_\varepsilon$, I can split this into a convergent piece involving the normal-ordered product and a divergent piece proportional to $a_\varepsilon$. The normal-ordered part stays finite, but the $6\lambda a_\varepsilon \int \psi_\varepsilon^2 \, dx$ term diverges and will need a counterterm to cancel it.

The counterterm $c_\varepsilon \int \psi_\varepsilon^2 \, dx$ is designed to absorb exactly this divergence, and both the divergent piece and the counterterm are constants that get absorbed into the partition function normalization. The remaining interaction terms involving $\phi_\varepsilon \psi_\varepsilon^3$ and $\psi_\varepsilon^4$ are well-defined, so I can now write down the log Radon-Nikodym derivative.

But wait, I'm second-guessing the signs and how the Cameron-Martin term enters here. Let me reconsider this calculation more carefully, because the algebra is getting tangled.

Actually, I think I should step back and look at this from a different angle. Rather than grinding through all these technical details, let me ask whether the measures are even mutually singular in the first place—though I'm not entirely confident that's the right conclusion either.

The 2D case is cleaner: the Wick-ordered $:\phi^4:$ is a well-defined random variable under the GFF, so the measure is absolutely continuous with respect to it, and for smooth $\psi$ I can construct an explicit Radon-Nikodym derivative showing $T_\psi^* \mu \sim \mu$. But in 3D, the renormalization needed for the measure means it's singular with respect to the GFF, which raises the question of whether quasi-invariance still holds. The real issue is whether I can even define the Radon-Nikodym derivative in this setting.

I'm recalling that there are actually known results about quasi-invariance for $\Phi^4_3$, and I suspect the measures might be equivalent under smooth shifts. But I need to be careful here—even if $\mu$ is singular to the GFF, it's still possible that $\mu$ and $T_\psi^* \mu$ are mutually absolutely continuous with each other.

Let me approach this through the Barashkov-Gubinelli variational characterization instead. They showed that the $\Phi^4_3$ measure can be understood as arising from a Girsanov-type transformation applied to the GFF, where the measure is the law of the GFF plus a deterministic correction term determined by a variational problem.

More specifically, using the Boué-Dupuis formula, the $\Phi^4_3$ measure is the law of $\Phi = X + I$, where $X$ is the GFF living in $\mathcal{C}^{-1/2-\varepsilon}$ and $I$ is an interaction term that depends on $X$ through a stochastic PDE. The key question is whether a shift by $\psi$ can be absorbed into a modification of the interaction term $I$, which would depend on what Sobolev space $I$ actually lives in.

Now I'm thinking about this differently—looking at the support of the measure itself. Since the $\Phi^4_3$ measure is supported on $\mathcal{C}^{-1/2-\varepsilon}$ just like the GFF, and adding a smooth function to any distribution in that space keeps it in that space, the supports of $\mu$ and its shifted version are actually the same. So I can't immediately rule out equivalence based on support alone.

But stepping back, I suspect the measures are actually mutually singular, not equivalent. The key is that the $\Phi^4_3$ measure has a particular internal structure—samples decompose into a free field component and something more regular—and shifting by $\psi$ breaks this decomposition in a detectable way. Let me work through the simpler $\Phi^4_2$ case first to build intuition, since that measure is absolutely continuous with respect to the GFF.

For the 2D case, the Wick-ordered $\phi^4$ interaction is well-defined under the base measure, so the Radon-Nikodym derivative between the shifted and original measures can be computed explicitly using the difference in Wick products plus a Cameron-Martin correction factor. This makes the measures equivalent in 2D.

In 3D, things break down fundamentally—the $\Phi^4_3$ measure is believed to be singular with respect to the Gaussian free field, though I'm uncertain whether this has been fully proven rigorously. Even setting that aside, the question of whether the measure is invariant under smooth translations is a separate issue. The Boué-Dupuis formula appears in the Barashkov-Gubinelli construction of the $\Phi^4_3$ measure, which might provide a path forward for understanding these invariance properties. ional formula. The key idea is that the $\Phi^4_3$ measure can be written as:

$$\mu = \text{Law}(X + Y)$$

where $X$ is the GFF and $Y$ is a random variable (depending on $X$) that lives in a more regular space.

If $Y$ lives in $H^{1-\varepsilon}$ (or some Sobolev space of positive regularity) $\mu$-a.s., then:

$T_\psi^* \mu = \text{Law}(X + Y + \psi)$

Since $\psi$ is smooth, we can write $X + Y + \psi = X + (Y + \psi)$, and $Y + \psi$ still lives in the same regularity space as $Y$. The question is whether the law of $(X, Y + \psi)$ is equivalent to the law of $(X, Y)$, but this isn't obvious since $Y$ depends on $X$ through the variational problem.

Let me shift perspective and think about this through stochastic quantization instead. The $\Phi^4_3$ measure is the invariant measure of the stochastic PDE with a Laplacian, mass term, renormalized cubic nonlinearity, and space-time white noise forcing. When I substitute $\phi = u + \psi$ for fixed $\psi$, the equation transforms into a new PDE for $u$.

The Wick-ordered cubic term expands when I shift by $\psi$, but I need to be careful about how Wick ordering is defined with respect to the underlying Gaussian free field—the shift affects the definition of these products. I see that when $\psi$ is deterministic, contractions only involve $\phi$, so the Wick ordering expands cleanly—terms with fewer $\phi$ factors lose their ordering notation since there's nothing to contract. Let me work through the pattern for cubic and quartic cases to see how this generalizes.

Actually, wait—the real issue with $\Phi^4_3$ is more fundamental. Even $:\phi^4:$ itself isn't integrable with respect to $\mu_0$ in three dimensions, which is why the measure can't be absolutely continuous with respect to $\mu_0$. But the fact that Gubinelli-Hofmanová constructed this measure rigorously suggests the formal expression does make sense once we apply proper renormalization.

Let me approach this from another angle. If I define a renormalized observable for the $\Phi^4_3$ measure—something like the integrated field $\langle \phi, f \rangle_{\text{ren}}$—can I actually detect whether there's been a shift in the measure?

When I shift $\phi$ by some $\psi$, the observable shifts additively by $\langle \psi, f \rangle$. The distribution of $\langle \phi, f \rangle$ under $\mu$ gets translated by this amount under the shifted measure $T_\psi^* \mu$. To make the measures singular, I'd need an observable whose distribution under $\mu$ is purely singular with no continuous component. But typically $\langle \phi, f \rangle$ has a density under $\mu$ by Malliavin calculus arguments, so this approach doesn't immediately work.

This feels like a deep question at the frontier of constructive QFT. I'm recalling work by Albeverio, Kondratiev, Röckner and others on quasi-invariance of the $\Phi^4_2$ measure under shifts—for $\Phi^4_3$ the situation is more subtle. The $\Phi^4_3$ measure is formally given by the renormalized potential, and I need to think carefully about how the pushforward behaves under these shifts.

Now I'm working through the Radon-Nikodym derivative of the shifted measure relative to the original, which involves comparing the renormalized potentials at shifted and unshifted points, along with the Radon-Nikodym derivative of the base measure under the shift.

The key insight is that if the difference in renormalized potentials is a well-defined, almost surely finite random variable, then the measures become equivalent. For the 2D case with the quartic interaction, I'm checking whether this renormalized potential is indeed well-defined under the base measure.

In 2D, the renormalized potential lives in $L^p$ for all finite $p$, and the difference between shifted versions can be computed explicitly through Wick expansion, so the measures are equivalent. But in 3D, the renormalized potential itself diverges under the base measure—the exponential factor doesn't have finite $L^1$ norm—which blocks this direct approach. However, the difference between shifted potentials might still be manageable even if the individual potentials aren't.

Now I'm setting up the detailed computation by defining the regularized potential with the counterterm structure, where the coefficient includes both the quadratic divergence and the logarithmic piece. second-order renormalization constant.

Let me clarify the renormalization more carefully. The $\Phi^4_3$ potential decomposes into the Wick-ordered quartic term plus mass renormalization, where the mass counterterm diverges logarithmically depending on the convention used. In the standard approach, I need to account for both the first-order and second-order contributions to the mass renormalization from the coupling constant. Now I need to compute the difference $V_\varepsilon(\phi) - V_\varepsilon(\phi - \psi)$ where $\psi$ is smooth and gets regularized to $\psi_\varepsilon$. Expanding this out, I get a difference of fourth-order and second-order polynomial terms in the fields, with the second-order coefficient depending on the divergent constant $c_\varepsilon$. Now I'm computing the difference in the potential functionals by expanding the fourth and second power terms, then applying Wick ordering to handle the $\phi_\varepsilon$ correlations. I'm working through the renormalization terms, collecting the contributions from the normal-ordered products and their associated counterterms to isolate the divergent pieces that need to be canceled. I notice the $12\lambda C_\varepsilon^{(1)} \int \phi_\varepsilon \psi_\varepsilon dx$ terms cancel out, which simplifies the expression significantly. After collecting the remaining terms, I'm left with the key contributions from the cubic and quartic interactions.

Now the crucial question is whether $\int :\phi_\varepsilon^3: \psi_\varepsilon \, dx$ actually converges as $\varepsilon \to 0$. In three dimensions, the Wick-ordered cube is a distribution, and I need to understand its regularity. Since the Gaussian free field lives in $\mathcal{C}^{-1/2-\delta}$ for any $\delta > 0$, this constrains what I can say about the convergence.

Let me work through the regularity of Wick-ordered powers more carefully. For $:\phi^2:$ and $:\phi^3:$ on $\mathbb{T}^3$, I can compute their Hölder exponents using paraproduct estimates—$:\phi^2:$ lands in $\mathcal{C}^{-1-\delta}$ and $:\phi^3:$ in $\mathcal{C}^{-3/2-\delta}$. The general pattern for $:\phi^k:$ depends on the dimension and involves the scaling $-k(d/2 - 1)$ plus corrections.

Now I'm checking whether these regularities actually make sense for distributions—specifically, whether $:\phi^3: \in \mathcal{C}^{-3/2-\delta}$ can be paired with test functions, which requires the sum of regularities to be positive. }^{-3/2-\delta}$, and since $\psi$ is smooth it belongs to $\mathcal{C}^s$ for any $s > 0$. For the pairing to be well-defined between distributions on the torus, I need the sum of regularities to exceed $-3$, which means $-3/2 - \delta + s > -3$—this is always satisfied for any positive $s$.

More precisely, pairing $f \in \mathcal{C}^{-\alpha}$ with $g \in \mathcal{C}^\beta$ requires $\beta > \alpha$, so I need $s > 3/2 + \delta$. Since $\psi$ is smooth, this condition holds without issue, and the pairing $\langle :\phi^3:, \psi \rangle$ is well-defined.

Now I'm checking convergence of the regularized integrals. The term $\int :\phi_\varepsilon^3: \psi_\varepsilon dx$ converges to the pairing as $\varepsilon \to 0$, and similarly $\int :\phi_\varepsilon^2: \psi_\varepsilon^2 dx$ converges since $:\phi^2: \in \mathcal{C}^{-1-\delta}$ pairs nicely with the smooth function $\psi^2$. The term $\int \phi_\varepsilon \psi_\varepsilon^3 dx$ also converges. But I need to handle the counterterm $2\lambda^2 C_\varepsilon^{(2)}$ carefully—this is where the divergence appears.

The issue is that $C_\varepsilon^{(2)} \to \infty$ logarithmically while $\int \phi_\varepsilon \psi_\varepsilon dx$ converges to a well-defined random variable, so the product $2\lambda^2 C_\varepsilon^{(2)} \langle \phi, \psi \rangle$ diverges. This divergent term appears linearly in the functional $V_\varepsilon(\phi) - V_\varepsilon(\phi - \psi)$, and when I exponentiate it, I need to see how this affects the renormalization.

Under the GFF, $\langle \phi, \psi \rangle$ is Gaussian with mean 0 and variance $\|\psi\|_{H^{-1}}^2$. The exponential $e^{c_\varepsilon \langle \phi, \psi \rangle}$ with $c_\varepsilon \to \infty$ blows up—its expectation grows like $e^{c_\varepsilon^2 \sigma^2/2}$, which diverges, so there's no meaningful limit here.

But the Radon-Nikodym derivative also includes a Cameron-Martin factor with a fixed coefficient, not a diverging one, so that doesn't resolve the problem with the $C_\varepsilon^{(2)}$ term. Let me reconsider the normalization more carefully.

The Radon-Nikodym derivative should account for how the potential shifts under the translation and how the base measure transforms, with appropriate partition function ratios. The issue is that $V_{\text{ren}}$ itself isn't a well-defined random variable under $\mu_0$ since the $\Phi^4_3$ measure is constructed as a limit, making the individual terms in the Radon-Nikodym derivative problematic.

I need to think about this differently. The $\Phi^4_3$ measure is built as a limit of regularized measures $\mu_\varepsilon$ that are absolutely continuous with respect to $\mu_0$. For each fixed $\varepsilon$, the translation $T_\psi^* \mu_\varepsilon$ remains equivalent to $\mu_\varepsilon$ since both are perturbations of the same base measure. The real question is whether this equivalence survives when I take the limit as $\varepsilon \to 0$—specifically, whether the Radon-Nikodym derivatives converge appropriately.

Looking at the explicit form of the derivative, it involves an exponential factor with the difference in potential energies plus a Cameron-Martin correction term. The key is understanding how the potential difference $V_\varepsilon(\phi) - V_\varepsilon(\phi - \psi)$ behaves in the limit, which appears to involve a fourth-order interaction term. I need to reconsider the Cameron-Martin shift more carefully—the sign matters here. When I translate the measure by $\psi$, I'm looking at how the density changes under this shift, and I need to account for both the linear term and the quadratic correction that comes from the Radon-Nikodym derivative. I'm working through the Radon-Nikodym derivative formula using the abstract Wiener space framework, where the covariance operator is $C = (m^2 - \Delta)^{-1}$, so its inverse is $m^2 - \Delta$, and for smooth test functions $h$ the derivative should involve applying this operator to $h$ in the inner product. Now I'm computing the log Radon-Nikodym derivative of the pushed-forward measure, which involves the potential difference and the operator term. From my earlier work, I can express the potential difference in terms of the normal-ordered fields and their pairings with $\psi$. The divergent coefficient $-2\lambda^2 C_\varepsilon^{(2)}$ appears as a linear functional in $\phi$, which when exponentiated gives an exponential martingale-type term. The challenge is that under the interacting $\Phi^4_3$ measure, $\langle \psi, \phi \rangle$ isn't Gaussian, so computing the exponential moment isn't straightforward.

The real issue is that as $\varepsilon \to 0$, the coefficient $C_\varepsilon^{(2)} \to \infty$ while $\langle \psi, \phi \rangle$ maintains a fixed non-degenerate distribution, causing the exponential to oscillate wildly without converging. I need to check whether this divergence could be canceled by the normalization constant in the Radon-Nikodym derivative.

The normalization constant $K_\varepsilon$ is determined by requiring $\int R_\varepsilon d\mu_\varepsilon = 1$, which means $e^{K_\varepsilon}$ equals the reciprocal of the integral of the unnormalized exponential. The problem is that the exponential $\exp(-2\lambda^2 C_\varepsilon^{(2)} \langle \psi, \phi \rangle)$ grows unboundedly as $\varepsilon \to 0$, and this growth can't be absorbed by any finite normalization constant. The expression simplifies to a Gaussian density in the inner product $\langle \psi, \phi \rangle$ where the mean drifts toward $\pm\infty$ as $\varepsilon \to 0$, causing the probability mass to concentrate on a set of vanishing measure.

Actually, I'm overcomplicating this. The divergent term in the Radon-Nikodym derivative acts like an infinite translation of a Gaussian, which naturally produces singular measures—so the shifted measure $T_\psi^* \mu_\varepsilon$ and the original $\mu_\varepsilon$ become increasingly singular to each other as $\varepsilon \to 0$.

To see this more clearly, I can look at just the one-dimensional projection $t = \langle \psi, \phi \rangle$. Under $T_\psi^* \mu_\varepsilon$, this variable gets shifted by $\|\psi\|_{L^2}^2$, so its distribution becomes a translated version of what it was under $\mu_\varepsilon$.

If $\nu_\varepsilon$ converges to some non-degenerate limit, then the shifted version converges too, and they're just shifts of each other. But actually, this projection approach won't directly establish singularity—I need a measurable set where one measure gives full mass and the other gives zero.

The key insight is that for any smooth test function, the one-dimensional projections under both measures are smooth distributions that differ only by a shift. Since smooth distributions with full support on $\mathbb{R}$ are equivalent under translation, the projections themselves are equivalent. This means I can't use the projections to prove singularity of the full measures.

So maybe the measures are actually equivalent after all. Let me reconsider the earlier calculation—the problematic divergent term might be avoidable if I rewrite the Radon-Nikodym derivative differently. The key is recognizing that the $\Phi^4_3$ measure can be decomposed as a Gaussian with a renormalized mass (shifted from $m^2$ to $m^2 + \delta m^2$) plus a non-Gaussian perturbation.

Instead of using the original reference measure with covariance $(m^2 - \Delta)^{-1}$, I can shift to a different reference Gaussian with the renormalized mass built in, so the divergence gets absorbed into the measure definition itself rather than appearing explicitly in the Radon-Nikodym derivative.

But wait, that creates a new problem—the reference measure's covariance would blow up as the cutoff is removed, collapsing to zero, which doesn't give a sensible limit.

Let me step back and reconsider. Actually, I should check whether the second-order renormalization constant in the $\Phi^4_3$ theory is logarithmically divergent rather than power-law divergent. For the two-loop contribution to the mass renormalization, I need to compute the expectation of the field squared under the Gaussian measure. Looking at the standard renormalization approach, the first-order term diverges like $\varepsilon^{-1}$ from Wick renormalization, while the second-order contribution only diverges logarithmically as $\log(1/\varepsilon)$ from mass renormalization. So the problematic term in the Radon-Nikodym derivative scales like $\lambda^2 \log(1/\varepsilon)$, which is weaker than the first-order divergence but still blows up as I take the cutoff to zero.

When I exponentiate this term, it becomes $\varepsilon^{2\lambda^2 \langle \psi, \phi \rangle}$, which either vanishes or diverges depending on the sign of the inner product. The real issue is that the expectation of this exponential factor isn't integrable—the integral over the inner product doesn't converge, which suggests the measure change itself might be singular. Looking at this from a different angle—the key question is whether the $\Phi^4_3$ measure is actually singular with respect to the GFF. Based on work by Barashkov-Gubinelli and Gubinelli-Hofmanová, the standard understanding is that the $\Phi^4_3$ measure is singular with respect to $\mu_0$, meaning absolute continuity doesn't hold.

The culprit is mass renormalization: the interacting measure has an effective mass that differs from the free mass by an infinite amount, causing the two-point functions to have fundamentally different short-distance asymptotics. When I look at how $\mathbb{E}_\mu[\phi(x)\phi(y)] - \mathbb{E}_{\mu_0}[\phi(x)\phi(y)]$ behaves as $|x-y| \to 0$, the divergent renormalized self-energy shows the measures disagree on short-distance structure in a way that signals singularity.

That said, whether $\mu$ and $\mu_0$ are singular or absolutely continuous turns out to be somewhat beside the point for what I'm actually trying to determine.

The real question is how $\mu$ relates to $T_\psi^* \mu$. Looking at the structural properties of the $\Phi^4_3$ measure itself, I should use the fact that it has $\mathbb{Z}_2$ symmetry under $\phi \mapsto -\phi$ from the $\phi^4$ interaction.

This means $\mu$ has zero mean—$\mathbb{E}_\mu[\langle f, \phi \rangle] = 0$ for any test function. But when I shift by $\psi$, the translated measure $T_\psi^* \mu$ (the law of $\phi + \psi$) has mean $\langle f, \psi \rangle$, which breaks that symmetry. So they're definitely different measures, though this alone doesn't tell me whether they're singular to each other.

Actually, thinking about it more carefully: the shift preserves the covariance structure, much like how a Cameron-Martin shift works for Gaussian measures. Two Gaussians with different means but the same covariance are equivalent, not singular. So maybe these measures are equivalent after all, and I need to look more carefully at what's actually divergent in the computation.

The Radon-Nikodym derivative relative to the approximating measures has this divergent term, but those approximating measures themselves are changing with $\varepsilon$. Perhaps I should stop thinking about this through the lens of Radon-Nikodym derivatives with respect to the approximations and instead consider the properties of the limiting measure directly.

There's likely a cleaner perspective here: the $\Phi^4_3$ measure is the unique invariant measure of the stochastic quantization PDE...

Now I'm setting up the shifted dynamics where $\phi = u + \psi$, so $u$ evolves according to a modified equation that incorporates the shift. The key is expanding the nonlinearity in terms of the shifted variable and seeing how the coupling between $u$ and $\psi$ manifests in the dynamics. : + 3:u^2:\psi + 3u\psi^2 + \psi^3$$

Since $\psi$ is deterministic, the Wick ordering only applies to the $u$ factors—the contractions can't involve $\psi$. So the terms with at most one factor of $u$ don't need ordering, and I get the expansion where $:u\psi^2: = u\psi^2$ and $:\psi^3: = \psi^3$ trivially.

Now I'm substituting this back into the equation for $u$ and collecting terms. The key is to group the linear part in $u$ separately from the nonlinear Wick-ordered terms, which gives me an effective mass term $(m^2 + 12\lambda\psi^2)$ that depends on $\psi$, plus the remaining nonlinear and noise contributions.

The modified equation has some structural differences from the original—the $x$-dependent mass perturbation is manageable since $\psi$ is smooth and bounded, but the appearance of the Wick product $:u^2:\psi$ introduces the same regularity challenges as the original cubic term. Now I'm wondering whether this modified system admits a unique invariant measure and whether it corresponds to the shifted distribution $T_{-\psi}^* \mu$ that would arise if $\phi$ solves the original stochastic quantization and we set $u = \phi - \psi$.

If $\phi$ starts with distribution $\mu$ and remains invariant under the original dynamics, then $u(t) = \phi(t) - \psi$ automatically satisfies the modified SPDE and has distribution $T_{-\psi}^* \mu$ for all times. So that shifted measure is definitely invariant for the modified equation. The real question becomes whether $T_{-\psi}^* \mu$ is absolutely continuous with respect to $\mu$—or equivalently, whether the translation by $\psi$ preserves absolute continuity. This reformulation in terms of dynamics is suggestive, but I'm not immediately seeing how it resolves the absolute continuity question. Let me try a more direct approach instead.

I want to dig into the actual structure of the $\Phi^4_3$ measure itself. The Barashkov-Gubinelli construction represents the measure as the law of a field decomposed into a Gaussian part and a nonlinear correction, where the correction lives in a more regular Sobolev space than the full field. I need to think more carefully about exactly how this decomposition works and what it tells us about absolute continuity under translations. use the Bouè-Dupuis variational formula to express:

$$-\log Z = \inf_{w \in \mathbb{H}_a} \mathbb{E}\left[\frac{1}{2}\int_0^1 |w_t|^2 dt + F\left(X + \int_0^1 P_{1-t} w_t dt\right)\right]$$

where $X$ is the GFF, $F$ is the (renormalized) $\Phi^4$ functional, and the infimum is over adapted drift processes. The optimizer $w^*$ gives the $\Phi^4_3$ measure as the law of $X + \int_0^1 P_{1-t} w^*_t dt$.

The key insight is that the $\Phi^4_3$ sample decomposes into the rough GFF component $X$ (living in $\mathcal{C}^{-1/2-\delta}$) plus a smoother correction $Y = \int_0^1 P_{1-t} w^*_t dt$ in some Sobolev space. When I shift by a smooth function $\psi$, the resulting measure is the law of $X + (Y + \psi)$, and since both $Y$ and $\psi$ are regular, their sum stays in the same Sobolev regularity class.

For equivalence between $\mu$ and the shifted measure $T_\psi^* \mu$, I need the joint distributions of $(X, Y)$ and $(X, Y + \psi)$ to be equivalent after projecting to the full field. The challenge is that $Y$ depends on $X$ through the stochastic control problem in a nonlinear way, so equivalence really hinges on whether the map $X \mapsto Y$ is regular enough that shifting $Y$ by $\psi$ preserves the measure class.

Actually, I think the real obstruction comes from the mass renormalization in 3D—the effective two-point function of the $\Phi^4_3$ measure differs from the free field by an infinite renormalization that's baked into the measure structure. But wait, a deterministic shift shouldn't change the covariance, only the mean, so maybe the measures could still be equivalent. I'm oscillating on this and need to think through the singularity argument more carefully.

The key insight is that I can decompose the measure into low-frequency and high-frequency components, where the interaction primarily affects the smooth part while the rough part stays essentially Gaussian. Since $\psi$ is smooth, it only shifts the low-frequency sector, leaving the high-frequency part untouched.

If I can show the conditional distribution of the low frequencies given the high frequencies is absolutely continuous under both measures, then shifting by $\psi$ preserves equivalence—the conditional law of the smooth part under the shift remains equivalent to the original since it's a finite-dimensional measure with a positive density. This would establish that $\mu$ and $T_\psi^* \mu$ are equivalent.

However, the decomposition itself isn't rigorous in this setting.

Let me go back and examine that divergent term more carefully. I found $-2\lambda^2 C_\varepsilon^{(2)} \langle \psi, \phi \rangle$ appearing in the Radon-Nikodym derivative, but I need to verify whether this is the correct normalization. The issue is understanding what $C_\varepsilon^{(2)}$ actually represents in the mass renormalization formula for $\Phi^4_3$.

The renormalization structure depends heavily on the scheme I'm using. Let me work with the standard formulation where the renormalized potential involves normal-ordered terms: the quartic interaction gets corrected by subtracting off the divergent contractions, and the mass counterterm absorbs the remaining divergences. The normal-ordered quartic operator removes the leading divergence, leaving subleading terms that need to be handled carefully. I'm working through the renormalization of the effective potential by choosing the mass counterterm to cancel the divergent sunset diagram contribution, then reconsidering the notation to use a cleaner convention for the measure. I'm applying the shift formula for Wick products to expand $:(\phi_\varepsilon - \psi_\varepsilon)^4:$ as a binomial sum, using the fact that Wick ordering preserves this expansion structure when constants are involved.

For the quadratic case, I need to be careful about which terms get Wick-ordered—the $\phi_\varepsilon$ terms do, but $\psi_\varepsilon$ is deterministic so it doesn't, giving me $:\phi_\varepsilon^2: - 2\phi_\varepsilon \psi_\varepsilon + \psi_\varepsilon^2$.

Now I'm recalling that Wick products are defined relative to a Gaussian measure, and for a centered Gaussian variable with variance $\sigma^2$, they follow a specific pattern where higher powers involve subtracting out the moments—like $:X^2: = X^2 - \sigma^2$ and $:X^4: = X^4 - 6\sigma^2 X^2 + 3\sigma^4$. When I shift by a constant $c$, the Wick product structure changes in a way I need to work out carefully.

The key insight is that Wick products satisfy a binomial formula: $:(X+c)^n: = \sum_{k=0}^n \binom{n}{k} :X^k: c^{n-k}$, which means deterministic shifts distribute nicely through the product. Let me verify this works for the quadratic case to make sure I have the right formula.

Now I'm applying this to expand $:(\phi_\varepsilon - \psi_\varepsilon)^4:$ using the binomial theorem with Wick products, which gives me the cross terms with binomial coefficients. Now I'm expanding the difference in potentials by applying the binomial theorem to extract the leading terms, then reorganizing everything as inner products with the field $\psi_\varepsilon$ to set up the variational analysis. The other terms converge nicely as $\varepsilon \to 0$, but there's a critical issue: the $2\delta_\varepsilon \langle \phi, \psi \rangle$ term diverges because $\delta_\varepsilon \to \infty$ while the inner product remains bounded. The divergent piece $e^{2\delta_\varepsilon \langle \phi, \psi \rangle}$ with $\delta_\varepsilon \to \infty$ is the core problem—I need to figure out whether this can be absorbed through renormalization like we do for the $\Phi^4_3$ measure itself, or if the divergence actually cancels with other terms I'm missing. Let me trace through the full Radon-Nikodym derivative more carefully.

Looking at the exponential factor, I have the potential difference $V_\varepsilon(\phi) - V_\varepsilon(\phi - \psi)$ plus the Gaussian shift contribution $\langle (m^2 - \Delta)\psi, \phi \rangle$ and the self-energy term. The issue is that both the Cameron-Martin term and the divergent piece from the potential are linear in $\phi$, but they have different coefficients—one is fixed at $m^2$ while the other blows up with $\delta_\varepsilon$.

Actually, I think this is pointing to mass renormalization. In $\Phi^4_3$ theory, the bare mass gets shifted by a counterterm, so $m_{\text{bare}}^2 = m^2 + \delta m^2$ where the counterterm diverges as $\delta_\varepsilon \to \infty$. Let me reconsider the standard formulation where the bare action includes the kinetic term and mass term...

Now I'm setting up the measure by splitting the action into a free Gaussian part with physical mass $m^2$ and an interaction potential, which lets me handle the divergences more carefully. I'm setting the mass counterterm $\delta m_\varepsilon^2 = -6\lambda C_\varepsilon^{(1)} - \beta_\varepsilon$ to absorb the divergence, leaving a logarithmically divergent second-order correction $\beta_\varepsilon \sim c\lambda^2 \log(1/\varepsilon)$ that still needs to be handled through the Wick ordering decomposition.

Now I'm computing the potential difference $V_\varepsilon(\phi) - V_\varepsilon(\phi-\psi)$ by expanding the normal-ordered terms, which gives contributions from both the quartic and quadratic interactions... The divergence coefficient $\beta_\varepsilon$ grows like $\lambda^2 \log(1/\varepsilon)$, and when combined with the Cameron-Martin term, the linear part of the exponent becomes $\langle [(m^2 - \Delta)\psi - \beta_\varepsilon \psi + 4\lambda\psi^3], \phi \rangle$. The $-\beta_\varepsilon$ term diverges, so I need to figure out whether this is a fundamental obstruction or if the $\Phi^4_3$ measure has been constructed in a way that handles this.

If the measure was defined with a specific physical mass that absorbs the renormalization, then shifting the mass in the Cameron-Martin term would just correspond to a different physical mass—a different $\Phi^4_3$ measure altogether. But actually, the Cameron-Martin space of the $\Phi^4_3$ measure is singular relative to the GFF, so trying to compute the Radon-Nikodym derivative through the GFF might be the wrong approach.

Let me test this with a concrete observable instead—looking at what happens to $\langle \psi, \phi \rangle$ under the measure $\mu$ and its pushforward.

Under $\mu$, this observable has mean zero by the $\mathbb{Z}_2$ symmetry of the $\Phi^4$ measure. Under the translated measure, the observable shifts by $\|\psi\|_2^2$, so its distribution gets translated accordingly.

The $\Phi^4$ measure should have a smooth density on $\mathbb{R}$ by Malliavin calculus, which means any two translations of it are mutually absolutely continuous. So this particular observable has equivalent marginals under both measures, but that's not enough to establish equivalence of the full measures themselves.

I think the key is to use stochastic quantization and Girsanov's theorem. The $\Phi^4_3$ measure arises as the invariant distribution of a stochastic PDE involving the Laplacian, mass term, and a nonlinear drift.

When I shift the field by a constant $\psi$, the drift changes in a specific way—the nonlinear term creates a difference between the shifted and unshifted dynamics that I need to analyze carefully. I'm realizing the core issue: $:u^2:\psi$ is a distribution rather than a proper function, which creates problems for applying standard Girsanov theory since the drift needs to satisfy integrability conditions like being in $L^2$. The drift in an SPDE is supposed to be a space-time function, but here it's genuinely distributional, which breaks the usual framework. distribution). The Girsanov theorem for SPDEs requires:

$$\exp\left(-\frac{1}{2}\int_0^T \|b(u_t)\|_{L^2}^2 dt - \int_0^T \langle b(u_t), dW_t \rangle\right) \in L^1$$

But $b(u)$ involves $:u^2:$ which is a distribution (not in $L^2$), so $\|b(u)\|_{L^2}^2 = \infty$ a.s. The Girsanov theorem doesn't apply!

This is consistent with the idea that the measures are singular. The Girsanov approach fails because the drift is too singular.

Though actually, the Girsanov approach failing doesn't necessarily prove the measures are singular—it just means this particular method can't establish equivalence. Let me think more carefully. The $:u^2:\psi$ term is genuinely problematic for Girsanov since $:u^2:$ is a distribution in 3D with infinite $L^2$-norm, making the Girsanov exponential degenerate. This strongly suggests the measures are singular. But I should also consider the noise structure—the cylindrical Brownian motion has spatial regularity around $-3/2 - \delta$, and the Girsanov formula depends on how the drift couples with this noise. product $\langle b(u_t), dW_t \rangle$ which is:

$$\langle b(u_t), dW_t \rangle_{L^2} = \text{sum over Fourier modes of } b \cdot dW$$

For this to be well-defined as a stochastic integral, $b(u_t)$ needs to be in $L^2$ (spatially) at each time. But $b$ contains the term $:u^2:\psi$ which is in $\mathcal{C}^{-1-\delta}$ (not in $L^2$ for $d=3$, since we'd need it to be in $H^0 = L^2$, but it's only in $H^{-1-\delta}$).

Let me trace through the regularity more carefully. The Wick-ordered term $:u^2:$ lives in $\mathcal{C}^{-1-\delta}$ on $\mathbb{T}^3$, and by Sobolev embedding this sits inside a much rougher Sobolev space—far below $L^2$. So multiplying by $\psi$ doesn't help; the product $:u^2:\psi$ remains in a negative Sobolev space, making it unsuitable for the $L^2$ inner product needed in the stochastic integral. So multiplying by a smooth function preserves the distribution's regularity, giving me $:u^2:\psi \in C^{-1-\delta}$. Looking at the Fourier coefficients on the 3-torus, they grow like $|k|^{1+\delta}$, which means the $L^2$ norm diverges—the sum $\sum_k |k|^{2(1+\delta)}$ blows up in three dimensions. This tells me that $:u^2:\psi$ isn't in $L^2(\mathbb{T}^3)$ almost surely, so the standard Girsanov theorem can't be applied here.

The conclusion I'm reaching is that $\mu$ and $T_\psi^* \mu$ are mutually singular for any nonzero smooth $\psi$. The Radon-Nikodym derivative would involve a divergent linear term $e^{-\beta_\varepsilon \langle \psi, \phi \rangle}$ where $\beta_\varepsilon \to \infty$, and no renormalization can fix this divergence.

Now I'm working through a rigorous proof. For the regularized measures $\mu_\varepsilon$, they're equivalent at each $\varepsilon$, but the log Radon-Nikodym derivative contains cubic and quadratic terms in the normal-ordered fields that diverge as $\varepsilon \to 0$.

I'm getting tangled in the details here—let me step back and use a cleaner approach via the Feldman-Hajek criterion instead, which directly compares Gaussian measures.

</details>

---

## Response


