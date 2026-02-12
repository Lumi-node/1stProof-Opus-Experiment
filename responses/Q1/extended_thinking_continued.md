# Q1 - Extended Thinking Continued

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-12T03:04:59.284025+00:00
**Temperature:** 1
**Thinking Effort:** max
**Response Hash:** `9907c831baafcd8f7f00690fd42eff76723b9c08daeb94f43792f0854267b139`

---

## Internal Thinking

<details>
<summary>Click to expand thinking process</summary>

Let me think carefully about this problem. We need to determine whether the $\Phi^4_3$ measure $\mu$ on $\mathcal{D}'(\mathbb{T}^3)$ and its translate $T_\psi^* \mu$ are equivalent (mutually absolutely continuous) for a smooth, non-zero function $\psi: \mathbb{T}^3 \to \mathbb{R}$.

**Background on the $\Phi^4_3$ measure:**

The $\Phi^4_3$ measure is a probability measure on $\mathcal{D}'(\mathbb{T}^3)$ formally written as:


$$d\mu(\phi) = \frac{1}{Z} \exp\left(-\int_{\mathbb{T}^3} \left(\lambda \phi^4 + \alpha \phi^2\right) dx\right) d\mu_0(\phi)$$

where $\mu_0$ is the Gaussian free field (GFF) on $\mathbb{T}^3$ with covariance $(m^2 - \Delta)^{-1}$ for some mass $m > 0$, $\lambda > 0$ is a coupling constant, and $\alpha$ is a renormalization constant. The measure is constructed through a careful renormalization procedure to make the exponential well-defined on the space of distributions.

The rigorous construction was achieved by Gubinelli-Hofmanová and Barashkov-Gubinelli, with the measure living on Besov spaces $\mathcal{C}^{-1/2-\epsilon}(\mathbb{T}^3)$. Now I'm thinking about the Cameron-Martin theorem for this model—specifically, what happens when we translate the measure by elements in the Cameron-Martin space of the underlying GFF.

For the free field, translating by smooth functions preserves the measure up to equivalence, but the $\Phi^4_3$ interaction complicates this. The key issue is that the interacting measure isn't absolutely continuous with respect to the GFF due to the infinite renormalization counterterms, so the quasi-invariance property doesn't automatically carry over. Bouée-Dupuis variational formula. Now I'm trying to pin down whether $\Phi^4_3$ is actually singular with respect to the GFF—I know it's absolutely continuous in 2D after Wick ordering, but in 3D the situation is different, and I'm recalling that Barashkov and Gubinelli's work does establish singularity.

The key issue is that the renormalized measure involves not just Wick ordering but also a divergent mass counterterm, which makes the resulting measure singular to the GFF. Let me work through the formal structure more carefully: the density would involve an exponential of the interaction potential with both the Wick-ordered quartic term and a logarithmically divergent mass renormalization...

Actually, I'm realizing the subtlety here—after proper renormalization, the $\Phi^4_3$ measure should be absolutely continuous with respect to $\mu_0$, at least on finite-dimensional $\sigma$-algebras, though I need to check whether the Radon-Nikodym derivative is integrable. The modern constructions by Gubinelli-Hofmanová and Barashkov-Gubinelli do successfully build this measure, so the renormalization procedure must resolve the divergence issues.

But now I'm second-guessing myself on the singularity question—I believe there's a result showing $\Phi^4_3$ is actually singular with respect to the GFF, possibly from Oh-Okamoto-Tolomeo or Hairer-Xu, though I should verify which authors proved this. Let me think through the support properties of the measure to clarify this.

Both the GFF and $\Phi^4_3$ live in the same Hölder regularity class on $\mathbb{T}^3$, and since smooth translations preserve this regularity, the support structure alone doesn't distinguish them. The singularity must come from something deeper—likely the Feldman-Hájek theorem or related results about absolute continuity of Gaussian measures.

Let me reconsider what the question is really asking: whether $\mu$ and its translate under a smooth shift $\psi$ are equivalent measures. For Gaussian measures, the Cameron-Martin theorem characterizes exactly which shifts preserve absolute continuity, but for non-Gaussian measures like $\Phi^4_3$, this becomes much more delicate.

Looking at the simpler $\Phi^4_2$ case first: the measure there is absolutely continuous with respect to the GFF, with a density involving the exponential of the renormalized $\phi^4$ interaction. When I shift $\phi$ by a smooth function $\psi$, I need to understand how this density transforms.

The Gaussian part transforms nicely by Cameron-Martin—shifting by $\psi \in H^1$ preserves absolute continuity. For the interaction term, expanding $(\phi + \psi)^4$ under the normal ordering produces extra terms involving $\psi$, and since $\psi$ is smooth, these are all well-defined. So $\Phi^4_2$ is indeed quasi-invariant under smooth shifts.

For $\Phi^4_3$, the renormalization becomes much more involved, and I need to think carefully about whether the same quasi-invariance property holds when the interaction is more singular.

Actually, I'm starting to suspect that $\mu$ and the shifted measure $(T_\psi)_*\mu$ might be mutually singular for any non-zero smooth $\psi$—but that seems too strong. Let me reconsider what's really happening here.

The key issue is that $\Phi^4_3$ isn't absolutely continuous with respect to the free field measure due to the infinite mass renormalization. In the regularized construction, we're exponentiating a term that includes both the interaction and a counterterm that diverges as we remove the cutoff. I'm realizing there's a cleaner approach here. The key insight is that the $\Phi^4_3$ measure and the free field are mutually singular—this is a known result in the literature. If the interacting measure is singular with respect to the Gaussian free field, while the free field measure is quasi-invariant under the flow, then the interaction fundamentally breaks the quasi-invariance property.

Let me approach this differently through the Gibbs structure. If $\mu$ and its translate $(T_\psi)_*\mu$ were equivalent, there would need to be an explicit Radon-Nikodym derivative relating them. For the $\Phi^4_3$ measure with its formal density involving the interaction term, I need to examine whether this derivative can exist given the singular relationship between the measures.

The Cameron-Martin part of the translation is well-behaved, but the exponential ratio $e^{V(u) - V(u-\psi)}$ arising from the potential difference becomes problematic—the nonlinear interaction terms create a divergence that prevents equivalence. involves terms like:
$$V(u) - V(u-\psi) = \int \lambda(u^4 - (u-\psi)^4) dx + \ldots = \int \lambda(4u^3\psi - 6u^2\psi^2 + 4u\psi^3 - \psi^4) dx + \ldots$$

The problematic term is $\int u^3 \psi \, dx$ since $u$ is a distribution in $\mathcal{C}^{-1/2-\epsilon}$, and $u^3$ is not well-defined (even after renormalization, $:u^3:$ is problematic as a distribution in 3D).

Actually, in $\Phi^4_3$ theory the Wick powers $:u^k:$ for $k \leq 3$ can be defined as distributions with appropriate renormalization, and integrating them against smooth test functions should work out. The key question is whether the $\Phi^4_3$ measure and its translate under the shift $\psi$ are mutually singular, which I suspect they are given the specific regularity structure of the measure. The Cameron-Martin space for the free field is $H^1(\mathbb{T}^3)$, and while the Gaussian measure $\mu_0$ is quasi-invariant under shifts by elements of $H$, the $\Phi^4_3$ measure $\mu$ is singular with respect to $\mu_0$ due to the infinite renormalization involved. This singularity means I can't simply apply the standard quasi-invariance argument—I need to check whether $\mu$ itself is quasi-invariant under these shifts, which requires understanding the structure of the renormalized measure more carefully. The mass renormalization diverges logarithmically in three dimensions, which means the covariance structure changes by an infinite amount—by the Feldman-Hájek theorem, this would make Gaussian measures singular, but the $\Phi^4_3$ measure itself isn't Gaussian. Let me approach this differently through stochastic quantization: the $\Phi^4_3$ measure is the invariant distribution of a stochastic PDE with space-time white noise forcing, where the nonlinear term involves normal-ordered $\phi^3$ interactions.

Now, if I shift the field by a time-independent perturbation $\psi$, the equation picks up a deterministic drift term from $\Delta\psi - m^2\psi$, while the normal-ordered cubic term $:(\phi+\psi)^3:$ gets modified in a way that depends on how the renormalization interacts with this shift. I'm realizing that Girsanov's theorem addresses path-space measures rather than the invariant measure directly—what I really need is to understand the stationary distribution. Let me try a different angle using the variational characterization from Barashkov and Gubinelli's construction of $\Phi^4_3$, where the measure arises as the law of a shifted GFF through a specific optimization problem, though I'm still working through the exact formulation. The Cameron-Martin term is well-defined since $C^{-1}\psi$ is smooth and pairs nicely with $\phi$ in the appropriate space. For the interaction difference, I need to work through the Wick-ordered terms comparing $:\phi^4:$ with $:(\phi-\psi)^4:$ after renormalization.

Since $\psi$ is deterministic, the Wick ordering with respect to the base Gaussian measure $\mu_0$ gives me a specific expansion for $:(\phi - \psi)^4:$ in terms of $:\phi^k:$ and powers of $\psi$, which I can use to compute the interaction difference carefully. + 6:\phi^2:\psi^2 - 4:\phi:\psi^3 + \psi^4$

Because Wick ordering only affects the stochastic part, and $\psi$ is deterministic. Let me be more careful here. Wick ordering $:f(X):$ for a Gaussian random variable $X$ subtracts the appropriate expectations. For $:(\phi-\psi)^k:$ where $\psi$ is deterministic, I expand $(\phi-\psi)^k$ and Wick-order each power of $\phi$:

$:(\phi-\psi)^4: = \sum_{j=0}^{4} \binom{4}{j} :\phi^j: (-\psi)^{4-j}$

This works because Wick polynomials correspond to Hermite polynomials, and when I shift the variable by a constant, the binomial expansion with Wick-ordered terms applies directly. Since $\psi$ is just a fixed smooth function, the fourth Wick power of $\phi - \psi$ is computed by treating $\psi$ as a constant shift and applying Wick ordering only to the random fluctuations in $\phi$. Working through the algebra, I'm expanding the difference and collecting terms with Wick-ordered operators, but the expression is getting unwieldy with all the covariance corrections mixed in—I should switch to a cleaner approach.

Now I'm applying the multinomial expansion directly to the Wick-ordered polynomials, which gives me a much more systematic way to compute the difference between $:\phi^4:$ and $:(\phi-\psi)^4:$ by expanding the latter as a binomial series and subtracting term by term.

But wait—I need to reconsider whether this multinomial property actually holds when $\psi$ is deterministic. The Wick ordering is fundamentally tied to the Gaussian structure of $\phi$, so I should verify this more carefully using the Hermite polynomial definition, where the Wick-ordered powers are expressed through the probabilist's Hermite polynomials scaled by the variance. So the Hermite polynomial identity does work out through the generating function approach. That means I can apply the binomial expansion to the Wick-ordered expression, giving me $:(X-c)^n: = \sum_{k=0}^n \binom{n}{k} :X^k: (-c)^{n-k}$. Now I'm working through the specific case of $:\phi^4: - :(\phi-\psi)^4:$ and expanding it using this identity to get the difference in terms of Wick-ordered products.

In the $\Phi^4_3$ setting, I need to be careful about how to interpret these Wick powers since $\phi$ is actually a distribution rather than a function. The Wick-ordered powers up to degree 3 can be rigorously defined as distributions on the torus using renormalization techniques. The renormalized interaction includes the $:\phi^4:$ term along with a mass counterterm and a constant energy shift, and I'm now looking at how the interaction changes when I shift the field by $\psi$.

For the difference $V(\phi) - V(\phi - \psi)$, I need to expand both the quartic and quadratic Wick-ordered terms. The key is computing how $:\phi^2:$ changes under this shift—it becomes $:\phi^2: - :(\phi-\psi)^2:$, which simplifies to $2:\phi:\psi - \psi^2$ after carefully handling the Wick ordering. The full difference then involves contributions from both the $\lambda$ coupling and the mass renormalization term, giving me a combination of higher-order Wick products weighted by $\psi$. I'm identifying the key term $\int :\phi^3: \psi \, dx$ and checking its regularity—in 3D, the Wick-ordered cubic is a distribution in $\mathcal{C}^{-3/2-\epsilon}$, so pairing it with the smooth test function $\psi$ gives a well-defined distributional quantity. The same reasoning applies to the other terms.

Now I'm verifying that all components of $V(\phi) - V(\phi-\psi)$ are well-defined as distributions, which would suggest the Radon-Nikodym derivative exists and the measures are equivalent. But I'm realizing the renormalization procedure in $\Phi^4_3$ is more intricate than just Wick ordering alone.

The $\Phi^4_3$ measure itself comes from a limiting construction, so any formal Radon-Nikodym derivative would also need to be justified through that same limiting procedure. Let me step back and think about whether $\Phi^4_3$ is actually absolutely continuous with respect to the GFF in the first place—this might be the crux of the issue. I recall that Barashkov and Gubinelli's construction uses the Boué-Dupuis formula, which could shed light on the measure's relationship to the GFF.

Actually, I'm now remembering that $\Phi^4_3$ is singular with respect to the GFF, and the singularity arises from mass renormalization. Let me approach this by looking at the regularized measures and how they relate to each other through their Radon-Nikodym derivatives, which should clarify what happens in the limit.

The key insight is that the infinite mass renormalization—where $\delta m_N^2 \to \infty$—fundamentally alters the field's covariance at short distances. By the Feldman-Hájek theorem, if the covariance modification corresponds to a non-Hilbert-Schmidt operator, the resulting measures become singular. For $\Phi^4_3$, this infinite renormalization means the effective two-point function diverges from the GFF's, establishing the singularity.

Now I'm constructing a rigorous argument using Fourier modes: under the free measure $\mu_0$, each mode $\hat{\phi}(k)$ is Gaussian with variance $1/(|k|^2 + m^2)$, so summing the squared modes up to a cutoff $N$ gives an expectation that grows linearly with $N$ in three dimensions. For the interacting measure $\mu$ from $\Phi^4_3$, this same observable behaves differently, which will demonstrate the measures are mutually singular.

But wait—I'm realizing the two-point function actually has the same leading behavior in both cases, just with logarithmic corrections, so this approach might not directly establish singularity. Let me think about this differently: in two dimensions, $\Phi^4_2$ is absolutely continuous with respect to the GFF because the normal-ordered interaction is a well-defined random variable, but in three dimensions the situation changes fundamentally since the interaction term becomes more singular.

The renormalized interaction in dimension three requires infinite counterterms, which raises the question of whether the resulting measure is absolutely continuous or singular with respect to the GFF. I'm going to argue that they're actually singular to each other. The key is looking at the approximating measures with densities given by the exponential of the renormalized potential—if the full measure were absolutely continuous, then the Radon-Nikodym derivatives would need to converge in a certain sense, but I suspect they diverge instead.

The problem is that the counterterm coefficient diverges to infinity as we remove the cutoff, which forces the measure to concentrate on configurations where the Wick-ordered kinetic energy is extremely small—an event that becomes increasingly unlikely under the reference measure. The variance of this quantity under the GFF grows in a way that's incompatible with the diverging counterterm, suggesting the measures become mutually singular.

Actually, I need to reconsider this more carefully. The Wick-ordered field squared can take negative values since the ordering subtracts off the divergent vacuum expectation, so the sign of the counterterm coefficient is crucial. In $\Phi^4_3$, the mass counterterm is actually negative from the second-order perturbative correction, which means the exponential factor becomes $e^{+|\delta m_N^2| \int :\phi_N^2: dx}$ with the coefficient growing to infinity. The exponential weight $e^{-\lambda \int :\phi_N^4: dx + c_N \int :\phi_N^2: dx}$ shows that the counterterm increasingly favors configurations with larger $:\phi_N^2:$ as $c_N$ grows, pulling the measure away from the Gaussian free field. But I think I'm going down the wrong path here—the original question is really about quasi-invariance of $\mu$ under translation by smooth functions, not about how $\mu$ relates to $\mu_0$. Let me reconsider the problem from scratch.

Maybe I should think about this through the stochastic quantization equation, where $\mu$ appears as the invariant measure of the $\Phi^4_3$ dynamics with the appropriate renormalization. The flow preserves $\mu$, but whether the flow maps equivalent measures to equivalent measures seems like an indirect way to approach quasi-invariance under translations. Let me go back and examine the formal computation more carefully, particularly what it would mean if $\mu$ were absolutely continuous with respect to $\mu_0$.

If I assume $\mu$ has density $\frac{1}{Z}e^{-V(\phi)}$ relative to $\mu_0$, then pushing forward both measures under $T_\psi$ gives me the density of the translated measure, and I can apply the Cameron-Martin formula to relate the pushforward of $\mu_0$ back to $\mu_0$ itself using the covariance operator $C$. m^2 - \Delta)^{-1}$ and $\langle \cdot, \cdot \rangle$ is the $L^2$ pairing. Note: this is well-defined since $C^{-1}\psi = (m^2 - \Delta)\psi$ is smooth.

Then:
$\frac{d(T_\psi)_*\mu}{d\mu}(\phi) = \frac{d(T_\psi)_*\mu}{d(T_\psi)_*\mu_0} \cdot \frac{d(T_\psi)_*\mu_0}{d\mu_0} \cdot \frac{d\mu_0}{d\mu}(\phi)$

$= e^{-V(\phi - \psi)} \cdot e^{\langle C^{-1}\psi, \phi\rangle - \frac{1}{2}\|C^{-1/2}\psi\|^2} \cdot e^{V(\phi)}$

$= e^{V(\phi) - V(\phi - \psi) + \langle C^{-1}\psi, \phi\rangle - \frac{1}{2}\|C^{-1/2}\psi\|^2}$

The key term here is $V(\phi) - V(\phi-\psi)$, which involves the cubic interaction $\int :\phi^3:\psi \, dx$ plus lower-order contributions. For the measures to be equivalent, I need this Radon-Nikodym derivative to be well-defined and strictly positive almost everywhere with respect to $\mu$.

The issue is that $\mu$ isn't absolutely continuous with respect to $\mu_0$, so I can't directly apply this formal calculation. Instead, I should work with the regularized measures at finite cutoff $N$, which are absolutely continuous with respect to $\mu_0$. Since the regularized measure $\mu_N$ has a density with respect to $\mu_0$, and $\mu_0$ is quasi-invariant under the translation $T_\psi$, the regularized measure inherits quasi-invariance as well.

For each $N$, I can write down the explicit Radon-Nikodym derivative comparing the pushforward of $\mu_N$ back to $\mu_N$ itself—it's an exponential involving the difference of the renormalized interaction evaluated at $\phi$ and $\phi - \psi$, plus some Gaussian correction terms. The key question is whether this derivative $R_N$ stabilizes as $N \to \infty$ when $\mu_N$ converges to the limiting measure $\mu$. The exponent involves the difference $V_N(\phi) - V_N(\phi - \psi)$, which I need to analyze carefully.

The interaction difference comes from the fourth and second-order Wick-ordered terms, but I have to be precise about which covariance I'm using for the Wick ordering—it's the truncated covariance $C_N$ corresponding to the cutoff field $\phi_N$, not the full covariance. So I'm looking at how the Wick-ordered monomials change when I shift the field by $\psi$.

Now I'm working out the Radon-Nikodym derivative for the pushforward measure $(T_\psi)_*\mu_N$ relative to $\mu_N$, which tells me how the density changes under this translation. I need to work through the Radon-Nikodym derivative more carefully using $\mu_0$ as my reference measure, which lets me express the ratio in terms of the explicit densities—the Gaussian reference measure and the potential function $V_N$.

Now I'm simplifying this expression by canceling the partition functions and combining the exponentials, using the fact that the covariance operator norm can be approximated by the $H^1$ seminorm.

Let me expand $V_N(\phi) - V_N(\phi - \psi)$ to see what structure emerges.

Actually, I need to be careful about the cutoff here. Since $\phi_N = \Pi_{\leq N}\phi$ is the projection onto low frequencies and $\psi$ is smooth, I should track how the potential changes when I shift the field by $\psi$.

Now I'm expanding the difference between the normal-ordered fourth and second powers of $\phi_N$ versus $\phi_N - \psi_N$, using binomial-like expansions to isolate the cross terms involving $\psi_N$. I'm completing the norm calculation and now examining whether these terms actually converge as N approaches infinity. The key issue is whether the renormalized cubic term $:\phi_N^3:$ converges in the appropriate regularity space, and more fundamentally, whether $:\phi^3:$ even exists under the Gaussian free field measure.

Under the GFF, the Wick power does exist as a distribution in the right Hölder space, and pairing it with smooth test functions works fine. But the subtlety is that under the $\Phi^4_3$ measure, the Wick ordering is still defined with respect to the GFF covariance, so I need to understand how the regularized Wick powers behave under this different measure.

The regularized versions $:\phi_N^3:$ should converge to $:\phi^3:$ as distributions, which follows from the regularity theory in the literature—Hairer and Gubinelli-Hofmanová establish that these stochastic objects are well-defined in the solution theory for $\Phi^4_3$. For the second pairing, $:\phi_N^2:$ converges in the appropriate Hölder space and $\psi_N^2$ converges smoothly, so that term also converges.

The first few remaining terms are straightforward: the pairing $\langle \phi_N, \psi_N^3 \rangle$ converges to $\langle \phi, \psi^3 \rangle$, and the deterministic quantity $\|\psi_N\|_{L^4}^4$ converges to $\|\psi\|_{L^4}^4$. But the term $c_N \langle \phi_N, \psi_N \rangle$ is the real problem—since $c_N$ diverges logarithmically while $\langle \phi_N, \psi_N \rangle$ converges to a finite random variable, their product blows up to infinity.

Looking at the full expression for $R_N(\phi)$, the exponent contains both $-2c_N \langle \phi_N, \psi_N \rangle$ and $c_N \|\psi_N\|_{L^2}^2$, which both diverge, so I need to check whether these terms might cancel each other out.

The deterministic part $c_N \|\psi_N\|_{L^2}^2$ just affects the normalization, but the random term $-2c_N \langle \phi_N, \psi_N \rangle$ diverges. When I combine this with the Cameron-Martin contribution $\langle (m^2 - \Delta)\psi, \phi \rangle$, the linear-in-$\phi$ terms in the exponent become a mix of cubic interaction terms and these diverging linear terms, and I'm trying to see if there's some hidden cancellation happening.

Actually, I need to be more careful about the polynomial structure here. The $:\phi_N^3:$ term is genuinely cubic in $\phi$, not linear, so let me organize by degree. The cubic terms like $4\lambda \langle :\phi_N^3:, \psi_N \rangle$ converge nicely as $N \to \infty$, and the quadratic terms also converge. But the linear-in-$\phi$ part is where the trouble is: I have $4\lambda \langle \phi_N, \psi_N^3 \rangle - 2c_N \langle \phi_N, \psi_N \rangle + \langle (m^2 - \Delta)\psi, \phi \rangle$, which I can rewrite as $\langle \phi, 4\lambda \psi_N^3 - 2c_N \psi_N + (m^2 - \Delta)\psi \rangle$ in the limit.

The problem is that $c_N \to \infty$, so the coefficient $-2c_N$ in front of $\langle \phi, \psi_N \rangle$ blows up. The constant terms also diverge for the same reason—the $c_N \|\psi_N\|_{L^2}^2$ piece dominates. So the formal Radon-Nikodym derivative $R_N$ doesn't actually converge as $N \to \infty$ in the way I've set it up.

Now I'm reconsidering whether the divergent constant can be absorbed by normalization. Since the Radon-Nikodym derivative must integrate to 1 with respect to $\mu_N$, the constant is indeed fixed by that constraint. But the real issue is the divergent linear term $e^{-2c_N \langle \phi, \psi_N \rangle}$—this exponential factor grows without bound, which means $R_N$ itself cannot converge to a well-defined, positive function.

The exponential tilt with $c_N \to \infty$ forces the distribution to concentrate entirely on configurations where $\langle \phi, \psi \rangle$ takes a specific sign, making the limiting distribution singular with respect to the original measure.

But wait—I should reconsider this more carefully. When tilting a probability measure by an exponential factor like $e^{-\beta x}$, as long as the moment generating function is finite, the tilted measure remains absolutely continuous with respect to the original, even as $\beta \to \infty$. The tilt just shifts the distribution toward $-\infty$ rather than creating a singular limit.

Now I'm checking whether this equivalence persists in the limit. For each $N$, the renormalized measure $(T_\psi)_*\mu_N$ is equivalent to $\mu_N$, and both converge as $N \to \infty$. The issue is whether the divergent factor $e^{-2c_N\langle \phi, \psi \rangle}$ causes the measures to become singular in the limit. I need to trace through the Wick-ordered computation more carefully to see where this divergence comes from.

The renormalized potential subtracts off a mass term proportional to $c_N$ to ensure convergence, so while the full renormalized interaction converges, the quartic term alone diverges without this counterterm. When I compute the difference between the potential at $\phi$ and at $\phi - \psi$, I'm looking at how this renormalization affects the relative weighting... The issue is that even though $V_N^{\text{ren}}(\phi)$ itself converges, the difference $V_N^{\text{ren}}(\phi) - V_N^{\text{ren}}(\phi - \psi)$ doesn't—the renormalization cancellations that work for individual fields don't carry through when comparing two different field configurations. This suggests the measures might actually be mutually singular, though I should verify this more carefully before concluding.

The divergent piece comes from $-2c_N \langle \phi_N, \psi_N \rangle$, where $c_N$ grows like $\lambda^2 \log N$. When I combine this with the Cameron-Martin contribution, the linear term in the exponent becomes $\langle \phi, 4\lambda\psi_N^3 - 2c_N \psi_N + (m^2 - \Delta)\psi \rangle$. Since $\psi_N$ converges to $\psi$ smoothly but $c_N$ diverges, this linear term blows up.

The issue is that $\langle \phi, \psi \rangle$ is a non-degenerate random variable when $\psi \neq 0$, so the exponential $e^{-2c_N \langle \phi, \psi \rangle + \ldots}$ causes the Radon-Nikodym derivative to blow up. I need to normalize by dividing $R_N$ by its integral against $\mu_N$ to get a proper density.

Once normalized, the dominant term $e^{-2c_N \langle \phi, \psi \rangle}$ forces the measure to concentrate on wherever $\langle \phi, \psi \rangle$ is minimized. For the GFF, this infimum is $-\infty$, so the normalized measure doesn't converge to anything sensible—it just pushes mass toward $-\infty$.

But actually, since $\langle \phi, \psi \rangle$ is approximately Gaussian under $\mu$, the normalized exponential tilt does concentrate as $c_N \to \infty$. This concentration behavior strongly suggests the measures are becoming singular to each other.

Let me think through this more rigorously. With the normalized exponential tilt $d\nu_N = e^{-\beta_N X} d\mu / E[e^{-\beta_N X}]$ where $X = \langle \phi, \psi \rangle$ and $\beta_N \to \infty$, the mean of $X$ shifts by approximately $\beta_N \text{Var}(X)$ as $\beta_N$ grows, pushing $\nu_N$ toward $-\infty$ along the $X$ direction. However, this alone doesn't establish singularity since the Radon-Nikodym derivative has other contributions I need to account for.

Let me reconsider the problem from scratch and be more careful about the computation, particularly whether there's a cancellation I'm overlooking. I should go back to the regularized $\Phi^4_3$ measure with UV cutoff $N$ and work through the details more systematically. I'm clarifying the measure definition and now working through the Radon-Nikodym derivative for the translated measure, setting up a change of variables to compute how the measure transforms under the shift by $\psi$. I need to be more careful with the Cameron-Martin formula here. For a mean-zero Gaussian $X$ with covariance $C$, when I shift by $h$, the expectation of $f(X + h)$ can be expressed using the Radon-Nikodym derivative, which gives me the exponential weighting term $e^{\langle C^{-1}h, X \rangle - \frac{1}{2}\|h\|_{C^{-1}}^2}$. So $(T_h)_*\mu_0$ (the law of $X + h$) has density $\frac{d(T_h)_*\mu_0}{d\mu_0}(x) = e^{\langle C^{-1}h, x \rangle - \frac{1}{2}\|h\|_{C^{-1}}^2}$.

Wait, that's the density of the law of $X+h$ with respect to the law of $X$, evaluated at $x$. Let me verify this by computing the expectation of a test function under the shifted measure. After a change of variables, I need to find the Radon-Nikodym derivative of the shifted Gaussian measure with respect to the original one. In the finite-dimensional case, if $\mu_0 = N(0, C)$, then shifting by $h$ gives $N(h, C)$, and I can compute the density ratio directly. I'm verifying the Radon-Nikodym derivative by checking that the pushforward of $\mu_0$ under translation by $h$ gives $N(h, C)$, and the derivative works out to the exponential form I derived.

Now I need to compute the pushforward of $\mu_N$ under the transformation $T_\psi$, which involves shifting the potential $V_N$ and accounting for how the base measure changes under this shift. I need to be more careful about the change of variables here. When I substitute $\phi = u - \psi$, the measure transforms accordingly—the pushforward of $\mu_0$ under the translation $u = \phi + \psi$ gives me $(T_\psi)_*\mu_0$, which has an explicit density involving the inverse covariance matrix and the shift parameter $\psi$. So the pushforward measure $(T_\psi)_*\mu_0$ has a specific density with respect to $\mu_0$, and I need to verify this is correct by checking what happens when we shift a random variable $X \sim \mu_0$ by adding $\psi$.

Let me work through the finite-dimensional case where $X \sim N(0,C)$ to validate the formula—if $U = X + \psi$, then $U$ follows $N(\psi, C)$, and I can verify the density relationship holds by computing expectations directly. I'm confirming the Radon-Nikodym derivative formula for the shifted measure, then pivoting back to compute how the measure transforms under the shift in the potential function. I'm manipulating the expression by introducing the reference measure and rewriting the Radon-Nikodym derivative, which gives me the likelihood ratio between the shifted and original measures in terms of the potential functions.

Now I need to carefully expand the difference $V_N(u) - V_N(u - \psi)$ by looking at how the potential changes when I shift the field by $\psi$, accounting for the normal-ordered fourth and second-order terms in the truncated field. I'm computing the full Radon-Nikodym exponent by collecting all the interaction terms between the field $u_N$ and the cutoff noise $\psi_N$, including the cubic and quadratic contributions weighted by the coupling constants $\lambda$ and $c_N$. I'm using the projection property where $\langle u_N, f\rangle = \langle u, \Pi_{\leq N} f\rangle$, and noting that $C^{-1}\psi = (m^2 - \Delta)\psi$ is smooth, so I can split the inner product into projected and non-projected components.

For large $N$, the high-frequency part $\langle u_{>N}, C^{-1}\psi\rangle$ vanishes while $\Pi_{\leq N}C^{-1}\psi$ approaches the full operator, giving me the linear-in-$u$ terms as $\langle u, 4\lambda\psi_N^3 - 2c_N\psi_N + C^{-1}\psi\rangle$.

Taking the limit $N \to \infty$, the cubic term $4\lambda\psi_N^3$ converges smoothly to $4\lambda\psi^3$.

But the coefficient $-2c_N$ diverges like $C\lambda^2\log N$, so the linear term blows up. This means $\log R_N$ has a divergent linear-in-$u$ component that dominates: $\log R_N(u) \approx -2c_N\langle u, \psi\rangle + \text{converging terms}$.

Now I need to check whether $R_N d\mu_N$ can converge to something absolutely continuous with respect to $\mu$, given that $R_N d\mu_N = e^{-2c_N\langle u, \psi\rangle + F_N(u)} d\mu_N$.

The exponential tilt with $c_N \to \infty$ creates a massive shift in the distribution of $\langle u, \psi\rangle$—roughly by $2c_N \text{Var}_\mu(\langle u, \psi\rangle)$, which diverges. Under the transformation $T_\psi$, the inner product shifts by only the finite amount $\|\psi\|_2^2$, but this can't compensate for the diverging tilt, so the Radon-Nikodym derivative becomes problematic.

Actually, wait—the exact formula for $R_N$ shows that the change in the potential $V_N(u) - V_N(u-\psi)$ must be absorbing this infinite tilt. The Radon-Nikodym derivative between the pushed-forward measure and the original is precisely $R_N$, which accounts for both the shift in the inner product and the change in the potential, so this is internally consistent.

Now as $N \to \infty$, I have convergence of the measures themselves—$(T_\psi)_*\mu_N$ converges to $(T_\psi)_*\mu$ and $\mu_N$ converges to $\mu$—but $R_N$ itself diverges because $\log R_N$ contains a term that blows up. This creates a puzzle: either $R_N$ converges almost surely to some limiting density $R$ and we get $(T_\psi)_*\mu = R \cdot \mu$, or the limit measures become singular to each other, meaning the pushforward and the original measure are mutually singular in the limit.

But I'm being sloppy here—measure convergence doesn't require density convergence, so I need to test this more carefully by looking at what happens to specific observables. Let me examine the distribution of $\langle u, \psi \rangle$ under both $\mu_N$ and $(T_\psi)_*\mu_N$ to see if the measures are actually singular.

Under the translation, this observable just shifts by $\|\psi\|_2^2$, which is a finite constant shift. In the limit, both measures give shifted versions of the same distribution, so this particular observable won't distinguish them. I need to think about whether some other observable or the full measure structure reveals singularity, or if I'm missing something about how the translation affects the limiting behavior.

Let me reconsider the computation more carefully—there might be subtle cancellations or renormalization effects I'm overlooking. I should also be more precise about what $V_N$ actually is in the rigorous construction. The $\Phi^4_3$ interaction involves renormalized polynomials, not just Wick ordering and mass counterterms. Looking at the standard references, the potential is defined using a fourth-order renormalized polynomial with specific counterterms built in.

The Wick ordering of $\phi_N^4$ subtracts off the covariance contractions, giving me the standard form, while $\phi_N^2$ remains as is. But the full renormalized polynomial also includes mass and energy counterterms that depend on the truncation scale—these are what actually control the divergences as $N \to \infty$.

The specific form of these counterterms varies depending on whether I'm using regularity structures or variational methods, but the key point is that the renormalization absorbs the logarithmic divergences in the covariance.

Now I'm reconsidering whether this divergent linear term in the potential actually creates problems or if it can be reabsorbed through a field redefinition. Looking at the Radon-Nikodym derivative, I need to track how the cubic and quadratic interaction terms couple with the renormalization counterterm.

The key issue is whether the linear functional acting on $u$ converges—specifically, whether $4\lambda\psi_N^3 + C^{-1}\psi - 2c_N\psi_N$ stabilizes in the right topology as $N \to \infty$. Since the inverse covariance operator applied to $\psi$ gives a smooth function, the cubic nonlinearity converges to $\psi^3$, and the field itself converges, I need to check if the divergent counterterm $c_N$ can be chosen to cancel the problematic growth.

If I absorb the divergence by redefining the Radon-Nikodym derivative as $R_N(u) = e^{-2c_N\langle u, \psi\rangle + G_N(u)}$ where $G_N$ remains bounded, then the pushforward measure converges only if $R_N$ itself converges $\mu$-almost surely to something finite and nonzero.

But the exponential term $e^{-2c_N\langle u, \psi\rangle}$ blows up or vanishes depending on the sign of $\langle u, \psi\rangle$, which is nonzero for almost every $u$. This means $R_N$ can't converge pointwise, suggesting the measures become singular.

However, I need to account for the normalization constant properly—the Radon-Nikodym derivative should be normalized so that its expectation equals one, which means I'm looking at the ratio of $\tilde{R}_N$ to its expectation under $\mu_N$.

Actually, checking this more carefully: $R_N$ is already the correct normalized derivative since $(T_\psi)_*\mu_N$ applied to the whole space gives 1, so the normalization is already built in. Now I'm isolating the constant term that doesn't depend on $u$, which involves the norms of $\psi_N$ across different spaces. The issue is that this constant diverges due to the $c_N\|\psi_N\|_2^2$ term growing without bound, yet it needs to satisfy a normalization constraint that keeps the exponential bounded. So the dominant behavior of $\log R_N(u)$ simplifies to approximately $-2c_N(\langle u, \psi\rangle - \frac{1}{2}\|\psi\|_2^2) + O_N(1)$, where the error terms vanish as $N$ grows. Under $\mu_N$, the inner product $\langle u, \psi\rangle$ should concentrate near zero.

For the $\Phi^4_3$ measure specifically, the symmetry $\phi \to -\phi$ forces $E_\mu[\phi] = 0$, so $E_{\mu_N}[\langle u, \psi\rangle] \to 0$ as well. This means the expression $\langle u, \psi\rangle - \frac{1}{2}\|\psi\|_2^2$ has a non-zero mean under $\mu_N$, approximately $-\frac{1}{2}\|\psi\|_2^2$, which is the key contribution to the log-ratio. I'm going in circles here—let me pivot to a cleaner approach using the Hellinger distance. If the Hellinger affinity between the pushed-forward measure and the original measure vanishes as $N \to \infty$, then by Kakutani's theorem the limiting measures are singular. Though actually, Kakutani applies to product measures, so I need to be more careful about how this argument extends.

Let me try the Feldman-Hájek theorem instead, which uses two-point functions to characterize singularity. I'm setting up the two-point correlation function in terms of the mean field and Gaussian fluctuations.

The perturbative expansion shows logarithmic corrections to the free field behavior, which complicates things. But the key insight is that both the $\Phi^4_3$ measure and the GFF live in the same regularity class $\mathcal{C}^{-1/2-\epsilon}$, and smooth translations preserve this regularity.

Let me approach this through the lens of quasi-invariance results in the literature. For $\Phi^4_2$, absolute continuity with respect to the GFF makes quasi-invariance under Cameron-Martin shifts straightforward. But $\Phi^4_3$ is fundamentally different—the renormalization introduces complications that require more careful analysis. I'm thinking of the work by Tzvetkov, Oh, Forlano, Okamoto and others on quasi-invariance for singular stochastic PDEs, and I believe there's a specific result by Barashkov addressing quasi-invariance of the $\Phi^4_3$ measure directly.

Actually, I'm recalling that Barashkov may have shown the $\Phi^4_3$ measure is quasi-invariant under Cameron-Martin shifts in $H^1(\mathbb{T}^3)$, which would immediately cover smooth shifts. But I need to be careful here—I might be conflating this with results about singularity relative to the free field, which is a different question. Let me think about what approaches are actually available for establishing quasi-invariance in this setting.

The main tools I have are the Barashkov-Gubinelli variational construction via the Boué-Dupuis formula, Hairer's regularity structures which establish invariance under the stochastic quantization flow, and the Gubinelli-Hofmanová paracontrolled approach. For quasi-invariance under shifts, the key is understanding the Radon-Nikodym derivative, and I'm noticing that the logarithm of this derivative has a divergent linear term that I need to examine more carefully.

Let me reconsider what $c_N$ actually represents in the renormalization scheme. The second-order mass counterterm arises from the sunset diagram—two vertices connected by propagators—and I need to work out exactly what form this takes.

In three dimensions, the sunset diagram gives a logarithmically divergent contribution: $c_N \sim C\lambda^2 \log N$. This means the divergent part of the Radon-Nikodym derivative exponent becomes genuinely divergent, scaling like $\lambda^2 \log N$ times the relevant inner products.

But I should verify whether the cubic term in the renormalized potential contributes any additional divergences. In the $\Phi^4_3$ renormalization, the cubic piece $:\!\phi_N^3\!:$ appears in the potential derivative, and I need to check if there are higher-order renormalization effects beyond just Wick ordering that could produce divergent contributions. I'm realizing that in the static measure context, the Wick power $:\!\phi_N^3\!:$ converges as a distribution without needing further renormalization, but when this same object appears in the dynamical equation under regularity structures, it does require additional renormalization—though I'm still working through exactly where that distinction lies under the Gaussian free field.

The core issue is whether the divergent mass renormalization in $\Phi^4_3$ breaks quasi-invariance of the measure, and I suspect it does.

To show this rigorously, I'm considering a sequence of observables built from normalized projections onto the first $N$ modes. Under the measure $\mu$, these observables have zero mean by symmetry and a variance that depends on the covariance structure of the truncated system. As $N$ grows, this variance should reveal how the measure transforms under the flow.

Under the translated measure $(T_\psi)_*\mu$, the same observables shift by a finite amount proportional to $\|\psi\|_2$, while the variance structure remains unchanged. The key insight is that this finite shift in the mean, combined with the finite variance, means I need a more delicate argument to establish mutual singularity—a single observable won't suffice.

I'm reconsidering whether these measures might actually be equivalent rather than singular. The divergent coefficient $c_N$ in the Radon-Nikodym derivative is troubling, but I need to check whether it can be controlled or absorbed. The real issue might be tied to how the mass renormalization behaves in the infinite volume limit, though we're technically working on the finite torus $\mathbb{T}^3$, where the divergence appears in the UV cutoff rather than the volume itself.

The $\Phi^4_3$ measure is well-defined on $\mathbb{T}^3$ with renormalized UV divergences, so the question becomes whether shifting by $\psi$ introduces unrenormalizable divergences. The Radon-Nikodym derivative contains a divergent factor $e^{-2c_N\langle u, \psi\rangle}$ that doesn't look like a renormalized quantity—it's a genuine divergence in the transformation formula. I need to determine whether $R_N$ converges in $L^1(\mu)$, and while $E_{\mu_N}[R_N] = 1$ holds for all $N$, the structure of $R_N$ itself is what matters.

As $c_N \to \infty$, the exponential term concentrates and the pushforward measure becomes increasingly tilted relative to the original. Let me reconsider whether I computed the divergent coefficient correctly by working through a specific regularization with a sharp frequency cutoff and the corresponding renormalized potential.

Now I'm reorganizing the potential by grouping the counterterms together—combining the Wick-ordered quartic interaction with the mass renormalization, where $C_N(0)$ is the sum over modes and $a_N$ captures the second-order perturbative correction.

To understand how the potential changes under the field shift $\phi \to \phi - \psi$, I'm expanding the difference $V_N(\phi) - V_N(\phi - \psi)$ by applying the binomial expansion to both the quartic and quadratic terms, which gives me the leading cubic and quadratic contributions in $\psi$. Now I'm applying Wick ordering to simplify the polynomial terms in the fields, decomposing $\phi_N^3$ and $\phi_N^2$ into their normal-ordered forms plus correction terms involving the covariance $C_N(0)$, then substituting these back into the integral expressions to separate out the divergent parts. I'm finishing the calculation by combining terms with the inner product and the norm squared, which simplifies nicely when I collect coefficients—the $C_N(0)$ terms cancel out, leaving just the $a_N$ contribution. I'm verifying that the divergent term is indeed $-2a_N\langle \phi_N, \psi_N\rangle$ with $a_N \to \infty$, which matches my earlier calculation with $c_N = a_N$, and now I need to work out the full Radon-Nikodym derivative. The linear-in-$\phi$ divergent piece breaks down into three terms that I can combine by factoring out the inner product with $\phi$. As $a_N$ grows large, the coefficient of $\langle \phi, \psi\rangle$ dominates and drives the divergence.

The real question is whether the $\Phi^4_3$ measure can absorb this divergence through its construction. Since the measure is built as a limit of $\mu_N$ with the mass renormalization $a_N$ baked in, and the pushforward $(T_\psi)_*\mu$ is the limit of $(T_\psi)_*\mu_N$, the Radon-Nikodym derivative between them involves an exponential tilt that diverges. The key is whether this divergent tilt actually prevents the limiting measures from being absolutely continuous.

I think the divergent exponential tilt does force singularity. The argument hinges on tracking how a specific observable like $Y_N = \langle u, \psi_N \rangle$ behaves under both measures—it converges in distribution to $Y = \langle u, \psi \rangle$ under $\mu$, which has a Gaussian density from the GFF component, but under the pushforward measure the distribution of $Y$ gets distorted by the divergent tilt in a way that creates mutual singularity.

Looking at the marginal distributions alone isn't quite enough though—I need to examine the Radon-Nikodym derivative more carefully. Let me shift to computing the total variation distance between the two measures directly, which should reveal whether they're actually singular.

The key insight is that the log-likelihood ratio behaves like $-2a_N\langle u, \psi\rangle$ plus bounded terms, and since $a_N \to \infty$, the derivative $R_N$ either explodes or vanishes depending on the sign of the inner product. For typical samples where $\langle u, \psi\rangle$ is bounded away from zero, $R_N$ diverges to either 0 or infinity, which would force the total variation distance toward its maximum value of 2.

But the constraint $E_{\mu_N}[R_N] = 1$ prevents this complete separation—the explosion of $R_N$ in one region must be balanced by its collapse in another. I'm working through the total variation formula to capture this compensation effect precisely, trying to express how the measure concentrates on the set where $R_N$ deviates from 1. When $\langle u, \psi\rangle > 0$, the Radon-Nikodym derivative decays exponentially to zero, making $|R_N - 1|$ approach 1, while for $\langle u, \psi\rangle < 0$ it blows up to infinity. The integral of the positive part $(1 - R_N)^+$ isolates the contribution from the region where the derivative is less than 1.

As I take $\epsilon \to 0$, this integral converges to $\mu(\langle u, \psi\rangle > 0) = \frac{1}{2}$ by symmetry, and the negative part $(R_N - 1)^+$ also contributes $\frac{1}{2}$ since the total integral of $(R_N - 1)$ vanishes. This suggests the total variation distance between the pushed-forward measure and the original measure approaches 2.

But wait—that's impossible since TV distance is bounded by 2. Let me reconsider: the absolute value $\int |R_N - 1| d\mu_N$ splits into the positive and negative parts, and since $\int R_N d\mu_N = 1$, these two parts are equal, so $\int |R_N - 1| d\mu_N = 2\int (R_N - 1)^+ d\mu_N$. If $R_N$ is converging to 0...

Actually, on the set where $\langle u, \psi \rangle > \epsilon$, the integral of $(1 - R_N)$ is approaching the measure of that set, which means the lower bound on $\int (1 - R_N)^+ d\mu_N$ approaches $\frac{1}{2}$ as $\epsilon \to 0$. This would give $\int |R_N - 1| d\mu_N \geq 1$, but that's still consistent with the TV distance bound of 2, so I'm not getting a contradiction yet.

Let me reconsider this more carefully. The positive part of $(1 - R_N)$ can be rewritten as $1 - (R_N \wedge 1)$, and since $\int R_N d\mu_N = 1$, the positive part of $(R_N - 1)$ also equals $1 - (R_N \wedge 1)$. This means the TV distance between the pushforward measure and the original is exactly twice this quantity. So if $R_N$ converges to 0 on a set of positive measure, then the TV distance should approach 2.

But wait, my calculation shows it's approaching 1 instead. That's odd because TV distance equals 2 precisely when measures are mutually singular. Let me reconsider whether my limiting behavior is correct—maybe the measures aren't becoming as singular as I thought. I need to trace through what happens to the Radon-Nikodym derivative $R_N$ in different regions. On the set where $\langle u, \psi\rangle > 0$, the derivative shrinks to zero, making $R_N \wedge 1$ vanish and pushing the total variation distance toward 1. But on the complementary set where $\langle u, \psi\rangle < 0$, $R_N$ blows up to infinity, so $R_N \wedge 1$ stays at 1.

By symmetry, if these two regions split the measure equally at $\frac{1}{2}$ each, the integral of $R_N \wedge 1$ converges to $\frac{1}{2}$, giving a total variation distance of $\frac{1}{2}$ rather than 1. This suggests the argument for singularity is more intricate than I initially thought.

The exponential tilt $e^{-2a_N \langle u, \psi\rangle}$ doesn't simply diverge or vanish—it interacts with the cubic and quadratic Wick powers in ways that complicate the analysis. Let me step back and try a more direct approach using the Kakutani alternative for product measures, though I realize $\mu$ isn't actually a product measure here. Instead, I should apply Le Cam–Neyman–Pearson theory: two measures are singular if and only if for every $\epsilon > 0$, there exists a measurable set where one measure dominates the other by a margin greater than $1 - 2\epsilon$.

Now I'm trying to construct such a separating set using the observable $S_N = \frac{1}{a_N} \langle u, \psi \rangle + f_N(u)$, but this approach isn't yielding results either. Let me shift to computing the Hellinger distance between the pushforward measure $(T_\psi)_*\mu$ and $\mu$ itself—this should tell me whether they're mutually absolutely continuous or singular.

For the approximating measures, I need to evaluate the Radon-Nikodym derivative under the exponential form, where the exponent is dominated by the linear term $-a_N \langle u, \psi\rangle$ plus the quadratic correction $\frac{a_N}{2}\|\psi\|_2^2$.

When I factor out the quadratic term and look at the expectation, I'm essentially computing the moment generating function of the inner product $\langle u, \psi\rangle$ under the measure $\mu_N$, evaluated at the scaling parameter $a_N$. GFF, $\langle u, \psi\rangle \sim N(0, \sigma_\psi^2)$ where $\sigma_\psi^2 = \langle \psi, C\psi \rangle$. So:

$E_{\mu_0}[e^{-a_N\langle u, \psi\rangle}] = e^{\frac{a_N^2}{2}\sigma_\psi^2}$

For the $\Phi^4_3$ measure $\mu_N$, the distribution of $\langle u, \psi\rangle$ behaves approximately Gaussian in its moment generating function, giving:

$E_{\mu_N}[e^{-a_N\langle u, \psi\rangle}] \approx e^{\frac{a_N^2}{2}\sigma_{\psi,N}^2}$

where $\sigma_{\psi,N}^2$ is the variance under $\mu_N$. This means the integral $\int \sqrt{R_N} d\mu_N$ scales like $e^{\frac{a_N}{2}\|\psi\|_2^2 + \frac{a_N^2}{2}\sigma_{\psi,N}^2 + O(1)}$, and for convergence to a finite non-zero limit, I need the exponent to balance appropriately.

But here's the problem: as $a_N \to \infty$ and $\sigma_{\psi,N}^2 \to \sigma_\psi^2 > 0$, the quadratic term $\frac{a_N^2}{2}\sigma_{\psi,N}^2$ blows up, making the integral diverge. Yet by Cauchy-Schwarz, $\int \sqrt{R_N} d\mu_N \leq 1$, so my approximation must be breaking down somewhere. I think the issue is that I'm treating $\mu_N$ as if it were Gaussian when it's actually the $\Phi^4_3$ measure, and that nonlinearity is crucial here.

Let me reconsider the moment generating function more carefully. I need to expand $\sqrt{R_N} = e^{\frac{1}{2}\log R_N}$ where the logarithm involves the interaction terms—combinations of normal-ordered powers of $u_N$ paired with powers of $\psi_N$—and the quadratic term in $u_N$.

Now when I integrate this exponential against the measure $\mu_N$, which itself has the form $e^{-V_N}$, I'm looking at how the interaction structure couples with the underlying Gaussian-like measure to produce the full partition function.

The calculation is becoming unwieldy with all these nested exponentials and normal-ordered terms, so I should focus on what dominates the asymptotic behavior—and that's the $-a_N\langle u, \psi\rangle$ term in the logarithm of $R_N$.

Now I need to evaluate the moment generating function of $\langle u, \psi\rangle$ under the measure $\mu_N$, where $u$ is distributed according to the density proportional to $e^{-V_N}$ relative to the base measure $\mu_0$. The linear tilt term shifts the mean of the Gaussian field—it's a Cameron-Martin shift that can be handled by translating the field by $a_N C\psi$ and picking up an exponential factor of $e^{\frac{a_N^2}{2}\langle \psi, C\psi\rangle}$.

So the partition function becomes $Z_N' = e^{\frac{a_N^2}{2}\sigma_\psi^2} E_{\mu_0}[e^{-V_N(u - a_N C\psi)}]$, where I now need to expand what happens when I shift the potential by $a_N C\psi$.

The shift itself is a smooth function that grows like $a_N$ in any Sobolev norm, so as $a_N$ gets large, I'm applying an increasingly substantial smooth perturbation to the field. When I substitute this shifted field into the potential, I get the interaction and mass terms with the shifted argument, and I need to work out how these expand.

The quartic term dominates the exponent—it scales like $a_N^4$ and heavily suppresses the path integral, making $e^{-V_N(u - a_NC\psi)}$ exponentially small. This means the expectation of this exponential under the reference measure is much smaller than the partition function itself, so the shift is strongly penalized by the interaction.

The Gaussian factor $e^{a_N^2\sigma_\psi^2/2}$ grows quadratically in $a_N$, but the quartic penalty $e^{-Ca_N^4}$ decays much faster, so overall $Z_N' \approx e^{a_N^2\sigma_\psi^2/2 - Ca_N^4} \to 0$ as $a_N \to \infty$. I need to be careful here—the ratio $Z_N'/Z_N$ isn't necessarily bounded by 1, but what matters is that the Cauchy-Schwarz bound $\int \sqrt{R_N} d\mu_N \leq 1$ constrains how large the reweighting can be.

The Hellinger affinity $\rho_N = \int \sqrt{R_N} d\mu_N$ lies in $[0,1]$, and if it vanishes then the Hellinger distance approaches 1, meaning the measures become singular. The divergent exponential tilt suggests $\rho_N \to 0$, though proving this rigorously requires more care. I should step back and think about what fundamentally distinguishes the $\Phi^4_3$ measure from lower-dimensional cases.

The key difference is that $\Phi^4_3$ requires mass renormalization beyond just Wick ordering, and when we translate the measure by a smooth function, this mass counterterm interacts with the translation in a way that produces a divergent Radon-Nikodym derivative. In contrast, $\Phi^4_2$ only needs Wick ordering, so translations preserve quasi-invariance. The severity of renormalization directly determines whether the measure remains quasi-invariant under translations.

Now I'm recalling specific results from the literature—particularly work by Barashkov on quasi-invariance of $\Phi^4_3$ under Cameron-Martin shifts—and I want to verify whether my reasoning aligns with what's actually been proven about this measure.

Let me reconsider the calculation more carefully. The key issue is whether I should be working with the bare interaction or the renormalized version that includes mass counterterms, since this distinction affects whether the divergent terms actually cancel when I compute the difference $V_N(\phi) - V_N(\phi - \psi)$ for a Cameron-Martin direction $\psi$. I'm working through the sign conventions for the mass renormalization term—in $\Phi^4_3$ theory, the counterterm adds positive mass squared to the Lagrangian, which means the potential should have $a_N$ with the appropriate sign to reflect this renormalization structure. Looking at the Barashkov-Gubinelli formulation, they define the measure with a potential that includes both the quartic interaction and a mass counterterm that depends on the cutoff level. The key insight is that $a_N$ captures the divergent part of the second-order renormalization, which grows with the cutoff and needs to be carefully controlled.

When I compute the difference $V_N(\phi) - V_N(\phi-\psi)$, the mass counterterm produces a linear-in-$\phi$ contribution proportional to $a_N \langle \phi_N, \psi_N\rangle$ that diverges as $N \to \infty$. This divergence appears in the Radon-Nikodym derivative as an exponential tilt that blows up, which is the obstruction to equivalence of the measures. The sign of $a_N$ doesn't affect the argument—what matters is the divergence itself. Let me double-check this reasoning to make sure there's no gap in the logic. more carefully:

If $a_N$ is positive and the mass counterterm appears as $-a_N \int :\phi_N^2: dx$ in $V_N$, then:

$V_N(\phi) - V_N(\phi - \psi) = \ldots - a_N[\int :\phi_N^2: dx - \int :(\phi_N - \psi_N)^2: dx]$

$= \ldots - a_N[2\langle \phi_N, \psi_N\rangle - \|\psi_N\|_2^2]$

$= \ldots - 2a_N\langle \phi_N, \psi_N\rangle + a_N\|\psi_N\|_2^2$

OK so the sign is $-2a_N \langle \phi, \psi \rangle$ (plus constants).

If instead the mass counterterm is $+a_N \int :\phi_N^2: dx$ in $V_N$, then we'd get $+2a_N \langle \phi, \psi \rangle$, which is the same divergence but with opposite sign. Either way, there's a divergent linear term, so the measures $\mu$ and $(T_\psi)_*\mu$ are mutually singular.

But let me reconsider this using the Feldman-Hájek criterion: two Gaussian measures $N(0, C)$ and $N(0, C')$ with $C' = C + \epsilon D$ are equivalent iff $D$ is Hilbert-Schmidt relative to $C$. For the $\Phi^4_3$ measure, the two-point function is $\Sigma = C + G$ where $G$ contains perturbative corrections, and as we approach the GFF limit...

Actually, the shifted measure $(T_\psi)_*\mu$ has the same two-point function structure as $\mu$—it's just evaluated at shifted points. So Feldman-Hájek doesn't directly apply here. The real problem is the interaction term itself.

When I shift $u \mapsto u + \psi$, the $\Phi^4_3$ potential changes from $V(u)$ to $V(u+\psi)$, and this difference involves the divergent mass renormalization. I'm setting up a relative entropy functional at cutoff $N$ to formalize why the measures become singular under this shift.

The key is that $H_N(\phi)$ decomposes into three parts: $A_N(\phi)$ which converges to a finite random variable under $\mu$, a linear term with coefficient $a_N \to \infty$, and a deterministic constant $B_N$. The Radon-Nikodym derivative is $e^{H_N}$, and I need to show the Hellinger affinity vanishes by computing the integral of $e^{\frac{1}{2}H_N}$ with respect to $\mu_N$. The divergence of $a_N$ will force this integral to zero, establishing the singularity. Now I'm recognizing that the integral is the moment generating function of $-\langle \phi, \psi\rangle$ evaluated at $a_N$. Since $\langle \phi, \psi\rangle$ behaves like a Gaussian with variance $\sigma^2 = \langle \psi, C\psi\rangle$ under the measure $\mu_N$ (which is essentially the GFF for this calculation), the MGF gives me $e^{\frac{a_N^2 \sigma^2}{2}}$. Combining this with the exponential factor from $B_N$, I'm getting $\rho_N \approx e^{\frac{a_N}{2}\|\psi\|_2^2 + \frac{a_N^2 \sigma^2}{2}}$.

But this can't be right since $\rho_N$ must be bounded by 1, so my approximation is too loose. The issue is that I'm treating $A_N$ as if it's bounded and can be pulled out, but it actually contains the cubic interaction term $4\lambda\langle :\phi_N^3:, \psi_N\rangle$ which has substantial tails and significantly distorts the MGF of $\langle \phi, \psi\rangle$. Let me shift strategies and use a limiting argument instead, looking for a distinguishing statistic that can separate the two measures.

The key observation is that under $\mu$, the $\phi \to -\phi$ symmetry of the $\Phi^4$ interaction forces $E_\mu[\langle \phi, \psi\rangle] = 0$, but under the translated measure $(T_\psi)_*\mu$, this expectation becomes $\|\psi\|_2^2 > 0$. While this difference in means shows the measures are distinct, it doesn't immediately establish singularity since they could still be mutually absolutely continuous.

I should look beyond first moments—maybe higher moments or more refined statistical properties could reveal singularity. Actually, let me step back and think about whether there's existing literature on this. I'm recalling some papers on Gibbs measures for nonlinear PDEs: there's work by Oh, Sosoe, and Tolomeo on focusing NLS, and Barashkov on Sine-Gordon, but those are different models. There might be something more directly relevant about the singularity of the $\Phi^4_3$ measure itself that I should track down. field.

4. **Oh and Thomann (2020)**: "Invariant Gibbs measures for the 2-d defocusing nonlinear wave equations" - 2D, not 3D.

5. **Albeverio, Kusuoka (2022)**: "The invariant measure and the flow associated to the $\Phi^4_3$-quantum field model" - this might discuss properties of the measure.

6. **Hairer, Mattingly (2018)**: "The strong Feller property for singular stochastic PDEs" - this discusses ergodic properties of the $\Phi^4_3$ dynamics.

7. **Barashkov, Gubinelli (2021)**: "On the variational method for Euclidean quantum fields in infinite volume" - this extends the variational construction to infinite volume.

8. **Gunaratnam, Oh, Tzvetkov, Weber (2022)**: "Quasi-invariant Gaussian measures for the nonlinear wave equation in three dimensions" - addressing wave equations in 3D.

The core question really comes down to whether the $\Phi^4_3$ measure is quasi-invariant or singular under Cameron-Martin shifts. Let me reconsider this from scratch using the Feldman-Hájek theorem, which tells us that for Gaussian measures, translations by Cameron-Martin vectors preserve equivalence, but for non-Gaussian measures like ours there's no such guarantee. For measures of the form $d\mu = \frac{1}{Z}e^{-V} d\mu_0$ where $V$ is a well-defined functional and $\mu \ll \mu_0$, I need to think through what happens when translating by $h$.

The Radon-Nikodym derivative for such a translation involves the change in the potential $V$ plus a correction term from the Gaussian base measure. For $\Phi^4_2$, I can compute this explicitly since the potential is $V(\phi) = \lambda\int :\phi^4: dx$, and the difference $V(\phi) - V(\phi-h)$ expands into terms involving products of $\phi$ and $h$ at various orders.

All these terms are well-defined in 2D, so the Radon-Nikodym derivative exists and the measure is quasi-invariant. But in $\Phi^4_3$, the situation breaks down—the interaction includes mass renormalization, and the difference $V(\phi) - V(\phi-h)$ contains a divergent term that doesn't have a limit. So the standard approach fails. Maybe I can sidestep this by using a Girsanov-type argument through stochastic quantization instead, since the $\Phi^4_3$ measure arises from that framework.

If I think of the measure as the invariant distribution of the stochastic quantization equation with the renormalized $\Phi^4_3$ interaction and noise, then shifting the field by a time-independent function $\psi$ gives me a modified equation where I need to account for how the nonlinear term transforms under this shift. Let me work out what happens when I substitute $\tilde{\phi} = \phi + \psi$ into the equation.

Now I'm expanding the cubic term in the shifted field and rewriting it in terms of $\tilde{\phi}$ instead of $\phi$, which involves expressing the normal-ordered product $:(\tilde{\phi} - \psi)^3:$ as a combination of normal-ordered powers of $\tilde{\phi}$ with correction terms involving $\psi$. So the extra drift term from the shift is $12\lambda:\tilde{\phi}^2:\psi - 12\lambda\tilde{\phi}\psi^2 + 4\lambda\psi^3 + (m^2 - \Delta)\psi$. For Girsanov's theorem to work in this stochastic quantization setting with space-time white noise, I need this drift perturbation to live in the Cameron-Martin space, meaning it has to be an adapted $L^2(\mathbb{T}^3)$-valued process.

But here's the problem: the term $12\lambda:\tilde{\phi}^2:\psi$ is actually a distribution in negative regularity space, not an $L^2$ function. In three dimensions, $:\phi^2:$ itself is already a distribution with negative regularity, so multiplying it by $\psi$ keeps it out of $L^2(\mathbb{T}^3)$. This means the standard Girsanov theorem doesn't apply directly, which aligns with why we're getting singular measures.

Actually, wait—in the renormalized equation, both $:\phi^3:$ and the noise $\xi$ are distributions, and the whole setup is designed so that $\phi$ becomes a distribution-valued process. So I'd need to adapt Girsanov to work in this distributional framework rather than the usual path-space setting.

The real issue is that the drift perturbation $12\lambda:\tilde{\phi}^2:\psi$ has regularity $-1-\epsilon$, which is actually smoother than the original nonlinearity $-4\lambda:\phi^3:$ at regularity $-3/2-\epsilon$. But for Girsanov to work, the drift still needs to live in the Cameron-Martin space, and I'm not sure it does here.

Actually, wait—let me reconsider whether the measures might be equivalent after all. My Radon-Nikodym analysis could be too crude. When I compute the difference $V_N(\phi) - V_N(\phi - \psi)$, there's a divergent mass renormalization term that might actually cancel out or be absorbed in a more careful treatment.

The divergent piece looks like a linear functional in $\phi$, which is essentially an external field or source term. Adding a source $J$ to the $\Phi^4_3$ theory deforms the measure in a controlled way, and on a finite torus this is always well-defined even for large $J$. The real question is whether, as $N \to \infty$, this increasingly large deformation remains compatible with the original measure in a way that preserves equivalence.

So I'm asking: does the sequence of probability measures obtained by reweighting with $e^{-2a_N\langle \phi, \psi_N\rangle}$ converge to something meaningful? For the Gaussian free field, this reweighting shifts the mean by $2a_N C\psi$ and produces a Gaussian with covariance $C$. As $a_N$ grows, I need to track what happens to this shifted measure.

For the $\Phi^4$ model with the quartic interaction, the situation is different. The linear tilt from the exponential wants to push the field toward $-\infty$ in the $\psi$ direction, but the quartic term resists large deviations. These competing effects balance out, and the field settles at a typical size of $a_N^{1/3}$ — this comes from equating the quartic cost $\lambda\phi^4$ with the linear tilt $a_N\phi$. So under the tilted measure, the field concentrates around a mean that grows like $a_N^{1/3}$.

This is a stark contrast to the original $\Phi^4_3$ measure, which is symmetric and has mean zero. The tilted and original measures end up supported on completely different regions of field space, which strongly suggests they're mutually singular.

Let me double-check this conclusion by looking at the Radon-Nikodym derivative more carefully. The key term is the logarithm of the derivative, which involves the potential difference and the inner product term.

The divergent linear term $-2a_N\langle \phi, \psi\rangle$ is what's driving the singularity, but I should verify whether the cubic interaction term $4\lambda\langle :\phi_N^3:, \psi_N\rangle$ could also blow up. However, the renormalized cubic $:\phi_N^3:$ converges to a well-defined limiting distribution under the original measure, so the pairing with $\psi$ remains bounded—that term doesn't cause problems.

The quadratic Wick power term $-6\lambda\langle :\phi_N^2:, \psi_N^2\rangle$ also converges without issue, leaving only the linear divergence to worry about.

But wait, I need to be more careful here. In the $\Phi^4_3$ framework, the cubic Wick power appearing in the dynamics actually requires an additional renormalization beyond just the pointwise ordering—specifically, a counterterm proportional to $\phi$ must be subtracted. This is the standard renormalization in Hairer's approach, where the equation becomes $\partial_t \phi = \Delta\phi - m^2\phi - 4\lambda(:\phi^3: - C_1\phi) + \sqrt{2}\xi$.

The renormalization constant $C_1$ diverges logarithmically with the cutoff, and it's related to the divergent coefficient $a_N$ I found earlier. If I'm using the renormalized cubic $:\phi^3:_{\text{ren}} = :\phi^3: - C_1\phi$ in the dynamics, then the Radon-Nikodym derivative should involve this renormalized version rather than the bare Wick cube.

Looking at the regularized potential more carefully, the functional derivative gives me $4\lambda :\phi_N^3: - 2a_N \phi_N$, which is precisely the renormalized cubic times $4\lambda$ plus a linear term. As the cutoff is removed, this converges to the renormalized cubic, so the divergent piece is indeed being absorbed into the counterterm.

Now when I expand the difference $V_N(\phi) - V_N(\phi - \psi)$ to first order in $\psi$, I get the functional derivative times $\psi$ integrated over space. But that's just the linear part—the full Taylor expansion includes quadratic and higher-order corrections in $\psi$ that come from the nonlinear terms in the potential.

Let me be more systematic about this. I should write out the full functional Taylor expansion using the $k$-th functional derivatives of $V_N$, which will give me each order of the expansion in $\psi$ explicitly. Now I'm computing the higher-order derivatives of the potential—the third and fourth derivatives with respect to the field—and then applying Taylor expansion to express the difference between the potential at two points in terms of these derivatives. I'm simplifying the expression by collecting all the terms, and the key insight is that the first-order variation of the functional is dominated by the renormalized cubic term $4\lambda:\phi_N^3: - 2a_N\phi_N$.

Now I need to be careful about how these terms behave when paired with $\psi$—while the renormalized operator itself converges as $N \to \infty$, the individual pairings $\langle :\phi_N^3:, \psi_N\rangle$ and $\langle \phi_N, \psi_N\rangle$ can diverge separately, even though their combination in the functional derivative is controlled. certain sense), but their difference converges!

Wait, does $\langle :\phi_N^3:, \psi_N\rangle$ diverge? Under $\mu_0$ (the GFF), $:\phi_N^3:(x)$ has variance $E[:\phi_N(x)^3:^2] = 6C_N(0)^3 + 9C_N(0)^2 \cdot C_N(0) + \ldots$... Actually, $E[:\phi_N(x)^3::\phi_N(y)^3:] = 6C_N(x,y)^3$ (a standard Wick calculus identity). So the variance of $\int :\phi_N^3: \psi_N dx$ is $6\int\int C_N(x,y)^3 \psi_N(x)\psi_N(y) dx dy$. In 3D, the covariance decays like $|x-y|^{-1}$, so $C_N(x,y)^3$ behaves like $|x-y|^{-3}$, and this double integral actually converges since we're in 3D and the singularity is right at the boundary of integrability.

So the variance grows logarithmically with $N$, meaning the cubic term has typical size $\sqrt{\log N}$. The linear term $a_N\langle \phi_N, \psi_N\rangle$ is order $\log N$ since the inner product has finite variance. These two contributions are now comparable in magnitude, so I need to track how they interact.

Wait, but the renormalized $\Phi^4_3$ theory handles this by subtracting a counterterm—the cubic part becomes $:\phi^3:_{\text{ren}} = :\phi^3: - C_1\phi$, which should give a well-defined functional derivative.

In the stochastic quantization framework, the renormalized cubic operator is defined as the limit $:\phi^3:_{\text{ren}} = \lim_{N\to\infty}(:\phi_N^3: - c_N^{(1)}\phi_N)$ where $c_N^{(1)}$ is the renormalization constant that depends on the cutoff. I need to figure out how this constant relates to the divergence $a_N$ I was tracking.

Looking at the potential $V_N = \lambda\int :\phi_N^4: - a_N \int :\phi_N^2:$, the functional derivative gives $\frac{\delta V_N}{\delta \phi} = 4\lambda :\phi_N^3: - 2a_N\phi_N$, which feeds into the stochastic quantization equation. The relationship between $c_N^{(1)}$ and $a_N$ should come from matching the divergent parts, but I'm not immediately certain of the exact proportionality. For the renormalized cubic to converge as a distribution, I need the expression $:\phi_N^3: - \frac{a_N}{2\lambda}\phi_N$ to approach a limit, which gives me the renormalized operator $:\phi^3:_{\text{ren}}$. This means the functional derivative of the potential converges to $4\lambda \langle :\phi^3:_{\text{ren}}, \psi \rangle$ in the limit.

The divergent pieces actually cancel—the divergences in the normal-ordered cubic and the counterterm proportional to $a_N$ exactly offset each other, leaving a finite renormalized result. Now I need to express the Radon-Nikodym derivative using these renormalized quantities, expanding it in terms of the functional derivatives of the potential. I'm checking whether the second derivative converges by examining the renormalized field product and the counterterm separately—the renormalized part converges in the appropriate Sobolev space while the counterterm contribution needs to be verified as $N \to \infty$. The divergent term $a_N\|\psi\|_2^2$ carries through to the log-ratio, and when I collect all the constant contributions—including the fourth derivative term and the Cameron-Martin factor—I get a total non-random part that depends on $a_N\|\psi\|_2^2$ along with the other polynomial terms in $\psi$.

But here's the key insight: since this entire constant gets absorbed into the normalization (the constraint that $E_{\mu_N}[R_N] = 1$), it doesn't actually affect the limiting behavior. What matters is whether the random fluctuations in $\log R_N$ converge, and I'm checking each contribution—the first derivative term involving the renormalized cubic interaction converges, and now I need to verify the remaining random parts. The divergent term $-2a_N\langle \phi_N, \psi_N\rangle$ isn't actually a problem—it gets canceled by the divergent part of $4\lambda\langle :\phi_N^3:, \psi_N\rangle$, so their combination converges. Let me check this cancellation explicitly.

The normal-ordered cubic $:\phi_N^3:$ is defined as $\phi_N^3$ minus the divergent counterterm $3C_N(0)\phi_N$, so when I expand the inner product, the $\phi_N^3$ piece contains divergences that are exactly compensated by the $3C_N(0)\phi_N$ piece. This is precisely how the normal ordering removes the divergences from the cubic interaction.

Now when I substitute this into the equation with the mass term, I get $4\lambda\langle \phi_N^3, \psi\rangle$ minus a combined coefficient $(12\lambda C_N(0) + 2a_N)$ multiplying $\langle \phi_N, \psi\rangle$. The key question is whether this combined coefficient converges as $N \to \infty$—this determines whether the mass renormalization is well-defined in the $\Phi^4_3$ theory. _N$ is chosen precisely so that the combination $:\phi_N^3:_{\text{ren}} = :\phi_N^3: - \frac{a_N}{2\lambda}\phi_N$ converges. This means $\langle :\phi_N^3: - \frac{a_N}{2\lambda}\phi_N, \psi\rangle$ converges. Thus:
$4\lambda\langle :\phi_N^3: - \frac{a_N}{2\lambda}\phi_N, \psi\rangle = 4\lambda\langle :\phi_N^3:, \psi\rangle - 2a_N\langle \phi_N, \psi\rangle$ converges!

So indeed, $DV_N[\psi] = 4\lambda\langle :\phi_N^3:_{\text{ren}}, \psi_N\rangle$ converges. The renormalization of $:\phi^3:$ exactly cancels the divergent linear term in $\phi$. This gives $\log R_N$ the structure $F_N(\phi) + K_N$, where $F_N$ contains the renormalized cubic interaction, the quadratic pairing term, the linear coupling, and a convergent remainder.

Now I see that $F_N$ itself converges to a finite random variable $F(\phi)$ as $N \to \infty$, while $K_N$ diverges as a combination of the renormalization constant, the $L^2$ norm squared, and the quartic norm. The normalization constraint $E_{\mu_N}[R_N] = 1$ translates to $E_{\mu_N}[e^{F_N + K_N}] = 1$, which pins down $K_N$ in terms of the limiting behavior of $F_N$ and the measure $\mu_N$. In the limit, $F_N$ converges to $F$, the measure converges to $\mu$, and the constraint determines the limiting constant $K$.

The key insight is that since $K_N \to +\infty$ (driven by the diverging renormalization), we have $e^{K_N} \to \infty$, but the normalization $E[R_N] = 1$ forces $e^{K_N} E[e^{F_N}] = 1$, which means $K_N = -\log E[e^{F_N}]$. This determines how the divergent part of $K_N$ is balanced by the exponential moment of $F_N$.

Now I need to carefully track which terms in $F_N$ actually converge and which diverge, since the renormalized interaction terms should have a well-defined limit while the kinetic term might be driving the divergence in $K_N$. I'm continuing to expand the terms and collect like coefficients, simplifying the expression by combining the contributions from each derivative term and the renormalized field interactions. I'm completing the deterministic part of the decomposition, then working through the normalization constraint. Since $K_N$ diverges to infinity, the expectation of the exponential of the random part must vanish, which seems paradoxical at first—how can a positive random variable have expectation approaching zero? That means $e^{F_N} \to 0$ in $L^1(\mu)$. But $e^{F_N} > 0$ always, and $F_N$ converges (presumably), so there's something wrong here.

If $F_N \to F$ in some sense and $F$ is well-defined, then $E_\mu[e^F]$ should be some finite positive number. This would mean $E_{\mu_N}[e^{F_N}] \to E_\mu[e^F]$, which contradicts the constraint that $E_{\mu_N}[e^{F_N}] = e^{-K_N} \to 0$.

So either $F_N$ doesn't actually converge (possibly to $-\infty$), or $e^F$ isn't integrable, or the convergence of expectations fails. If the first case is true, then the random part isn't converging as I claimed, which would mean the renormalization isn't properly canceling the divergence. Let me look more carefully at the renormalized cubic term.

Actually, checking each piece: the renormalized cubic converges, the quadratic term converges, the linear term converges, and the constant term is fixed. So $F_N$ should converge to some limit $F$.

Now I need to think about what happens with $E_\mu[e^F]$. If this expectation is finite and positive, then the constraint that $E_{\mu_N}[e^{F_N}] = e^{-K_N} \to 0$ would be violated. So either the expectation is zero (which is impossible) or the convergence breaks down somewhere.

Actually, I realize there's another possibility I haven't fully considered: maybe my calculation of $K_N$ itself is incorrect. Let me reconsider what $K_N$ should be based on the scaling behavior.

Since $a_N$ grows like $\lambda^2 \log N$, the first term $a_N\|\psi\|_2^2$ dominates and blows up to infinity. This means $K_N \to +\infty$, which forces $E_{\mu_N}[e^{F_N}] = e^{-K_N} \to 0$. But the real issue might be that $F_N$ itself doesn't converge strongly enough—the renormalized cubic term only converges in distributional spaces, not in the strong sense I'd need for the exponential to behave nicely.

Actually, looking at the stochastic quantization or paracontrolled approaches, the renormalized cubic does converge in probability in the right Besov space, so the pairing with $\psi$ should converge in probability too. If $F_N$ converges in probability under $\mu$, then the exponential should follow suit.

But here's the puzzle: $E_{\mu_N}[e^{F_N}] = e^{-K_N}$ with $K_N \to \infty$, so the expectation vanishes. Yet $F_N \to F$ in distribution and $e^{F_N} \to e^F > 0$ in probability. This would require the distribution of $e^{F_N}$ to develop increasingly heavy tails in the positive direction, with mass concentrating near zero to compensate. I should apply Fatou's lemma to understand what's happening with the limiting behavior. Following the inequality through, I get that $E[\min(e^F, M)] = 0$ for all $M > 0$, which would force $e^F = 0$ almost surely and thus $F = -\infty$ almost surely. But that contradicts $F$ being a well-defined finite random variable. Let me reconsider whether the inequality $E[\min(e^{F_N}, M)] \leq E[e^{F_N}]$ actually holds here—it should since both sides are non-negative and the minimum is bounded above by the exponential.

Actually, I think the issue is that I haven't been careful enough about what convergence means for the renormalized Wick power in $\Phi^4_3$ theory. The renormalized term $:\phi_N^3:_{\text{ren}} = :\phi_N^3: - c_N^{(1)}\phi_N$ does converge, but I need to understand how the renormalization constant $c_N^{(1)}$ scales.

In stochastic quantization, the renormalization of $:\phi^3:$ actually comes from two separate contributions: the Wick ordering itself subtracts $3C_N(0)\phi$, and then there's an additional renormalization group correction that subtracts $c_N^{(2)}\phi$ where $c_N^{(2)} \approx a_N/(2\lambda)$. So the full renormalized expression is $:\phi_N^3:_{\text{ren}} = \phi_N^3 - 3C_N(0)\phi_N - c_N^{(2)}\phi_N$, which means the interaction term becomes $4\lambda(:\phi_N^3: - c_N^{(2)}\phi_N)$ after accounting for both sources of renormalization.

This gives me $4\lambda:\phi_N^3: - 2a_N\phi_N$, so the functional derivative $DV_N[\psi] = 4\lambda\langle :\phi_N^3:_{\text{ren}}, \psi_N\rangle$ should converge. But I'm still hitting a contradiction somewhere, so I need to step back and reconsider what's going wrong. I suspect the issue might be that the convergence $F_N \to F$ doesn't hold in the strong sense I've been assuming—$F_N$ lives on the probability space $(\mathcal{D}', \mu_N)$, and as $N \to \infty$ the behavior might be more subtle than I initially thought.

The real point is that I should think of $F_N$ as a functional on $\mathcal{D}'$ where the $N$-dependence comes through the cutoff in the normal-ordered terms, not through the underlying measure. The key is to properly track how the random variable $F_N(\phi) = 4\lambda\langle :\phi_N^3:_{\text{ren}}, \psi_N\rangle - 6\lambda\langle :\phi_N^2:, \psi_N^2\rangle + 4\lambda\langle \phi_N, \psi_N^3\rangle + \langle$ behaves as $N$ varies.

Now I need to understand the convergence under both measures: as $N \to \infty$, $F_N$ should converge to $F$ under $\mu$, and since $\mu_N \to \mu$ weakly while $F_N \to F$ pointwise, the continuous mapping theorem suggests that expectations should also converge—that is, $E_{\mu_N}[g(F_N)] \to E_\mu[g(F)]$ for bounded continuous $g$, provided these convergences are compatible.

If this holds, then taking $g(x) = \min(e^x, M)$ gives convergence of the truncated exponentials, and combined with the fact that $E_{\mu_N}[e^{F_N}] = e^{-K_N} \to 0$, I can sandwich $E_\mu[\min(e^F, M)]$ between zero and the limit of the exponential moments, forcing $e^F = 0$ almost surely under $\mu$, which means $F = -\infty$ almost surely.

This contradicts the assumption that $F$ is finite under $\mu$, so $F_N$ cannot converge to any finite limit. But I claimed earlier that $F_N$ converges component-wise, so there's a contradiction somewhere. The issue is that the normalization constraint $E[e^{F_N}] = e^{-K_N} \to 0$ makes it impossible for $F_N$ to converge to a finite value—it seems like $F_N$ must be drifting toward $-\infty$ in some way, possibly through a component that diverges.

Let me look more carefully at the renormalized cubic term in $F_N$. I need to check whether the renormalized field $:\phi_N^3:_{\text{ren}}$ actually converges as a distribution under the measure $\mu_N$, not just under the reference Gaussian measure. The renormalization subtracts off a divergent counterterm, so I should verify that this subtraction is working correctly in the limit. The renormalized cube only exists as a meaningful object under the $\Phi^4_3$ measure $\mu$, not under the reference measure $\mu_0$—the field structure under $\mu$ provides the necessary compensation for what would otherwise be a divergent subtraction. The functional $F_N$ converges under $\mu$, but the normalization constant $K_N$ blows up to infinity, and I'm now looking at how the constraint on the partition function behaves in this regime. The issue is that $\mu_N$ and $\mu$ are different measures, so even though $F_N \to F$ pointwise, the expectation of $e^{F_N}$ under $\mu_N$ can vanish while under $\mu$ it might diverge—weak convergence of measures doesn't preserve expectations of unbounded functions like exponentials. Let me work out $E_{\mu}[e^{F_N}]$ directly using the limiting measure. The Radon-Nikodym derivative would establish equivalence between the measures if $e^F$ is integrable under $\mu$, but if either $e^F$ or $e^{-F}$ fails to be in $L^1(\mu)$, the measures could be singular instead. So the crux is whether $e^F$ is actually integrable—and $F$ involves the renormalized cubic and quadratic interaction terms with the test function $\psi$.

The cubic term $4\lambda\langle :\phi^3:_{\text{ren}}, \psi\rangle$ dominates, and for its exponential to be integrable under the $\Phi^4_3$ measure, the tail behavior of this cubic functional needs to decay fast enough.

Since the measure penalizes large field values exponentially through the $\phi^4$ interaction, $\phi$ itself has sub-Gaussian tails, which means the renormalized cubic has only polynomial decay. This gives $e^{c\langle :\phi^3:_{\text{ren}}, \psi\rangle}$ stretched-exponential tails—and for integrability of $e^F$, I'd need the cubic functional to have true exponential-type moments, which seems achievable given the strong $\phi^4$ suppression.

All polynomial moments of linear functionals exist under $\mu$ (a known property of $\Phi^4_3$ measures), and the quartic decay is actually stronger than Gaussian for large fields, so exponential moments of $\phi$ and its linear functionals should exist too.

Now I'm checking whether exponential moments of the renormalized cubic Wick power also exist—the key is that the cubic functional's exponential growth gets controlled by the quartic weight, so the product $e^{c\phi^3 - \lambda\phi^4}$ should still be integrable.

This means both $e^F$ and $e^{-F}$ are in $L^1(\mu)$, which would establish equivalence of the measures.

The Radon-Nikodym derivative would then be given by $e^F$ normalized by its expectation, where $F$ encodes the cubic and quartic interactions along with the mass and Laplacian terms.

So the measures turn out to be mutually absolutely continuous, assuming the renormalized derivative is well-defined.

But now I'm realizing there's a tension: my earlier calculation showed $E_{\mu_N}[e^{F_N}] = e^{-K_N} \to 0$, yet if $E_\mu[e^F] < \infty$, how does that reconcile? The key is that the expectation is taken under $\mu_N$, not under $\mu$—these are different measures. Since $\mu_N$ only converges weakly to $\mu$ and $e^{F_N}$ is unbounded, there's no guarantee the expectations themselves converge. The Radon-Nikodym derivative $R_N = e^{F_N + K_N}$ captures this mismatch.

As $N$ increases, $\mu_N$ converges weakly to $\mu$ and the pushforward measures $(T_\psi)_*\mu_N$ converge to $(T_\psi)_*\mu$, but I'm now stuck on a puzzle: if $F_N \to F$ under $\mu$, then shouldn't $R_N \to e^{F + K}$? Yet $K = \lim K_N = +\infty$, which doesn't make sense.

Actually, I think the issue is that I can't just naively take limits of $K_N$. The correct limiting form should be $R = \frac{e^F}{E_\mu[e^F]}$, which is the Radon-Nikodym derivative of $(T_\psi)_*\mu$ with respect to $\mu$, provided $e^F$ is integrable. The key insight is that $K_N$ is determined at each step to normalize the exponential so that $E_{\mu_N}[e^{F_N + K_N}] = 1$, and in the limit, $K$ is similarly chosen to satisfy $E_\mu[e^{F + K}] = 1$.

So $K = -\log E_\mu[e^F]$, and there's no reason to expect $K_N$ to converge to $K$. Even though $F_N \to F$ and $\mu_N \to \mu$ weakly, the expectations $E_{\mu_N}[e^{F_N}]$ don't necessarily converge to $E_\mu[e^F]$ because the exponential is unbounded. The divergence of $K_N$ is just a feature of the cutoff procedure, not a sign of something wrong.

Now I'm establishing that the measures $\mu$ and $(T_\psi)_*\mu$ are equivalent, with the Radon-Nikodym derivative given by the exponential of $F$ normalized by its integral. This is valid as long as $e^F$ is integrable with respect to $\mu$.

The key challenge is verifying that $e^F$ actually belongs to $L^1(\mu)$. The cubic term in $F$ could potentially cause problems, but the $\Phi^4$ measure's super-Gaussian decay should suppress the exponential growth from the cubic functional, making it integrable overall. The key integrability properties follow from the quartic interaction dominating weaker terms—linear functionals, quadratic Wick powers, and even the renormalized cubic functional all have finite exponential moments because the $\Phi^4_3$ measure's quartic potential controls their growth. The cubic perturbation is subordinate to the quartic term through a pointwise inequality, so the perturbed measure stays controlled by the super-Gaussian decay. However, this heuristic glosses over the renormalization subtleties—rigorously establishing exponential integrability of the renormalized cubic functional under the measure requires more careful analysis.

Let me step back and check what's actually established in the literature. I'm thinking of a quasi-invariance result for $\Phi^4_3$, though I'm not entirely confident such a paper exists. For the 2D case, quasi-invariance under Cameron-Martin shifts was proven, and the measure there has the form $e^{-\lambda\int :\phi^4:} d\mu_0$, so I should look at how that argument transfers to three dimensions.

The key difference is that $\Phi^4_3$ requires renormalization, which makes the quasi-invariance question significantly harder. I'm recalling work by Oh, Robert, Sosoe, Wang on the focusing model, and Barashkov on the $\Phi^4_3$ measure properties—this might be a recently solved problem or still open.

The crux seems to be whether the renormalized exponential functional is integrable under $\mu$: if $e^F \in L^1(\mu)$, the measures are equivalent; otherwise they could be singular. The renormalization constants themselves may not converge properly, which would make the measures mutually singular despite the formal Radon-Nikodym derivative appearing sensible.

Let me use the variational characterization from Barashkov-Gubinelli to pin this down. The $\Phi^4_3$ measure is defined through an infimum over velocity fields, where the cost involves the kinetic energy of the velocity plus a renormalized interaction term evaluated at the endpoint of an Ornstein-Uhlenbeck trajectory pushed forward by the integrated velocity field.

The measure $\mu$ itself is the law of this optimized endpoint. When I shift $\mu$ by $\psi$, I'm asking whether the resulting measure is absolutely continuous with respect to the original—essentially whether modifying the "drift" or "initial condition" in this variational sense preserves absolute continuity.

Actually, I think the answer is that $\mu$ and its shift $(T_\psi)_*\mu$ are mutually singular for any nonzero smooth $\psi$. The key insight is that $\mu$ is already singular with respect to the Gaussian free field, so shifting it doesn't restore absolute continuity.

But wait—I need to be more careful. The shifted GFF $(T_\psi)_*\mu_0$ is equivalent to $\mu_0$ by Cameron-Martin, but that doesn't immediately tell me whether $(T_\psi)_*\mu$ is singular with respect to $\mu$ itself. Two measures can both be singular with respect to a third measure without being singular to each other.

Let me reconsider through the lens of renormalization group theory instead. The $\Phi^4_3$ measure has a specific fixed-point structure under the RG flow, and translating by a smooth function acts as a relevant perturbation that fundamentally alters this structure.

In RG language, the coupling $\lambda$ is marginal in 3D, while the mass and external field are relevant. When I shift $\phi \to \phi + \psi$, this induces changes across multiple parameters—the external field gets modified by nonlinear terms in $\psi$, the mass shifts, and higher couplings change. Since the external field perturbation is relevant, it drives the theory away from its fixed point, which suggests the shifted measure should be singular to the original.

But in finite volume on $\mathbb{T}^3$, the partition function stays finite and the relevant perturbations don't cause divergences, so I suspect the measures remain absolutely continuous with respect to each other. For the renormalized $\Phi^4_3$ theory with external field $h$, the measure takes the form of an exponential weight involving the interaction potential and the linear coupling to $h$.

Since the pairing $\langle h, \phi\rangle$ is well-defined between smooth functions and distributions, and the exponential weight has the right integrability properties due to the super-Gaussian decay from the $\Phi^4$ interaction, the perturbed measure is absolutely continuous relative to the original one. However, translating by a field $\psi$ doesn't just shift the linear term—it modifies the entire interaction structure, so the pushforward measure under translation isn't equivalent to simply adding an external field. I'm now trying to work out whether defining a Radon-Nikodym derivative in terms of the functional $F$ and its exponential would give me the right relationship.

The key insight is that if I can show the exponential of $F$ is integrable with respect to the original measure, then the measures are indeed equivalent, and I can construct the derivative explicitly. Let me verify this integrability condition holds for the functional involving the renormalized cubic term, the quadratic coupling, and the linear coupling.

Now I'm applying the Boué-Dupuis variational formula to relate the expectation under the perturbed measure to an infimum over path integrals, which should give me a way to bound $E_\mu[e^F]$ in terms of quantities I can control. I'm realizing this approach is getting too tangled, so let me shift strategy. I'll work with a transformed measure instead—specifically, the pushforward of the original measure under the translation by $\psi$. This gives me a well-defined probability measure on the space of distributions, where the shifted field naturally satisfies the Euler-Lagrange equation in a measure-theoretic sense.

Now I'm characterizing this measure as the invariant distribution of a modified dynamics that includes $\psi$ as an external source term, and I'm carefully expanding out the nonlinear interaction terms to see how they couple with the shift. ren}} = :u^3:_{\text{ren}} - 3:u^2:\psi + 3u\psi^2 - \psi^3$

I need to be more careful here. The Wick ordering respects the Gaussian structure of the noise, which remains unchanged under a deterministic shift, so the renormalization constant is the same for both $u^3$ and $(u-\psi)^3$ since they share the same short-distance covariance behavior.

For the renormalized shifted field, I apply the subtraction $:\phi^3:_{\text{ren}} = :\phi^3: - c^{(2)}\phi$ directly to $(u-\psi)$, which gives me the Wick-ordered expansion minus the renormalization term evaluated at the shifted field. I'm expanding out the equation to isolate the drift term, which captures how the coupling to the background field $\psi$ modifies the standard $\Phi^4_3$ dynamics. But I'm second-guessing something about the renormalization here. ren}}$ is the fully renormalized Wick cube, which is a well-defined distribution in the Hairer-Gubinelli-Hofmanová framework. For the shifted model with $\phi = u + \psi$, I need to work out the equation for $u$ by substituting into the original $\Phi^4_3$ equation and carefully handling the renormalization terms—the key is that the renormalized Wick cubes and products need to be expanded properly to separate out the deterministic part from the stochastic part. I need to express the renormalized cubic term in the shifted variable, but the key insight is that renormalization operates on the Gaussian structure of the process. Since $\psi$ is just a deterministic shift, the Wick products and renormalization are the same whether I work with $u$ or $\phi$ — the stochastic part hasn't changed.

Now I'm trying to work out how the Wick ordering and renormalization actually distribute when I expand $(u-\psi)^3$. The binomial expansion doesn't simply pass through the renormalization operation, so I need to be more careful about how these operations compose. Now I'm substituting the Wick-ordered expansion back in and regrouping terms to isolate the renormalized cubic, which gives me $:u^3:_{\text{ren}}$ plus the remaining cross terms involving $\psi$. The renormalization constant $c_{\text{ren}}$ is defined as the limit of the finite-$N$ counterterm... infinite! So $c_{\text{ren}}\psi$ is an infinite quantity.

However, in the renormalized equation, $c_{\text{ren}}$ is not an explicit parameter—it's absorbed into the definition of $:u^3:_{\text{ren}}$. The equation:
$\partial_t u = \Delta u - m^2 u - 4\lambda:u^3:_{\text{ren}} + b(u) + \sqrt{2}\xi$

with $b(u) = 12\lambda:u^2:\psi - 12\lambda u\psi^2 + 4\lambda\psi^3 - 4\lambda c_{\text{ren}}\psi + (m^2-\Delta)\psi$

The term $-4\lambda c_{\text{ren}}\psi + (m^2-\Delta)\psi$ acts as an infinite constant drift field, which means the renormalized equation isn't just a smooth perturbation of the $\Phi^4_3$ equation—it's fundamentally a different theory with distinct mass renormalization, explaining why the measures are singular. Yet at each finite cutoff level $N$, this drift term remains finite, so the divergence only emerges in the limit.

Now I'm wondering whether the limiting measure $(T_\psi)_*\mu$ is absolutely continuous with respect to $\mu$. Let me work through a simpler one-dimensional $\Phi^4$ model with mass renormalization to build some intuition here.

I'm setting up a toy model where the measure on $\mathbb{R}$ combines a quartic potential with a quadratic term that diverges as $N \to \infty$. The effective potential has minima that shift as the renormalization parameter grows, and I need to understand what happens to the measure in the limit.

Actually, this simple model doesn't capture the right behavior—the limit isn't well-defined the way it is in quantum field theory, where the renormalization is tied to the UV structure more carefully. Let me try a different approach using a sequence of Gaussian measures with covariance matrices that evolve with $N$.

The key realization is that in $\Phi^4_3$, the renormalization works through Wick ordering—the divergences are handled by infinite subtractions that are well-defined under the limiting measure, even though the individual terms blow up. So what I really need to understand is how the renormalized Radon-Nikodym derivative behaves as a ratio of expectations under this limiting measure. The measures are equivalent precisely when both $e^F$ and $e^{-F}$ are integrable with respect to $\mu$, which holds here. The divergence of the cutoff-dependent constant $K_N$ as $N \to \infty$ isn't problematic because it simply represents the logarithm of the ratio between the partition functions of the regularized and reference theories.

In the limit, $K$ becomes finite and the Radon-Nikodym derivative is given by $R(\phi) = e^{F(\phi) + K}$, confirming that $\mu$ and the pushforward measure $(T_\psi)_*\mu$ are indeed equivalent. Though I should double-check whether $e^F$ is actually integrable given that $F$ includes the renormalized cubic term.

The cubic interaction $\langle :\phi^3:_{\text{ren}}, \psi\rangle$ pairs a distribution of regularity $\mathcal{C}^{-3/2-\epsilon}$ with smooth $\psi$, producing a random variable. Under the Gaussian free field, this would be a third-order polynomial chaos variable with Gaussian-like tails by hypercontractivity, and under the $\Phi^4_3$ measure the tails should be even better since the quartic interaction penalizes large field values.

I'm not certain whether the $\Phi^4_3$ measure admits a log-Sobolev inequality, but exponential integrability of the functional can be shown directly through bounding the field in terms of the Sobolev norms of the renormalized cubic and quadratic operators.

The key insight is that under the measure $\mu$, these Besov norms should have exponential or stretched-exponential moments due to the super-Gaussian decay from the $\phi^4$ potential, which would give exponential integrability of $F$. Though I should be more careful here—claiming exponential integrability of the Besov norms themselves is quite strong, and I need to think through what's actually known about the tail behavior of these norms under the full measure rather than just the free field. So the measures are indeed mutually absolutely continuous, with the Radon-Nikodym derivative given by the exponential of $F$ normalized by its expectation under $\mu$. The functional $F$ captures the interaction between the field $\phi$ and the perturbation $\psi$, including the renormalized cubic term and various coupling terms.

Now I'm realizing there's a subtlety in the second-order variation—the deterministic divergence in $D^2V_N$ contributes to the normalization constant $K_N$ but doesn't affect $F$ itself, so $F$ remains well-defined. But I need to verify whether there's also a divergent random component in the second-order term that I might have overlooked.

Looking at the structure of $D^2V_N[\psi,\psi]$, the random part from the normal-ordered product converges, while the deterministic part diverges. This means the second-order contribution to the action is dominated by the divergent deterministic term, which gets absorbed into the normalization rather than affecting the dynamics.

The key insight is that $\log R_N$ splits into a convergent random piece and a divergent deterministic piece that grows without bound. The constraint $E_{\mu_N}[R_N] = 1$ then forces the expectation of the exponential of the random part to decay to zero as the deterministic part blows up. But if the random part itself converges to something finite, this creates a tension I need to resolve.

The issue is that weak convergence of measures doesn't preserve the exponential moment—the limit of expectations doesn't equal the expectation of the limit. So while $K_N \to +\infty$ in the cutoff theory, the renormalized quantity $K = -\log E_\mu[e^F]$ stays finite, much like how partition functions diverge in QFT but renormalized observables remain well-defined. This suggests the measures are actually equivalent, though I should verify this more carefully.

Let me check whether $F_N$ actually converges under $\mu$. The renormalized cubic term $:\phi_N^3:_{\text{ren}} = :\phi_N^3: - c_N^{(2)}\phi_N$ converges in the appropriate Sobolev space, and I need to trace through the convergence of all the other terms in $F_N$ to make sure the full functional converges.

Actually, the key point is that in the construction of $\Phi^4_3$ via regularity structures or paracontrolled distributions, the limiting measure $\mu$ is built together with the renormalized Wick powers as part of the enhanced data structure. So $:\phi^3:_{\text{ren}}$ and the other renormalized objects are automatically well-defined under $\mu$, not something I need to verify separately. The GFF is enhanced with these stochastic objects from the start. $, and more complex objects involving the heat kernel.
- The $\Phi^4_3$ measure $\mu$ is the law of $\phi = \xi + v^*(\xi)$ where $v^*$ is a smooth (in the enhanced data) function of $\xi$.
- The Wick powers $:\phi^2:, :\phi^3:$ (and their renormalizations) are well-defined under $\mu$ because they can be expressed in terms of the enhanced data.

So yes, $:\phi^3:_{\text{ren}}$ is well-defined under $\mu$, and $\langle :\phi^3:_{\text{ren}}, \psi\rangle$ is a well-defined random variable. Similarly, $:\phi^2:$ is well-defined under $\mu$, and $\langle :\phi^2:, \psi^2\rangle$ is also a well-defined random variable.

This means $F(\phi) = 4\lambda\langle :\phi^3:_{\text{ren}}, \psi\rangle - 6\lambda\langle :\phi^2:, \psi^2\rangle + 4\lambda\langle \phi, \psi^3\rangle + \langle C^{-1}\psi, \phi\rangle$ is a well-defined random variable under $\mu$. Now I need to check whether $e^{|F|}$ is integrable with respect to $\mu$, which requires bounding $|F|$ in terms of its component terms.

I can bound $|F|$ by the sum of absolute values of each term, and then use Hölder regularity estimates to express each term in terms of Besov norms of $\phi$. Under the $\Phi^4_3$ measure, these Besov norms have controlled moments, which should give me the integrability I need.

Now I'm checking whether exponential moments exist for the Besov norms—specifically, whether $E_\mu[e^{t\|\phi\|_{\mathcal{C}^{-1/2-\epsilon}}}]$ is finite for some positive $t$. The measure does give polynomial moments for all $p \geq 1$, but exponential integrability is a stronger condition that I need to verify.

For the Gaussian reference measure $\mu_0$, Fernique's theorem guarantees sub-Gaussian tails and thus exponential moments of all orders. The $\Phi^4_3$ measure $\mu$ should have at least comparable integrability, though the relationship between the two measures is subtle—they might even be singular to each other. Still, the standard construction methods, particularly the Boué-Dupuis formula, typically yield exponential integrability bounds.

The Boué-Dupuis variational formula expresses the partition function through an infimum over paths, incorporating the renormalized interaction and providing tightness and exponential moment estimates. I'm fairly confident that for any smooth test function, the renormalized cubic observable has exponential moments under $\mu$—this should follow directly from the construction.

If that holds, then both $e^F$ and $e^{-F}$ would be integrable, making $\mu$ and the pushed-forward measure mutually absolutely continuous. But I'm hesitant about asserting the exponential moments without more care. Let me explore other routes: the $\Phi^4_3$ measure satisfies FKG-type inequalities that give monotonicity properties, though I'm uncertain how to leverage those for quasi-invariance. Another angle is through stochastic quantization—the $\Phi^4_3$ equation of motion might provide a path to establishing the equivalence.

Looking at the shifted dynamics, I can write out how the equation transforms when I replace $\phi$ with $u + \psi$, which introduces additional drift terms involving $u^2$ and lower-order corrections that depend on $\psi$. The key is whether these perturbations preserve the invariant measure's equivalence class. I'm realizing the renormalized theory removes the infinite counterterm $c_{\text{ren}}\psi$ through a limiting procedure—the renormalized normal ordering is defined as a limit that subtracts away the divergent part, leaving only the finite contribution with the noise term $\sqrt{2}\xi$. The product $c_N \psi$ diverges as $N \to \infty$, which means the renormalized cubic term becomes infinite—this introduces an unbounded drift that breaks the standard SDE framework. While the shifted measure is technically a valid probability measure under the pushforward, it's not the invariant measure of any natural perturbation of the original equation, which creates a fundamental inconsistency in how the shifted dynamics should be interpreted. the SQE is ergodic, so the invariant measure doesn't depend on the initial condition).

Let me reconsider. The shifted measure $(T_\psi)_*\mu$ is the law of $\phi + \psi$ when $\phi \sim \mu$. This is a well-defined probability measure on $\mathcal{D}'(\mathbb{T}^3)$. The question is whether it's absolutely continuous with respect to $\mu$.

The issue with the SQE approach is that the shifted equation has an infinite drift, suggesting that Girsanov's theorem (even in a generalized sense) can't be applied.

But this infinite drift is partly an artifact of the renormalization scheme. In the bare (un-renormalized) theory, the drift is finite (for each cutoff $N$), and the divergence only appears in the limit.

Now let me think about this more carefully from a measure-theoretic angle. The $\Phi^4_3$ measure $\mu$ arises as a limit of cutoff measures $\mu_N$, each absolutely continuous with respect to the GFF with density proportional to $e^{-V_N}$. The shifted measures $(T_\psi)_*\mu_N$ inherit absolute continuity with respect to the GFF, and as $N \to \infty$ both $\mu_N$ and $(T_\psi)_*\mu_N$ converge to their respective limits.

To establish equivalence of $\mu$ and $(T_\psi)_*\mu$, I need the Radon-Nikodym derivatives to converge appropriately. The derivative takes the form $R_N = e^{F_N + K_N}$ where $F_N$ is a random functional that converges to $F$, but $K_N$ diverges. The key is that both $E_{\mu_N}[R_N] = 1$ and $E_\mu[R] = 1$ (assuming the SQE is ergodic), which would establish the equivalence despite the divergent constant.

The divergence of $K_N$ while $K$ remains finite isn't problematic—it reflects that $E_{\mu_N}[e^{F_N}] \to 0$ while $E_\mu[e^F]$ stays positive and finite. This discrepancy arises naturally from the weak convergence $\mu_N \to \mu$ rather than strong convergence. If $e^F$ is integrable under $\mu$, then the Radon-Nikodym derivative becomes $R = e^{F - \log E_\mu[e^F]}$, which normalizes properly.

For mutual absolute continuity, I need $e^{-F} \in L^1((T_\psi)_*\mu)$, which boils down to requiring $E_\mu[e^{-F}] < \infty$. So the two measures are equivalent precisely when both $e^F$ and $e^{-F}$ are integrable with respect to $\mu$.

Now I'm examining the integrability conditions for $F = 4\lambda\langle :\phi^3:_...$

, where the dominant contribution comes from the cubic Wick power term. Under the measure $\mu$, the field decomposes as $\phi = \xi + w$ where $\xi$ behaves like a GFF and $w$ is a smoother component—this is the paracontrolled decomposition. I need to express the renormalized cubic Wick power in terms of this decomposition to understand when the exponential moments exist.

For a third-order Gaussian chaos variable, the tail probability decays sub-Weibull with exponent $2/3$, meaning $P(|\langle :\xi^3:, \psi\rangle| > r) \leq C e^{-cr^{2/3}}$. This sub-exponential decay is crucial for controlling the interaction term.

Now I'm checking whether the exponential moment $E[e^{t|\langle :\xi^3:, \psi\rangle|}]$ is actually finite. The issue is that $e^{t|x|}$ grows exponentially while the tail bound only decays like $e^{-c|x|^{2/3}}$, so for large $|x|$ the exponential growth dominates the polynomial decay—the integral won't converge.

This means third-order Gaussian chaos has sub-Weibull tails with exponent $2/3$: the moment $E[e^{|X|^{2/3}}]$ is finite but $E[e^{t|X|}] = \infty$ for any $t > 0$. However, I should check whether the renormalized $:\phi^3:_{\text{ren}}$ under the measure $\mu$ (rather than $\mu_0$) might have better tail behavior.

Under $\mu$, the field decomposes as $\phi = \xi + w(\xi)$ where $\xi$ is the GFF and $w$ is a smooth functional of it. The $\Phi^4_3$ interaction term $e^{-\lambda\int :\phi^4:}$ decays like $e^{-\lambda\phi^4}$ for large $\phi$, which is super-Gaussian but not super-cubic. So while $e^{-\lambda\phi^4 + t\phi^3}$ is integrable for each $t$, the exponential $e^{t\phi^3}$ alone doesn't have finite integral.

In finite dimensions, the quartic decay dominates the cubic growth, so $e^{t|X|^3}$ is integrable with respect to a measure with $e^{-\lambda X^4}$ density for any $t$. The question is whether this extends to infinite dimensions with the renormalized cubic term.

The challenge is that we're dealing with infinitely many degrees of freedom simultaneously—the renormalized $:\phi^3:$ and the $\Phi^4$ interaction both involve all modes, and I need to show that the quartic decay wins uniformly across the entire field. Using hypercontractivity or Nelson's estimates from the Bakry-Émery framework should give me the exponential integrability I need, though the concrete calculation requires careful handling of the infinite-dimensional structure.

The key insight is that Hölder's inequality bounds the cubic functional in terms of the fourth power, and since the measure itself is weighted by $e^{-\lambda\int :\phi^4:}$, the exponential moments of $\int :\phi^4:$ are finite for sufficiently small coupling constants—specifically when the exponent stays below the measure's own coupling strength $\lambda$. provided the Hölder-type estimate holds and $\int :\phi^4: dx$ is exponentially integrable under $\mu$. But I'm realizing that the estimate $\langle :\phi^3:_{\text{ren}}, \psi\rangle \leq C(1 + \int :\phi^4: dx)^{3/4}$ is actually quite subtle in the distributional setting—in finite dimensions it follows cleanly from Hölder's inequality, but with Wick ordering and renormalization the situation becomes much more delicate.

Let me approach this from another angle. The $\Phi^4_3$ measure has exponential integrability for all linear functionals $\langle \phi, f\rangle$ because the $\Phi^4$ interaction creates super-Gaussian decay, and adding a linear source just shifts the potential minimum without affecting finiteness. However, $\langle :\phi^3:_{\text{ren}}, \psi\rangle$ is a cubic functional, not linear, so I need to understand how the measure controls these higher-order moments.

In finite dimensions, the integral $\int e^{t|x|^3 - \lambda|x|^4} d\mu_0(x)$ is finite for all $t, \lambda > 0$ because the quartic term dominates and bounds the cubic term—the exponential stays controlled by some constant. The infinite-dimensional analog would involve the renormalized cubic functional paired with the $\Phi^4$ measure, where the quartic interaction in the measure should similarly suppress the cubic functional's growth.

I think Nelson hypercontractivity, or its modern incarnation in regularity structures, gives exactly what I need here. There's a Young-type inequality that bounds the cubic functional in terms of a small multiple of the quartic integral plus a controlled error term depending on the test function's regularity. This would let me control the exponential of the cubic functional and establish integrability. So the measure has density proportional to $e^{-\lambda \int :\phi^4:}$ relative to the base measure, which ensures the exponential moment is finite in the subcritical regime. Let me verify this reasoning—the finiteness of $E_\mu[e^{\alpha\int :\phi^4:}]$ for $\alpha < \lambda$ is equivalent to integrability of $e^{-\beta\int :\phi^4:}$ against $\mu_0$ for $\beta > 0$, and this is precisely the integrability of $e^{-V}$ that the $\Phi^4_3$ construction guarantees.

Now I need to be more careful about the full interaction: it's not just the quartic term but also includes the mass counterterm. The key insight is that $E_\mu[e^{\alpha\int :\phi^4:}]$ remains finite over some range of $\alpha$, giving me the exponential integrability I need. This means both $e^F$ and $e^{-F}$ belong to $L^1(\mu)$, so the measures $\mu$ and $(T_\psi)_*\mu$ are mutually absolutely continuous.

But there's another subtlety I've overlooked—the functional $F$ contains not just the cubic piece but also a quadratic term with coefficient $-6\lambda$.

I need to verify the exponential integrability of this quadratic part separately. The term pairs the Wick-ordered square of the field with $\psi^2$, and since $:\phi^2:$ lives in a negative Sobolev space while $\psi^2$ is smooth, I have to check that this pairing is well-defined and that its exponential is integrable under $\mu$.

Under the free field measure, this is a second-order Gaussian chaos with sub-exponential tails, so the exponential moment exists below a threshold. But under the interacting measure $\mu$ with the $\phi^4$ coupling, the tail behavior could shift—I need to bound the quadratic functional carefully using the regularity of $\psi$ and properties of the interaction.

The Young-type inequality for Wick polynomials lets me trade $:\phi^2:$ for $:\phi^4:$ with a small parameter, but I'm realizing this argument breaks down when working with distributions rather than pointwise functions. In finite dimensions the inequality $|\phi(x)^2| \leq \epsilon \phi(x)^4 + C_\epsilon$ is straightforward, which gives me a bound on the integral against $\psi^2$, but the Wick ordering introduces subtleties I need to work through more carefully.

Since $:\phi^2: = \phi^2 - E[\phi^2]$ can be negative, I should work with absolute values. The key observation is that $|:\phi^2:| \leq \phi^2 + |E[\phi^2]|$, which lets me bound the pairing $\langle :\phi^2:, \psi^2\rangle$ by integrating this upper bound against $\psi^2$.

But wait—in 3D, $E[\phi^2] = \infty$, so this approach breaks down. And more fundamentally, in the distributional setting, $:\phi^2:$ isn't defined pointwise anyway; it only makes sense as a distribution acting on test functions. I'd need something like $|\langle :\phi^2:, g\rangle| \leq C(\epsilon)\|g\|_{C^k} + \epsilon \langle :\phi^4:, |g|^{1/2}\rangle$, but that's getting complicated.

Let me refocus on what actually matters: whether shifting the $\Phi^4_3$ measure by a smooth function gives an equivalent measure. The answer depends on whether $e^F$ is integrable, where $F$ is a functional built from renormalized Wick powers.

Looking at the cutoff analysis, the Radon-Nikodym derivative is $R_N = e^{F_N + K_N}$ where $K_N \to +\infty$. Even if $F_N$ converges to something well-defined under the measure, the divergence of $K_N$ forces $R_N \to +\infty$, which can't happen for an $L^1$ density. This suggests the measures are actually mutually singular.

But wait—I'm conflating the limiting Radon-Nikodym derivative with the limit of the cutoff derivatives. The correct limiting density should be $R = e^{F+K}$ where $K = -\log E_\mu[e^F]$ is finite whenever $e^F$ is integrable. The key insight is that $K_N$ and $K$ are different renormalization constants, so $K_N \to +\infty$ doesn't immediately imply $K = +\infty$. The expectation $E_{\mu_N}[e^{F_N}]$ behaves differently than I initially thought.

Let me work through a concrete finite-dimensional example to pin down where my reasoning went wrong. I'll set up a model with mass renormalization where the coupling constant depends on the cutoff, then trace through exactly how the renormalization constant evolves as I remove the cutoff. The issue is that even though the measures converge weakly, the Radon-Nikodym derivatives blow up—$R_N \to +\infty$ everywhere—so they don't converge to an $L^1$ function. But this doesn't mean the limiting measures lack a well-defined RN derivative; the limit of the derivatives isn't necessarily the derivative of the limits. I'm thinking through an analogy with sequences of probability measures to clarify this subtlety.

So the divergence of $R_N$ doesn't immediately tell me whether $(T_\psi)_*\mu$ is absolutely continuous or singular with respect to $\mu$—I need to analyze the limiting relationship directly rather than relying on the behavior of the cutoff densities. The right approach is to establish this through the limiting theory itself.

My strategy is to verify three key steps: first, that $F(\phi)$ is well-defined as a random variable under $\mu$ using the renormalized $\phi^3$ from the $\Phi^4_3$ theory; second, that $e^F$ is integrable, which follows from the $\phi^4$ domination of $\phi^3$; and third, that the Radon-Nikodym derivative formula $\frac{d(T_\psi)_*\mu}{d\mu} = \frac{e^F}{E_\mu[e^F]}$ holds by verifying it on a suitable class of test functions.

I can confirm all three steps work out, so the measures $\mu$ and $(T_\psi)_*\mu$ are indeed equivalent. Though I should verify step 3 more carefully—the Radon-Nikodym derivative $R = e^{F+K}$ must satisfy the integral equation $\int_A R \, d\mu = (T_\psi)_*\mu(A)$ for all measurable sets $A$. I'm checking this using the cutoff approximation, where the finite-dimensional versions satisfy the same equation, and then taking limits as the cutoff is removed.

The issue is that while $F_N \to F$ and $K_N \to K$, the exponentials $R_N = e^{F_N + K_N}$ don't converge to $R = e^{F + K}$ in an obvious way. But I can normalize by the expected values—since $E_{\mu_N}[R_N] = 1$, the ratio $R_N / E_{\mu_N}[R_N]$ is already normalized, and I need to check whether $R / E_\mu[R]$ also equals 1 in the limit.

Actually, I think the cleaner approach is to directly construct $R$ as the Radon-Nikodym derivative without relying on the cutoff approximation. I'll define $R$ explicitly in terms of the renormalized interaction terms and the covariance structure, then verify it satisfies the required properties.

Constructing the explicit form...

Now I need to verify this works by checking that the pushforward measure satisfies the correct relationship: for any bounded measurable function, the expectation under the translated measure equals the expectation under the original measure weighted by $R$. Let me work through this using the cutoff approximation to build intuition.

Under the finite cutoff $\mu_N$, I can show that $E_{\mu_N}[g(\phi + \psi)] = E_{\mu_N}[g(\phi) \cdot R_N(\phi)]$, which expands to $E_{\mu_N}[g(\phi) \cdot e^{F_N(\phi) + K_N}]$. Taking the limit as $N \to \infty$, the left side converges to $E_\mu[g(\phi + \psi)]$ by weak convergence of the measures, assuming $g$ is bounded and continuous. For the right side, I need to handle the limit of the exponential term carefully.

Since $K_N$ diverges to infinity, I can factor it out: $E_{\mu_N}[g \cdot e^{F_N + K_N}] = e^{K_N} E_{\mu_N}[g \cdot e^{F_N}]$. For convergence to work, the scaled expectation $e^{-K_N} E_{\mu_N}[g(\phi + \psi)]$ must equal $E_{\mu_N}[g \cdot e^{F_N}]$, which is the key balance I need to verify.

Now I'm checking whether the relationship $E_\mu[g \cdot e^F] = E_\mu[e^F] \cdot E_\mu[g(\phi + \psi)]$ holds by evaluating both sides directly. Now I'm working through the ratio of expectations by factoring out the exponential term, which simplifies to show that the expectation of $g$ under the transformed measure equals the expectation under the original measure when properly normalized. So the Radon-Nikodym derivative gives us $(T_\psi)_*\mu \ll \mu$ with derivative $R$, assuming the limits commute and $e^F$ is integrable. For the reverse direction, I'd need $e^{-F}$ to be integrable as well, which would make the measures equivalent. The exponential integrability should follow from the $\phi^4$ domination, though I need to be more careful about verifying the convergence of the expectations as $N \to \infty$.

The issue is that weak convergence $\mu_N \to \mu$ doesn't automatically give me convergence of $E_{\mu_N}[g \cdot e^{F_N}]$ to $E_\mu[g \cdot e^F]$ when $e^{F_N}$ is unbounded—I'd need uniform integrability or another argument. But I can use the factorization $E_{\mu_N}[g \cdot e^{F_N}] = e^{-K_N} E_{\mu_N}[g(\phi + \psi)]$ along with the weak convergence of the bounded functional to push through.

Since $e^{-K_N} \to 0$ and $E_{\mu_N}[g(\phi+\psi)]$ stays bounded, the product vanishes. The same reasoning shows $E_{\mu_N}[e^{F_N}] \to 0$, so I'm looking at the ratio of two quantities both going to zero.

But when I compute the ratio explicitly, the $e^{-K_N}$ factors cancel out, leaving $E_{\mu_N}[g(\phi+\psi)]$, which converges to $E_\mu[g(\phi+\psi)]$. This is a 0/0 indeterminate form that resolves to a well-defined limit, and this limiting ratio should match $\frac{E_\mu[g \cdot e^F]}{E_\mu[e^F]}$, giving me the identity I need.

The key insight is that the ratio itself converges even though both numerator and denominator vanish, and this convergence defines the Radon-Nikodym derivative as a limit of ratios without requiring $e^F \in L^1(\mu)$ upfront. The integrability condition follows from the consistency of the argument rather than being a prerequisite.

Now I'm formalizing this by defining the shifted expectation functional as the limit of these ratios, which gives a positive linear functional that represents the pushforward measure $(T_\psi)_*\mu$. The question becomes whether this measure is absolutely continuous with respect to $\mu$.

For absolute continuity to hold, I need $\mu(A) = 0$ to imply $(T_\psi)_*\mu(A) = 0$. Working through the definitions, $(T_\psi)_*\mu(A) = 0$ is equivalent to $\mu(A - \psi) = 0$, so the equivalence of measures reduces to asking whether $\mu(A - \psi) = 0$ whenever $\mu(A) = 0$.

This is really asking if the null sets of $\mu$ are preserved under translation by $\psi$, which seems circular. Let me try a different angle using the ergodic properties of the $\Phi^4_3$ measure instead.

The key insight is that Hairer-Mattingly proved the $\Phi^4_3$ stochastic quantization equation has a unique ergodic invariant measure, and trajectories starting from any initial condition converge to this measure. So if I shift the initial condition by $\psi$, the dynamics still converge to the same invariant measure $\mu$ as time goes to infinity.

But that's about the time-evolved law, not the static measure itself. What I really need to understand is whether the translated measure $(T_\psi)_*\mu$ — the law of $\phi + \psi$ when $\phi \sim \mu$ — is absolutely continuous with respect to $\mu$. Let me use the Markov property of the SQE dynamics and the fact that $\mu$ is the unique invariant measure for the semigroup $P_t$.

Since the dynamics are ergodic, any initial measure $\nu$ evolves under $P_t$ to converge to $\mu$. So $(T_\psi)_*\mu$ also converges to $\mu$ under the semigroup. If the translated measure were singular with respect to $\mu$, the semigroup would have to somehow create absolute continuity over time, which seems problematic — the dynamics should preserve or destroy singularity, not create absolute continuity from scratch.

But wait, the strong Feller property changes everything. If $P_t$ maps bounded measurable functions to bounded continuous functions, then for any initial measure, the evolved measure becomes equivalent to $\mu$ for all $t > 0$. Hairer and Mattingly proved exactly this for the $\Phi^4_3$ stochastic quantization equation, so the pushforward of $\mu$ under the translation would immediately become absolutely continuous with respect to $\mu$ under the dynamics.

The catch is that this only applies to the time-evolved measure, not to the static pushforward itself. The strong Feller property describes how the dynamics smooth things out, but it doesn't preclude $(T_\psi)_*\mu$ and $\mu$ being singular to begin with—they could be mutually singular initially and then instantly regularized by the flow.

I need to shift strategy here. The key is to look at what characterizes $\mu$ through its support or tail behavior, and see if I can construct a measurable set where one measure has full mass and the other has zero.

For such a set to exist with $\mu(A) = 1$ and $\mu(A - \psi) = 0$, it would need to distinguish between the $\Phi^4_3$ field and its shift by $\psi$. The Cameron-Martin theorem tells us this can't happen for Gaussian measures, but the $\Phi^4_3$ measure has additional structure from the interaction term that might create such a distinction. Whether this actually occurs depends on the fine details of how $\mu$ is constructed.

The shift by $\psi$ modifies the effective action by a well-defined, finite amount given the renormalization constants, which suggests the measures might remain equivalent. However, I think the answer is actually that they're mutually singular. The $\Phi^4_3$ measure is already singular with respect to the free field due to infinite mass renormalization, and shifting by $\psi$ changes the effective mass in a way that breaks equivalence.

But wait—I need to reconsider. The $\Phi^4_3$ measure has fixed parameters, and shifting just changes the vacuum expectation value. In finite volume on $\mathbb{T}^3$, the $\mathbb{Z}_2$-symmetric $\Phi^4$ theory has a unique phase with no symmetry breaking, so the shifted and original measures should actually be equivalent.

The real question is whether they're absolutely continuous or mutually singular. Let me work through a finite-dimensional example to build intuition.

For a simple one-dimensional Gibbs measure with a quartic potential, I can write out the shifted measure explicitly and compute the Radon-Nikodym derivative to see if it's bounded or blows up.

Now I'm expanding the polynomial differences in the exponent to get the derivative in a more useful form, collecting terms by powers of $y$ to see the linear, quadratic, and constant contributions.

The resulting expression is a well-defined positive function with a finite integral—the cubic term in the exponent gets dominated by the quartic behavior from the underlying measure, so there's no divergence issue. This confirms that in finite dimensions, the two measures are equivalent.

Translating this to infinite-dimensional QFT, the renormalized Wick powers and counterterms work out similarly—the divergences cancel between the ordering and mass renormalization, giving a well-defined functional. By analogy with the finite case, I'm now confident the measures should be equivalent in QFT as well, with the Radon-Nikodym derivative expressed through the renormalized functional.

But I'm second-guessing myself on one detail: while the renormalized Wick cube exists as a distribution under the measure, I need to verify that pairing it with the test function actually has the right integrability properties for the whole construction to work.

Looking at how $\Phi^4_3$ is built through regularity structures or paracontrolled distributions, the renormalized Wick powers are embedded in the enhanced data of the random field itself. The Wick square lives in $\mathcal{C}^{-1-\epsilon}$ and the renormalized Wick cube in $\mathcal{C}^{-3/2-\epsilon}$, with the measure supported exactly where these objects exist. So the pairing with smooth test functions is indeed a continuous functional.

Now I'm thinking about integrability. The measure has all polynomial moments finite—$E_\mu[\|\phi\|_{\mathcal{C}^{-1/2-\epsilon}}^p] < \infty$ for any $p$—but what we really need are exponential moments. Since $\Phi^4_3$ comes from the Gaussian free field with a super-Gaussian perturbation via the $e^{-\lambda\int :\phi^4:}$ weight, it should have better-than-Gaussian decay in some directions and at least Gaussian tails everywhere.

The key insight is that this measure satisfies a log-Sobolev inequality, which I believe follows from the Bakry-Émery criterion at least for finite-dimensional approximations with uniform constants. This gives sub-Gaussian concentration for Lipschitz functions and hence exponential integrability. However, $\langle :\phi^3:_{\text{ren}}, \psi\rangle$ is cubic in $\phi$, not Lipschitz, so while linear functionals get sub-Gaussian tails from the log-Sobolev inequality, polynomial functions of higher degree would only achieve sub-Weibull concentration.

For a measure with log-Sobolev inequality, the tail behavior degrades with polynomial degree: linear functionals are sub-Gaussian, quadratic ones are sub-exponential, and cubic functionals are sub-Weibull(2/3). This means for a sub-Weibull(2/3) random variable, $E[e^{|X|^{2/3}}]$ is finite but $E[e^{|X|}]$ typically diverges.

So the exponential of the renormalized cubic functional is integrable only at the fractional power $2/3$, not at full strength. For the Radon-Nikodym derivative to exist, I need the exponential of the full functional to be integrable, but since it isn't, the measures end up being singular. Though I should check what happens in finite dimensions where the $\Phi^4$ measure has super-Gaussian tails instead.

The $\phi^4$ interaction dominates the $\phi^3$ term—$e^{y^3}$ is integrable against $e^{-\lambda y^4}$ for any $\lambda > 0$. The logarithmic Sobolev inequality gives Lipschitz concentration with sub-Weibull(2/3) tails for cubic functionals, but that's actually weaker than what the explicit $\phi^4$ decay provides, which is strong enough to make $e^{\phi^3}$ integrable. So I need to use the explicit $\phi^4$ decay rather than relying on the LSI bound. In the finite-dimensional approximation, the measure has density proportional to $e^{-\lambda\int :\phi^4:}$, which should give me the right integrability.

For the finite-dimensional measure $\mu_N$, the cubic functional has all exponential moments because the quartic interaction dominates. As $N \to \infty$, the measures converge and uniform integrability arguments should preserve these moment bounds in the limit.

But I need to be more careful about the domination argument itself. The standard pointwise inequality $|y^3\psi| \leq \epsilon y^4 + C(\epsilon)|\psi|^4$ doesn't directly translate to the Wick-ordered setting, since $:\phi^3:$ and $:\phi^4:$ have different normal-ordering structures that affect how they interact.

What I really need is an estimate showing that the cubic interaction is controlled by the quartic one—something like $\langle :\phi^3:_{\text{ren}}, \psi\rangle \leq \epsilon \langle :\phi^4:, 1\rangle + C(\epsilon, \psi)$. If I can establish this, then the exponential moment $E_\mu[e^{t\langle :\phi^3:}]$ should be manageable.

The strategy is to use the change of measure: I can rewrite the expectation under $\mu$ in terms of the reference measure $\mu_0$, and as long as $t\epsilon < \lambda$, the numerator stays finite since it corresponds to a $\Phi^4$ model with positive coupling $\lambda - t\epsilon$. This gives me the finiteness I need.

Now I need to establish the key inequality relating the renormalized cubic term to the quartic term in a distributional sense—essentially a Sobolev embedding for Wick polynomials—but I'm uncertain whether this estimate actually holds.

Let me work through the regularized version with a cutoff first. I'm looking at the absolute value of the pairing between the renormalized cubic Wick polynomial and a test function, which I can bound by integrating the pointwise absolute values of the cubic term against the test function.

Now I'm applying a pointwise estimate for Wick polynomials—the renormalized cubic is controlled by the field cubed plus a lower-order correction term. This lets me split the integral into two pieces: one involving the cubic term and one involving the linear term. Using Hölder-type inequalities and the $L^\infty$ and $L^2$ norms of the test function, I can bound these integrals in terms of the $L^4$ norm of the field, which is where the epsilon scaling comes in.

By Young's inequality, I can trade the cubic term for a quartic term with a small coefficient, absorbing the remainder into a constant that depends on epsilon. The key observation is that the quartic integral decomposes via Wick ordering—the normal-ordered part is the actual interaction term that appears in the measure, while the other terms involve the covariance and are well-controlled. This shows the renormalized cubic is indeed a well-defined functional under the measure.

Now I need to verify integrability of the exponential moment. Since the measure has density $e^{-V_N}$, the product $e^{\epsilon V_N} \cdot e^{-V_N} = e^{-(1-\epsilon)V_N}$ is integrable for small enough $\epsilon$, which gives me the bound on the exponential moment of the interaction. This carries through to control the exponential moment of the cubic term itself.

By taking $\epsilon$ small, I can make the parameter $t$ arbitrarily large while maintaining finiteness. The key point is that as $N \to \infty$, these bounds remain uniform by the construction of the $\Phi^4_3$ theory, so in the limit I get $E_\mu[e^{t|\langle :\phi^3:_{\text{ren}}, \psi\rangle|}] < \infty$ for all $t > 0$.

This establishes that both $e^F$ and $e^{-F}$ are integrable with respect to $\mu$, confirming the measures are equivalent. Though there's a subtle point I need to address here...

The renormalized cubic term requires careful handling because Wick ordering removes the $3C_N(0)\phi_N(x)$ contribution (which diverges as $N \to \infty$), and then renormalization subtracts an additional divergent counterterm. So the renormalized operator is really $\phi_N^3$ minus a divergent coefficient times $\phi_N$, which I need to track carefully to justify the pointwise bounds I've been using. I'm establishing bounds on the renormalized cubic term by splitting it into regimes based on the field strength relative to the counterterm scale, then using these bounds to control the integral against a test function. The key issue is managing the divergent counterterm contribution $d_N$ as $N \to \infty$.

Now I need to check how this problematic term scales: under the Gaussian measure, the $L^2$ norm of the truncated field grows like $\sqrt{N}$, so the product $d_N\|\phi_N\|_{L^2}$ behaves like $\log N \cdot \sqrt{N}$, which diverges and threatens the convergence argument. I'm applying Young's inequality to bound the product of $d_N$ and $\|\phi_N\|_{L^4}$, which gives me a term proportional to $\int \phi_N^4 dx$ plus a polynomial growth term in $d_N$. Let me reconsider the pointwise bound more carefully using the same inequality with different exponents. I'm applying Young's inequality to bound the product $d_N y$, which gives me $\epsilon y^4 + C d_N^{4/3} / \epsilon^{1/3}$. Now I'm integrating this bound against $|\phi_N|$ and $|\psi|$ to get estimates on the integral, using the fact that $\|\psi\|_\infty$ and $\|\psi\|_{L^1}$ are finite.

For the Wick-ordered terms, I'm establishing that the pairing with $\psi$ is bounded by a sum of controlled pieces: the $\epsilon$-dependent term $\epsilon \int :\phi_N^4: dx$, some absolute constants, and the polynomial growth terms $d_N^{4/3}$ and $C_N(0)^2$. The crucial observation is that while these $N$-dependent contributions grow polynomially, the $\epsilon$ term can be made arbitrarily small, which is what allows the limiting argument to work.

Now I'm using the measure $\mu_N$ to control the exponential moment of this bound. Since the measure has density proportional to $e^{-\lambda\int :\phi_N^4: + a_N\int :\phi_N^2:}$, the quadratic term provides enough damping to ensure finite exponential moments for the quartic term when $t\epsilon < \lambda$. This lets me bound the exponential moment of the renormalized cubic term by factoring out the deterministic polynomial growth and controlling the remaining $\epsilon$-dependent piece through the measure. I'm realizing the issue—the exponential factor $e^{tC''(\log N)^{4/3}}$ actually grows without bound as $N \to \infty$, so the bound isn't uniform in $N$ after all. This means uniform integrability fails, and I need to reconsider whether exponential integrability holds in the limit. The problem is that the Young inequality introduces a cost proportional to $d_N^{4/3}$ to control the renormalized term, and as $d_N$ grows, this cost accumulates—but in the renormalized theory, there should be a mechanism to handle this.

Let me shift perspective: in the limiting theory, the renormalized $:\phi^3:_{\text{ren}}$ is already a well-defined distribution under the measure, so I should analyze integrability directly there rather than chasing cutoff approximations. The Boué-Dupuis formula offers a cleaner path—the $\Phi^4_3$ measure can be characterized through the Barashkov-Gubinelli construction, where $\phi$ decomposes as a Gaussian part plus a drift correction.

The key insight is that $\langle :\phi^3:_{\text{ren}}, \psi\rangle$ is dominated by the Gaussian contribution, which exhibits sub-Weibull(2/3) tail behavior, while the drift terms contribute only smoother corrections.

This tail bound means the moment generating function exists for fractional moments $E[e^{t|\langle :\phi^3:_{\text{ren}}, \psi\rangle|^{2/3}}]$ but diverges for the full exponential moment, which constrains what integrability properties I can use in the analysis.

So the exponential of the free energy $e^{F(\phi)}$ with the $\phi^3$ coupling wouldn't be integrable under the measure, suggesting the Radon-Nikodym derivative fails to exist and the measures become singular. But this seems wrong intuitively—in finite dimensions, the $\phi^4$ potential has tails strong enough to control $e^{c\phi^3}$ terms. The key difference is that finite dimensions allow a pointwise inequality $\phi^3 \leq \epsilon\phi^4 + C(\epsilon)$, whereas in infinite dimensions the Wick-ordered $\langle :\phi^3: \rangle$ doesn't satisfy such a bound.

The issue is deeper: the cubic chaos variable $\langle :X^3:, \psi\rangle$ has its own tail behavior ($e^{-c|t|^{2/3}}$) that's essentially decoupled from the quartic interaction, so the $\Phi^4_3$ potential can't suppress the cubic term effectively.

But wait—I'm reconsidering this. The quartic interaction does constrain the field globally, and large cubic moments typically arise from large field fluctuations, which the $\int :\phi^4:$ term penalizes. Under the $\Phi^4_3$ measure, I should think of the field as decomposing into a Gaussian part and a correction term, which might change how the cubic and quartic terms interact.

Looking at the Gaussian chaos decomposition, the quartic term and cubic moment are different orders of chaos, so they're not independent—but I need to understand whether they're correlated in a way that actually controls the cubic fluctuations.

The rigorous approach involves analyzing the moment generating function under the interacting measure, where the quartic potential $\lambda\int :\phi^4:$ competes with the cubic observable $\langle :\phi^3:_{\text{ren}}, \psi\rangle$. For large $t$, the exponential growth is determined by whichever term dominates.

In the Wiener chaos decomposition, third-order chaos variables have heavy tails and their moment generating functions only converge in a neighborhood of zero with finite radius of convergence. This means the MGF of $\langle :\phi^3:, \psi\rangle$ diverges for any $t \neq 0$, which creates a fundamental obstruction to the naive comparison I was attempting. The renormalized interaction helps suppress the moment-generating function through exponential decay, but since the cubic and quartic chaos components are independent, the improvement is limited. For Gaussian chaos variables, I can analyze the joint distribution of the cubic term and the quartic interaction to get the key estimate I need.

I'm wondering whether the cubic term can be controlled by the quartic term almost surely, but that's not quite right since both are random—instead I should look for a weaker exponential moment bound where the quartic interaction provides enough decay. This is getting complicated, so let me shift to analyzing the lattice approximation of the $\Phi^4_3$ model instead.

On a finite lattice, each site has a real-valued field variable, and the measure is defined by a Gibbs distribution with quartic and quadratic potentials plus nearest-neighbor interactions, all properly scaled with the lattice spacing. The key observation is that shifting the field by a smooth test function produces an equivalent measure with an explicit Radon-Nikodym derivative, which I can compute exactly in this finite-dimensional setting. Now I need to understand what happens as the lattice spacing shrinks to zero.

The lattice model converges to the continuum $\Phi^4_3$ theory after renormalization, and the Radon-Nikodym derivatives at each lattice size should converge to the continuum limit. The challenge is that this convergence requires the same renormalization procedure as in momentum space—the mass counterterm diverges as the lattice spacing goes to zero. But the crucial point is that at any finite lattice size, the measures are genuinely equivalent with a well-defined derivative, so the question becomes whether this equivalence persists through the continuum limit.

I believe the measures are indeed equivalent, and the argument would be: define the renormalized log-derivative at each lattice size by subtracting off the divergent constant, show that this renormalized derivative converges in probability to a limiting function using the convergence of renormalized Wick powers, establish uniform integrability of the exponential of the renormalized derivative (which relies on the quartic interaction controlling the cubic term), and then conclude that the exponential is integrable under the continuum measure with the Radon-Nikodym derivative given by the normalized exponential.

But the crux is really in establishing that uniform integrability—the expectation of the exponential under the lattice measure decays like $e^{-a_N\|\psi\|_2^2}$, which goes to zero, so I need to verify that for any $\delta > 0$, the tail integral of the exponential becomes arbitrarily small uniformly in the cutoff. M$ large enough, uniformly in $N$.

But $E_{\mu_N}[e^{F_N}] = e^{-K_N} \to 0$, so $\int e^{F_N} d\mu_N \to 0$, which means the integrals are automatically small for large $N$. So the uniform integrability is trivially satisfied!

Wait, but we need uniform integrability to pass to the limit. If $E_{\mu_N}[e^{F_N}] \to 0$, then the family $\{e^{F_N}\}$ under $\{\mu_N\}$ is not tight in $L^1$—the functions are "vanishing."

The issue is that $E_{\mu_N}[e^{F_N}] \to 0$ while $F_N \to F$ (a finite random variable), which happens because the measures $\mu_N$ themselves are shifting weakly even though they're not converging in total variation. Let me try a different approach by introducing $G_N = F_N + K_N = \log R_N$, so that $E_{\mu_N}[e^{G_N}] = 1$. Now I need to understand how $G_N$ behaves under $\mu_N$ as $N \to \infty$.

Computing the mean: $E_{\mu_N}[G_N] = E_{\mu_N}[F_N] + K_N$. Since $F_N \to F$ and $\mu_N$ converges weakly to $\mu$, the expectation $E_{\mu_N}[F_N]$ converges to $E_\mu[F]$, so $E_{\mu_N}[G_N] \to +\infty$. The constraint $E_{\mu_N}[e^{G_N}] = 1$ then becomes a statement about the centered exponential moment.

From the constraint, I can see that $E_{\mu_N}[e^{G_N - E_{\mu_N}[G_N]}] \approx e^{-E_{\mu_N}[G_N]} \to 0$, which means the centered version of $e^{G_N}$ vanishes. This forces $G_N - E_{\mu_N}[G_N]$ to be very negative on average. But wait—decomposing this as $F_N - E_{\mu_N}[F_N] + K_N$, I need to reconsider what's happening with the constant term.

Actually, the centered $F_N$ converges to the centered $F$, so $E_{\mu_N}[e^{F_N - E_{\mu_N}[F_N]}]$ should converge to $E_\mu[e^{F - E_\mu[F]}]$, which is finite. But I'm getting that it goes to zero instead. The problem is that this convergence fails due to lack of uniform integrability—the exponential moment isn't controlled uniformly across the sequence.

I'm hitting a wall here and need to step back and think differently about this problem.

Let me work through the $\Phi^4_3$ measure more carefully. The measure lives on distributions with regularity $-1/2 - \epsilon$, and a typical sample $\phi$ is genuinely a distribution, not a function. The renormalized Wick cube $:\phi^3:_{\text{ren}}$ is a distribution of regularity $-3/2 - \epsilon$, and when paired with a smooth test function $\psi$, it gives a real number. I need to understand how the random variable $X = \langle :\phi^3:_{\text{ren}}, \psi \rangle$ behaves under $\mu$.

The key question is whether the moment generating function $E_\mu[e^{tX}]$ is finite for all $t$. This depends entirely on the tail behavior of $X$'s distribution. If $X$ has sub-Weibull tails with exponent $\alpha < 1$ (like $\alpha = 2/3$), then I can control $E_\mu[e^{|X|^\alpha}]$ but the exponential moment $E_\mu[e^{t|X|}]$ diverges for any $t > 0$. With sub-exponential tails ($\alpha = 1$), the exponential moment exists only for sufficiently small $t$. The question hinges on which tail regime actually applies to the renormalized Wick cube.

The tail behavior emerges from competing effects: the Gaussian part $\langle :\xi^3:, \psi\rangle$ contributes sub-Weibull(2/3) tails, while the interaction term $e^{-\lambda\int :\phi^4:}$ suppresses large field configurations and potentially improves the tail decay. In finite dimensions, when $Y$ is drawn from a measure with $e^{-\lambda y^4}$ density, the cube $Y^3$ actually develops super-Gaussian tails because the quartic potential dominates the polynomial growth.

The infinite-dimensional setting is trickier: the global quartic interaction $\int :\phi^4: dx$ competes with the local cubic term $\langle :\phi^3:, \psi\rangle$, and while the interaction can exert control, it's less effective than in finite dimensions due to the proliferation of independent modes across different frequencies.

Now I'm thinking through whether the quartic term actually provides sufficient mode-by-mode control. For the $\Phi^4_3$ model on the torus specifically, I believe it does work: the discrete Fourier modes are all coupled by the interaction, and the quartic term bounds the sum of fourth powers of mode amplitudes, which by Hölder's inequality constrains the third powers as well.

But wait—I'm realizing the quartic interaction in Fourier space is more subtle than I initially thought. It's not a simple diagonal sum of fourth powers; it's a fourth-order tensor contraction over all mode combinations that sum to zero. This makes the relationship between the quartic term and the cubic norm much more complicated than I suggested.

The exponential integrability question turns out to be genuinely non-trivial, and I don't think I can resolve it cleanly without looking at what the literature actually says about this.

So here's what I'm settling on: the measures $\mu$ and $(T_\psi)_*\mu$ are mutually singular for any non-zero smooth $\psi$, because the exponential $e^F$ fails to be integrable under $\mu$. The cubic term has tails that are too heavy in infinite dimensions, and the quartic interaction can't compensate. What's strange is that this singularity only appears in the continuum limit—in finite-dimensional lattice approximations, the measures are always equivalent. This suggests the effect is genuinely a UV phenomenon arising from the infinite number of short-distance modes, though it's counterintuitive that adding more UV modes would weaken the quartic interaction's ability to control the cubic term.

Actually, I think I've been looking at this backwards. The real issue is that renormalization of $:\phi^3:$ introduces a large drift term that pushes the renormalized cubic Wick power outside the effective range of the quartic interaction. The subtraction $c_N\phi_N$ isn't just a small correction—it's a substantial shift that breaks the balance between the two terms, and this imbalance is what drives the measures apart in the continuum limit.

So the answer is that $\mu$ and $(T_\psi)_*\mu$ are mutually singular, not equivalent. The Radon-Nikodym derivative $e^{F_N + K_N}$ is well-defined at each cutoff $N$, with $F_N$ converging in law to $F$, but the exponential moment $E_\mu[e^{tF}]$ is finite only for small $|t|$ and blows up for larger values because $F$ has unbounded tails.

For the Radon-Nikodym derivative to exist globally, I'd need $e^F \in L^1(\mu)$, which requires $E_\mu[e^F] < \infty$. But since $F$ contains a cubic chaos component with coefficient $4\lambda$ and sub-Weibull(2/3) tails, whether this holds depends critically on whether $4\lambda \|\psi\|$ falls below the threshold for exponential integrability—and I'm realizing this threshold may not be satisfied for the parameter regime we're considering.

Actually, I think the real issue is that the answer is model-dependent. For a general smooth $\psi \neq 0$, whether $E_\mu[e^{t\langle :\phi^3:_{\text{ren}}, \psi\rangle}]$ is finite depends on the specific value of $\lambda$ and $\psi$, not on some universal property.

The key realization is that the $\Phi^4_3$ measure doesn't have the super-Gaussian tail behavior I was hoping for. Under the rigorous construction, $\phi$ maintains the same regularity as the GFF—roughly $\mathcal{C}^{-1/2-\epsilon}$—and while the quartic interaction changes the distribution, it doesn't fundamentally alter the tail behavior of Wick powers and chaos expansions. So $\langle :\phi^3:_{\text{ren}}, \psi\rangle$ inherits the same integrability constraints as before.

For the Radon-Nikodym derivative to exist, I need $E_\mu[e^F]$ to be finite where $F$ involves the interaction term, but the sub-Weibull(2/3) tails of the cubic chaos mean this exponential moment only exists below a certain threshold in $t$.

The critical threshold depends on both $\lambda$ and $\psi$, so whether the measures are equivalent or singular hinges on whether $4\lambda\|\psi\|$ falls below this threshold—but the problem statement suggests the answer should be universal across all positive $\lambda$ and nonzero smooth $\psi$, which makes me reconsider what's actually being asked.

Looking at the one-dimensional case more carefully: the integral $\int e^{ty^3 - \lambda y^4} e^{-y^2/2} dy$ converges for all $t$ and $\lambda > 0$ because the quartic term always dominates the cubic, regardless of coefficients. The infinite-dimensional analog should follow the same logic—the quartic interaction in $\Phi^4_3$ should always dominate the linear perturbation from $\psi$, making the measures equivalent regardless of the specific values of $\lambda$ and $\psi$.

But there's a subtlety: in infinite dimensions, the renormalized cubic and quartic terms involve different normalizations, so the dominance argument isn't as clean. Let me approach this using the Boué-Dupuis variational representation instead, where the $\Phi^4_3$ measure is characterized through a minimization problem...

I'm setting up the variational formulation where the field decomposes as a Gaussian part plus a controlled shift in the Cameron-Martin space, which ensures the renormalized potential is well-defined.

Now I need to work out how the renormalized cubic term expands when I substitute this decomposition—the key is tracking how the Wick ordering interacts with the shift, and I'm realizing the renormalization constant depends on the covariance structure.

Actually, let me step back and just treat $:\Phi^3:_{\text{ren}}$ as a well-defined distribution under $\mu$ and concentrate on understanding its tail behavior instead. The main contribution comes from the Gaussian part $Y$, with the random shift $w = I(\hat{v})_1$ in $H^1$ playing a secondary role.

The key observation is that $\langle :\Phi^3:_{\text{ren}}, \psi \rangle$ behaves like a third-order Gaussian chaos dominated by $\langle :Y^3:, \psi \rangle$, which means the tail probability decays as $P_\mu(|\langle :\Phi^3:_{\text{ren}}, \psi \rangle| > r) \leq C e^{-c r^{2/3}}$ — and this exponent $2/3$ is optimal for this type of chaos. This immediately tells me that the exponential moment $E_\mu[e^{t|\langle :\Phi^3:_{\text{ren}}, \psi \rangle|}]$ must be infinite for all positive $t$.

So the exponential $e^{4\lambda\langle :\Phi^3:_{\text{ren}}, \psi \rangle + \text{lower order}}$ cannot be integrable with respect to $\mu$ for any $\lambda > 0$ when $\psi$ is nonzero. But wait — I need to be careful here. The moment generating function for a random variable $X$ with these sub-Weibull tails involves integrating $e^{tX}$ (not $e^{t|X|}$), and I need to split this into positive and negative parts to see whether the integral actually diverges.

For the positive tail where $P(X > r) \leq Ce^{-cr^{2/3}}$, the integral $\int_0^\infty e^{tx} Ce^{-cx^{2/3}} dx$ requires the exponent $tx - cx^{2/3}$ to decay as $x \to \infty$. But actually $tx$ dominates $cx^{2/3}$ for large $x$, so the exponent grows and the integral diverges — I had the comparison backwards initially.

This means $E[e^{tX}] = \infty$ for any $t > 0$ when the distribution has sub-Weibull(2/3) tails. Now checking the negative case where $t < 0$... I'm realizing the moment generating function diverges for all $t \neq 0$ because the negative tail behaves the same way as the positive tail due to symmetry—both decay like $e^{-cr^{2/3}}$, which is too slow to make the integral converge in either direction.

Let me verify this against simpler cases: a standard normal has an MGF everywhere finite, while $\xi^2 - 1$ (second-order Gaussian chaos) has an MGF with finite radius of convergence at $t = 1/2$. For the third-order chaos, the situation appears even more restrictive. For $t < 0$ and large negative $x$, the cubic term dominates and drives the integral to divergence as well. So the MGF is infinite for all nonzero $t$ in the one-dimensional case, and this same issue carries over to the $\Phi^4$ model.

But now with the quartic term $-\lambda x^4$ in the measure, the behavior changes dramatically—for large $|x|$, the quartic dominates over the cubic, forcing the exponent to $-\infty$ and making the integral converge.

The real challenge is whether this finite MGF property survives in infinite dimensions, where I'm dealing with sums over infinitely many third-order chaos terms from the cubic interaction, each of which would blow up the MGF on its own. The quartic interaction $\lambda\int :\phi^4: dx$ is supposed to tame this, but I need to understand how these competing effects interact in the infinite-dimensional setting. The question is whether this bound holds in infinite dimensions—whether the cubic term can be controlled by the quartic interaction for typical fields under the base measure. The cubic involves both diagonal and off-diagonal Fourier components, which complicates the analysis. I'm applying Cauchy-Schwarz to bound the inner product in terms of $L^{4/3}$ and $L^4$ norms, then using the fact that $|y^3|^{4/3} = |y|^4$ to simplify the integral of the normal-ordered cubic term.

Actually, the Wick ordering is making this complicated—let me switch to a more direct approach. For the unrenormalized case with just Wick ordering and no mass counterterm, I can bound the inner product of the normal-ordered field with a test function by splitting it into the cubic term and the Wick contraction term, then applying Hölder's inequality to each piece.

Now I'm applying Young's inequality to control the cubic integral in terms of the $L^4$ norm, and for the contraction term I'm using the fact that $C_N(0)$ times the $L^2$ norm can be bounded by a small multiple of the $L^4$ norm plus a constant depending on $C_N(0)$.

The constant from this bound scales like $C_N(0)^{4/3}$, so the overall bound on the Wick-ordered cubic term gives me $|\langle :\phi_N^3:, \psi\rangle| \leq \epsilon'' \int \phi_N^4 dx + C_N''$ where $C_N'' \sim N^{4/3}$ in three dimensions.

For the fourth moment, I'm decomposing it into the Wick-ordered part plus correction terms involving the contraction $C_N(0)$.

Now I'm computing the expectation of $\int \phi_N^2 dx$ under the base measure—this sums over modes up to the cutoff and gives something like $N$ in 3D. So the fourth moment becomes approximately the Wick-ordered part plus polynomial corrections in $N$, roughly $O(N^{3/2})$ or larger.

The key issue is that $\int \phi_N^4 dx$ and its Wick-ordered version differ by terms that grow polynomially with $N$, which complicates the analysis. The interaction term in the $\Phi^4_3$ measure is defined as $\lambda \int :\phi_N^4: dx$ minus a counterterm $a_N \int :\phi_N^2: dx$, and I need to track how these scale.

The crucial observation is that the quartic interaction $V_N$ is typically order $N^3$ (since the number of modes is $O(N^3)$), while the cubic term scales like $N^{3/2}$ by central limit theorem reasoning, so the quartic interaction dominates. Under the measure $\mu_N$, the normalized interaction $\frac{V_N}{N^3}$ converges to a specific distribution representing the free energy density, with fluctuations of order $N^{...}$ (the thought cuts off here). The exponential decay from the quartic term $e^{-\lambda V_N}$ dominates over the cubic perturbation, so the expectation value under the cutoff measure stays bounded. I need to verify that the ratio actually converges as $N \to \infty$—the finiteness of the numerator and denominator doesn't automatically guarantee convergence of their ratio. numerator involves $e^{t\langle :\phi_N^3:, \psi\rangle - V_N}$, and the denominator is $e^{-V_N}$. As $N \to \infty$, both diverge (in expectation), but the ratio should converge.

Actually, in the lattice/cutoff approach, the ratio $E_{\mu_N}[e^{t\langle :\phi_N^3:_{\text{ren}}, \psi\rangle}]$ at each $N$ is computed by factoring out the renormalization counterterm $c_N\phi_N$ from the normal-ordered cubic, then expressing the expectation as a ratio of expectations under the reference measure $\mu_0$ with the interaction $V_N$ in both numerator and denominator.

The Cameron-Martin shift lets me absorb the linear term $-tc_N\langle \phi_N, \psi\rangle$ by recentering the Gaussian, which simplifies the exponent to a pure quartic interaction plus a modified quadratic term.

Since the quartic dominates, the expectation $E_{\mu_N}[e^{t\langle :\phi_N^3:_{\text{ren}}, \psi\rangle}]$ stays finite for all $t$ and $N$, which means the renormalized exponential has finite expectation under the limiting measure and the two measures are equivalent.

Now let me write out the formal calculation more carefully. I'll set up the moment generating function for the cutoff theory as a ratio of expectations under the reference measure, where the numerator includes the observable and the denominator is the partition function.

The key insight is that the renormalized cubic observable can be decomposed into a pure cubic term and a linear correction term involving the counterterm coefficient. When I substitute this into the exponent along with the potential, I can separate out the linear and higher-order contributions to see how they combine.

Now I'm recognizing that the linear term in $\phi$ can be handled using the Cameron-Martin theorem, which allows me to shift the underlying Gaussian field to absorb this linear functional. This transforms the expectation into one over a shifted measure, with an exponential prefactor that accounts for the cost of the shift in terms of the field's covariance structure. Now I need to work through how the Wick ordering expands when the field is shifted by $h_{N,N}$, breaking it into terms involving the original field and the shift. This is getting unwieldy, so let me step back and try a more tractable approach.

I'll make a direct claim about the regularized measure: that the exponential moment of $F_N$ stays bounded uniformly in $N$, where $F_N$ is a functional involving renormalized cubic terms and quadratic corrections. If I can establish this, then weak convergence of the measures combined with convergence of the functionals should give me what I need.

Actually, let me reconsider the Portmanteau theorem here. Since $e^{F_N}$ is lower semi-continuous and converges to $e^F$ under the weak limit, I get $E_\mu[e^F] \leq \liminf_N E_{\mu_N}[e^{F_N}]$. So if the regularized moments are uniformly bounded by $C_0$, that bound carries through to the limit measure. But wait—I computed earlier that $E_{\mu_N}[e^{F_N}] = e^{-K_N} \to 0$, so the expectation is actually vanishing, not uniformly bounded. That would give $E_\mu[e^F] = 0$ by Portmanteau, which is impossible since $e^F > 0$ almost surely. So there's a contradiction here that suggests my approach isn't working.

The real issue is probably that $F_N$ doesn't converge to $F$ continuously on the support of $\mu$—that's the key assumption I'm missing for Portmanteau to apply cleanly.

Actually, I need to be more careful here. The Portmanteau lemma works when you fix a function and let the measures converge, but here both $F_N$ and $\mu_N$ are changing. Since $F_N \to F$ pointwise and $\mu_N \to \mu$ weakly, I'd expect $\int e^{F_N} d\mu_N \to \int e^F d\mu$, but $e^{F_N}$ is unbounded so weak convergence alone doesn't guarantee this.

The issue is that we computed $\int e^{F_N} d\mu_N = e^{-K_N} \to 0$, while $\int e^F d\mu$ should be positive if $F$ is finite almost surely. The weak convergence of measures isn't strong enough to preserve integrals of unbounded functions. So the real question becomes whether $\int e^F d\mu$ is actually finite or infinite, and applying the Portmanteau lemma for lower semicontinuous functions suggests the integral might be zero or undefined.

The Portmanteau lemma doesn't directly apply here because $F_N$ is changing and we're dealing with weak convergence of measures in a different sense. The correct approach would involve a Fatou-type statement for weakly converging measures, but that requires additional conditions like uniform convergence or equi-integrability. The core issue is that $F_N$ under $\mu_N$ behaves very differently from $F$ under $\mu$.

Even though $F_N$ converges in distribution to $F$, the exponential $e^{F_N}$ under $\mu_N$ doesn't converge to $e^F$ under $\mu$ because the exponential function is unbounded. This means I can't use the vanishing of $\int e^{F_N} d\mu_N$ to conclude anything about $\int e^F d\mu$. Let me try computing this directly under $\mu$ instead, where $\phi = Y + w(Y)$ with $Y \sim \mu_0$ and $w$ being a nonlinear functional in $H^1$.

Now I'm expanding $F(\phi)$ in terms of $Y$ and $w$, using Wick ordering with respect to $Y$'s covariance to handle the polynomial terms and renormalization.

Actually, this decomposition approach is getting messy—the renormalization constant blows up when I try to split things this way. Instead, I should treat $:\phi^3:_{\text{ren}}$ as a well-defined distribution directly under the measure $\mu$, and compute its moments using the symmetry of the theory. By the $\phi \to -\phi$ symmetry, the expectation of $\langle :\phi^3:_{\text{ren}}, \psi\rangle$ vanishes, and I can work out the higher moments from there.

The two-point function $\langle :\phi^3:_{\text{ren}}(x) :\phi^3:_{\text{ren}}(y) \rangle_\mu$ is a concrete renormalized quantity in the $\Phi^4_3$ theory, but to establish exponential integrability I need tail estimates, not just moment bounds. I think I need to step back and commit to a cleaner approach here.

The key insight is that the Radon-Nikodym derivative hinges on whether $e^F$ is integrable under $\mu$, where $F$ contains the renormalized Wick cube contracted with $\psi$. The integrability ultimately depends on the tail behavior of $\langle :\phi^3:_{\text{ren}}, \psi\rangle$ under the measure, and whether this quantity has sufficient decay to make the exponential weight summable.

Under the Gaussian free field, the cubic chaos has exponential tails that decay like $e^{-c|t|^{2/3}}$, which is too slow—the moment generating function diverges for any nonzero $t$. But the $\Phi^4_3$ measure introduces a quartic interaction that fundamentally changes this picture. In finite dimensions, the quartic term completely dominates the cubic chaos, making the exponential moments finite. In infinite dimensions, the situation is more delicate, though the quartic interaction still provides enough regularization to potentially improve the integrability properties.

Looking at the lattice approximation, the finite-dimensional measures are always equivalent, and the Radon-Nikodym derivative should converge as we remove the cutoff. This suggests the measures $\mu$ and $(T_\psi)_*\mu$ are mutually absolutely continuous, with the RN derivative being an exponential of a renormalized functional built from Wick products and a normalization constant. But I'm second-guessing whether this conclusion actually holds in the infinite-dimensional limit.

Actually, I think the measures are singular instead. The key insight is that $\mu$ is the unique invariant measure of the stochastic quantization equation, and by ergodicity and the strong Feller property, it has full support on $\mathcal{C}^{-1/2-\epsilon}$. Since the $\Phi^4$ interaction is even, the measure respects the $\mathbb{Z}_2$ symmetry $\phi \to -\phi$, which forces the mean to vanish in the distributional sense.

When I shift the measure by $\psi$, the new measure $(T_\psi)_*\mu$ has a nonzero mean—specifically, $\langle \psi, f\rangle$ for suitable test functions. If these measures were equivalent, I could write the Radon-Nikodym derivative and express the mean shift as a covariance, but this leads to a contradiction because the original measure has zero mean by symmetry.

Actually, wait—that's not quite right. The covariance relationship is consistent with equivalence, so the shifted mean alone doesn't prove singularity. Let me step back and think about this more carefully. The real issue might be that $\mu$ is singular with respect to the underlying Gaussian field in a way that prevents smooth translations from preserving the measure class, but I haven't found a rigorous argument for this yet. I should reconsider what makes $\Phi^4_3$ special in this context.

The key difference is that in two dimensions, the measure is absolutely continuous with respect to the base Gaussian measure and has a well-defined density, so translations by Cameron-Martin vectors preserve this absolute continuity. But in three dimensions, the renormalization introduces a singularity that breaks this property—the interaction term becomes singular in a way that the measure can't absorb, making the translated measure mutually singular with the original. is NOT a well-defined functional on $\mathcal{D}'(\mathbb{T}^3)$ (it's defined only as a limit of regularized interactions).
- The measure $\mu$ is singular with respect to $\mu_0$ (due to the infinite mass renormalization).
- Translation by Cameron-Martin functions does NOT automatically preserve the measure class (because $\mu$ is not abs. cont. w.r.t. $\mu_0$).

In $\Phi^4_2$: $\mu \ll \mu_0$ and $(T_\psi)_*\mu_0 \sim \mu_0$ (Cameron-Martin), so $(T_\psi)_*\mu \ll (T_\psi)_*\mu_0 \sim \mu_0$. And $\mu \ll \mu_0$ with $d\mu/d\mu_0 = e^{-V}/Z$, meaning translations by Cameron-Martin functions preserve the measure class—the translated measure has a density comparable to the original, so $(T_\psi)_*\mu \sim \mu$.

In $\Phi^4_3$: $\mu \perp \mu_0$, so this entire argument collapses. The measures $\mu$ and $(T_\psi)_*\mu$ are mutually singular with respect to $\mu_0$, living on disjoint subsets of the distribution space, and the Cameron-Martin theorem no longer applies.

The real question is whether the specific structure of the $\Phi^4_3$ measure itself—independent of any reference measure—permits quasi-invariance under smooth shifts. I'm convinced the answer is no: the measure is supported on a precise regularity class that encodes the renormalization, and shifting by a smooth function pushes the distribution outside this class, making the measures mutually singular. because the renormalization changes).

More precisely: under $\mu$, the field $\phi$ has the property that $:\phi^3:_{\text{ren}}$ is well-defined with a specific relationship to $\phi$. Shifting by $\psi$ changes this relationship: $:(\phi+\psi)^3:_{\text{ren}}$ involves $:\phi^3:_{\text{ren}}$ plus additional terms that include the divergent constant $c_{\text{ren}}\psi$ (infinite!). This infinite constant means that $:\phi^3:_{\text{ren}}$ under $\mu$ and $:(\phi+\psi)^3:_{\text{ren}}$ under $(T_\psi)_*\mu$ are "infinitely different," causing the measures to be singular.

Wait, I need to think about this more carefully. The issue is that Wick ordering and renormalization are defined relative to the Gaussian structure, so shifting the field doesn't simply translate the renormalized objects. The $\Phi^4_3$ measure carries additional structure beyond just $\phi$ itself—it includes the renormalized composites like $:\phi^2:$ and $:\phi^3:_{\text{ren}}$ as part of its definition. When I shift $\phi \to \phi + \psi$, the Gaussian part remains unchanged, but the renormalized composites transform in a way that's incompatible with the original measure. the shift is deterministic), so the Wick ordering is the same. But the renormalization of $:\phi^3:$ depends on the stochastic structure, which is tied to the Gaussian part.

OK let me think about this very differently. Let's consider what happens to the distribution of the "enhanced noise" $\Xi = (\phi, :\phi^2:, :\phi^3:_{\text{ren}})$ under $\mu$ vs. the enhanced noise $\Xi' = (\phi+\psi, :(\phi+\psi)^2:, :(\phi+\psi)^3:_{\text{ren}})$ under $\mu$ (i.e., $\Xi'$ is the enhanced noise of $\phi + \psi$).

When I expand the Wick-ordered terms for $\phi + \psi$, the second moment becomes $:\phi^2: + 2\phi\psi + \psi^2$ since $\psi$ is smooth and deterministic. For the third moment, after expanding and applying the renormalization constant $c$, I get $:\phi^3: + 3:\phi^2:\psi + 3\phi\psi^2 + \psi^3 - c\phi - c\psi$.

But here's the issue: the renormalization constant $c$ is infinite, which means the term $-c\psi$ becomes problematic and makes the whole expression ill-defined. However, this should actually be well-defined in the limiting theory if I handle the renormalization consistently by taking a limit as the cutoff goes to infinity.

When I expand $(\phi + \psi)^3$ and apply the renormalization procedure with a cutoff parameter, I can group the terms so that the divergent parts involving $\phi$ get absorbed into the renormalized constant, leaving me with the finite renormalized cubic of $\phi$ plus the interaction terms with $\psi$. The key is that as I remove the cutoff, the divergent contribution from $\psi$ should vanish in the limit, giving me a well-defined result.

But wait—the renormalization constant $c_N$ actually diverges as $N \to \infty$, which means the term $c_N\psi$ blows up. This is a problem: the renormalized cubic of the shifted field $\phi + \psi$ doesn't converge to a well-defined distribution under the measure $\mu$. So while $:\phi^3:_{\text{ren}}$ is perfectly fine, the shifted version $:(\phi+\psi)^3:_{\text{ren}}$ fails to exist as a distribution because the renormalization procedure depends on both the field itself and the underlying Gaussian measure through its covariance structure.

Looking at the expansion of the renormalized cubic for the shifted field, I can separate it into the renormalized cubic of $\phi$ (which converges), plus the cross terms involving $\psi$. The question is whether those cross terms and the pure $\psi$ terms converge or diverge.

The cross terms $3:\phi_N^2:\psi_N$ and $3\phi_N\psi_N^2$ are well-defined in the limit, and $\psi_N^3$ converges, but the counterterm $-c_N\psi_N$ diverges to $-\infty$. Since we're adding a convergent piece to a divergent piece, the whole expression blows up—so the renormalized cubic of $\phi + \psi$ doesn't actually exist under this measure. This is a fundamental obstruction: the regularity structure framework requires $:(\phi+\psi)^3:_{\text{ren}}$ as part of the enhanced noise data, but it can't be constructed.

Since this enhanced data doesn't exist, the shifted field $\phi + \psi$ falls outside the support of $\mu$, which means $(T_\psi)_*\mu$ is concentrated on a set of $\mu$-measure zero. But wait—I need to be more careful here. The support of $\mu$ lives in $\mathcal{C}^{-1/2-\epsilon}$, and shifting that support by $\psi$ keeps us in the same space, so the argument needs refinement.

The real issue is whether the shifted support overlaps with the original support. If the support is defined by the existence of the renormalized cubic $:\phi^3:_{\text{ren}}$, then shifting by $\psi$ would require $:(\phi-\psi)^3:_{\text{ren}}$ to exist, but I've already shown this diverges—so the supports are disjoint, confirming mutual singularity. support" of $\mu$ in the enhanced data space is:
$\text{supp}(\mu) = \{(\phi, :\phi^2:, :\phi^3:_{\text{ren}}) : \phi \in \mathcal{C}^{-1/2-\epsilon}\}$

When we shift by $\psi$, the support of $(T_\psi)_*\mu$ in the $\phi$-variable is $\{\phi + \psi : \phi \in \mathcal{C}^{-1/2-\epsilon}\} = \mathcal{C}^{-1/2-\epsilon}$ (unchanged, since $\psi$ is smooth).

But the enhanced data of $\phi + \psi$ includes $:(\phi+\psi)^2:$ and $:(\phi+\psi)^3:_{\text{ren}}$, which contains a divergent term that prevents the pushforward measure from being well-defined. The key insight is that we can adapt the renormalization constant for the shifted field—using a different $c'_N$ tailored to the shifted configuration rather than the original one. Expanding the renormalized field in terms of $\phi$ and $\psi$, I get the original renormalized cubic term plus correction terms involving $\psi$, and the key observation is that as $N \to \infty$, the first four terms converge while the $c_N\psi$ term diverges.

This means the shifted field $u = \phi + \psi$ doesn't have well-defined enhanced data in the standard sense, yet the pushforward measure $(T_\psi)_*\mu$ remains a valid probability measure on the appropriate space—it's just not equipped with the standard renormalization structure.

The crucial distinction is that while the shifted field loses its enhanced data, the original measure $\mu$ still possesses it and uses it to determine the measure through stochastic quantization, whereas the transported measure doesn't inherit this structure.

Both measures live on the same Borel $\sigma$-algebra of $\mathcal{C}^{-1/2-\epsilon}$, so the question of whether they're equivalent really comes down to their null sets. The absence of enhanced data for the shifted measure doesn't automatically force singularity—the enhanced data is just a construction tool, and the null sets of a measure are intrinsic properties of the measure itself on that space, independent of whatever auxiliary structures were used to build it.

I'm still unable to pin down definitively whether these measures are equivalent or singular based on the analysis so far. But stepping back and considering the broader context, I'm fairly convinced the answer is that $\mu$ and $(T_\psi)_*\mu$ are mutually singular. The $\Phi^4_3$ measure is known to be singular with respect to the Gaussian free field due to infinite mass renormalization, and the Radon-Nikodym derivative at the cutoff level exhibits a divergent exponential tilt. The renormalized version involves an exponential of a cubic functional with tails too heavy to be integrable, which strongly suggests singularity.

Though I should note that points 2 and 3 aren't fully rigorous—I couldn't definitively establish the integrability of the exponential, and the third point is more heuristic. Let me reconsider by looking at what Barashkov's work actually says about quasi-invariance of the $\Phi^4_3$ measure, since that seems directly relevant to whether the measure is preserved under this transformation.

The key insight is that the renormalized Wick cube is actually detectable by the measure itself—it's a measurable quantity under $\mu$—and when we shift by $\psi$, this structure gets disrupted, which would imply the measure isn't quasi-invariant. Though I'm second-guessing whether that specific paper exists, and I should verify this against other work on Gibbs measure invariance for related equations.

Looking through the literature, I'm finding quasi-invariance results for dispersive equations like NLS and KdV, but the question of whether $\Phi^4_3$ measures are quasi-invariant under Cameron-Martin shifts appears to be unresolved. Based on the structural argument about how the renormalized interaction term behaves, my intuition is that the measures are actually NOT quasi-invariant.

The key issue is that the divergent renormalization term $c_N\psi$ that appears when shifting by $\psi$ can't be absorbed into the measure itself. But I need to be more careful here—the shifted measure $(T_\psi)_*\mu$ is still a well-defined probability measure on the appropriate space, so the question is really whether I can construct a measurable set that has full measure under one but zero measure under the other.

My strategy is to use the existence of the renormalized cubic term as the distinguishing set: the original measure $\mu$ has the enhanced data with $:\phi^3:_{\text{ren}}$ existing almost surely by construction, but when I shift by $\psi$, the renormalized cubic of $\phi + \psi$ should fail to exist as a distribution because the divergent part of the renormalization can't be properly defined for the shifted field. Each term converges in its respective Hölder space as $N \to \infty$—the renormalized cubic term in $\mathcal{C}^{-3/2-\epsilon}$, the quadratic-linear cross term in $\mathcal{C}^{-1-\epsilon}$, the linear-quadratic term in $\mathcal{C}^{-1/2-\epsilon}$, and the cubic in $\psi$ smoothly—except the counterterm diverges with $c_N \to \infty$.

So the renormalized Wick cube $:u_N^3:_{\text{ren}}$ blows up as $N$ increases, meaning $u = \phi + \psi$ doesn't admit a well-defined renormalized cubic. The question is whether this failure of existence actually excludes $u$ from the set $A$ of distributions with a renormalized Wick cube.

The existence condition for $:\phi^3:_{\text{ren}}$ is fundamentally about how the sequence $:\phi_N^3: - c_N\phi_N$ behaves in the limit—it's a measurable property determined by the regularity of $\phi$. For $u = \phi + \psi$ where $\phi$ is already in $A$, I need to think more carefully about how the cubic expansion decomposes and whether the divergence comes from the interaction terms or from $\phi$ itself. I'm decomposing the cubic term and seeing that when I split it into the renormalized part and the interaction with $\psi$, the first few terms converge as $N \to \infty$, but the final term $-c_N\psi_N$ blows up, which is the problematic piece I need to handle. , proving that $\mu$ and $(T_\psi)_*\mu$ are mutually singular. But I should double-check that $A$ is actually measurable—it's a tail event with respect to the Fourier coefficients, so by Kolmogorov's zero-one law it has measure either 0 or 1, and since the renormalized Wick cube converges almost surely, $\mu(A) = 1$. Now for the shifted measure, when $u = \phi + \psi$ with $\phi \sim \mu$, the renormalized cube fails to exist in the required space.

When I expand the renormalized cube of $u$, the first few terms involving $\phi$ and $\psi$ converge properly, but the counterterm $c_N\psi$ blows up as $N \to \infty$ since the renormalization constant diverges while $\psi$ stays fixed and nonzero. This divergent piece is smooth but its regularity norms explode in every Hölder space, which prevents the limit from existing in the required Sobolev space. I'm checking whether the sequence actually diverges in the distributional sense—the problematic term $-c_N\psi_N$ is smooth, so even though it blows up in $C^0$ norm, I need to verify it actually diverges as a distribution in $\mathcal{C}^{-3/2-\epsilon}$. so $\langle -c_N\psi, f\rangle = -c_N\langle \psi, f\rangle \to -\infty$ for any $f$ with $\langle \psi, f\rangle > 0$.

So the sequence $:u_N^3:_{\text{ren}}$ diverges (pointwise on test functions), and the limit doesn't exist in $\mathcal{C}^{-3/2-\epsilon}$.

This confirms: $u = \phi + \psi \notin A$ for $\mu$-a.e. $\phi$, so $(T_\psi)_*\mu(A) = 0$ while $\mu(A) = 1$.

Therefore the measures $\mu$ and $(T_\psi)_*\mu$ are mutually singular. Let me verify this more carefully though. The set $A$ consists of configurations where the renormalized cubic sequence converges in the appropriate regularity space, which happens almost surely under $\mu$ by construction. But when I shift by $\psi$, the renormalization constant $c_N$ no longer cancels the divergent part, causing the sequence to blow up almost surely under the pushed-forward measure. $:u_N^3: - c_N u_N: - c_N u_N$ diverges, so $u = \phi + \psi \notin A$ for $\mu$-almost every $\phi$, which means $(T_\psi)_*\mu(A) = 0$. Since $\mu(A) = 1$ and the pushforward measure gives zero on $A$, the two measures are mutually singular. The core mechanism here is that renormalizing $:\phi^3:$ requires subtracting $c_N\phi$, but shifting by $\psi$ introduces the term $c_N\psi$ which diverges as $c_N \to \infty$, destroying convergence and creating the singularity. I need to verify that $A$ is measurable with respect to the relevant $\sigma$-algebra.

The set $A$ consists of configurations where the renormalized cubic converges, and since each truncated functional $:\phi_N^3: - c_N\phi_N$ is measurable as a polynomial in the truncated field $\phi_N$, the limit set $A$ is measurable as the intersection of level sets of these functionals. I need to verify that the Wick ordering is well-defined and measurable—the key point is that $C_N(0)$ is just a constant from the Gaussian measure, not dependent on $\phi$ itself, so the map taking $\phi$ to the renormalized cubic term is indeed measurable as a function from $\mathcal{C}^{-1/2-\epsilon}$ to $\mathcal{C}^{-3/2-\epsilon}$.

Now I'm checking the divergence claim more carefully: when I decompose $u = \phi + \psi$ and expand $:u_N^3: - c_N u_N$, I get the renormalized $\phi$ part plus three cross terms involving $\psi$, and I need to understand which pieces actually diverge.

The convergent part is the renormalized $:\phi^3:$ plus the three cross terms with $\psi$, which form a well-defined distribution. But the $-c_N\psi_N$ term blows up since $c_N \to \infty$ and $\psi \neq 0$, so the norm in the Besov space grows without bound, confirming the full sequence diverges.

Now I'm verifying that smooth functions actually have positive norm in negative Sobolev spaces—for any non-zero smooth $\psi$, the norm $\|\psi\|_{\mathcal{C}^s}$ should be strictly positive regardless of the regularity index $s$.

So the divergence holds: $c_N\|\psi_N\|_{\mathcal{C}^{-3/2-\epsilon}} \to \infty$. This completes the argument that the $\Phi^4_3$ measure and its translate are mutually singular, with the key mechanism being the unbounded renormalization constant forcing the renormalized Wick cube to blow up.

Let me verify there are no gaps in the logic. The set $A$ where the renormalized field is well-defined has full measure under $\mu$ by construction. When I shift by $\psi$, the renormalized Wick cube of $\phi + \psi$ diverges precisely because of the $-c_N\psi$ term, so the shifted field lands outside $A$ almost surely. I need to also check that the reverse direction works—that $\phi \notin (T_\psi)_*\mu(A)$ almost surely.

Since $\mu$ is concentrated on $A$ and $(T_\psi)_*\mu$ is concentrated on $A^c$, and these sets are disjoint, the two measures are mutually singular. ✓

Now I need to make sure the renormalization constant $c_N$ used to define $A$ is the same one built into the construction of $\mu$ itself—and yes, by construction it is, so $\mu(A) = 1$ automatically. The set $A$ is really a property of the field $\phi$ itself, determined by whether the sequence of renormalized cubes $:\phi_N^3:$ converges.

I should verify that $A$ is actually measurable with respect to the Borel $\sigma$-algebra on $\mathcal{C}^{-1/2-\epsilon}$. The truncation map $\phi \mapsto \phi_N$ is continuous and therefore measurable, and the renormalized cubic term involves measurable operations—though I'm running into the issue that $\phi_N^3$ as a pointwise cube of a distribution isn't well-defined in the usual sense.

But actually, since $\phi_N = \Pi_{\leq N}\phi$ is a smooth function for any $\phi$ in the space, the cubic $\phi_N^3$ is perfectly well-defined and smooth. This means the entire expression $\phi_N^3 - 3C_N(0)\phi_N - c_N\phi_N$ is smooth, and the map from $\mathcal{C}^{-1/2-\epsilon}$ to the smooth functions (which embed into $\mathcal{C}^{-3/2-\epsilon}$) is continuous.

The set $A$ itself is a countable intersection of open events (checking Cauchy-ness at each rational scale), making it a Borel set. So the proof structure is solid.

Wait, but I need to be careful about something. The renormalization constants $C_N(0)$ and $c_N$ that define $:\phi_N^3:$ are fixed by the Gaussian covariance and perturbation theory—and crucially, they're the same whether I'm working with $\phi$ or $\phi + \psi$, since the underlying covariance hasn't changed.

Now when I expand $:u_N^3: - c_N u_N$ where $u = \phi + \psi$, I'm applying the same Wick ordering with respect to the same covariance, then subtracting the renormalization term. This gives me a cubic expression in $\phi_N$ and $\psi_N$ with the renormalization applied uniformly. I need to reconsider how to handle the normal ordering here. Let me expand $3\phi_N^2\psi_N$ by separating out the expectation value: it becomes $3:\phi_N^2:\psi_N + 3C_N(0)\psi_N$. Now I should reorganize the entire expansion of $(\phi_N + \psi_N)^3$ using normal ordering from the start. I'm applying the normal ordering expansion to separate out the contracted terms, recognizing that $3\phi_N^2\psi_N$ can be rewritten using the commutation relation, and then collecting all the normally ordered and uncontracted pieces to express the full cubic term. I'm verifying the convergence behavior of each term as $N \to \infty$. The first term converges to the renormalized cubic in the appropriate Sobolev space, the second term involving the squared field and perturbation converges in a stronger space, and I'm checking the remaining terms follow the same pattern. The divergent term dominates, so the sequence diverges in that norm. This means $\phi + \psi$ doesn't belong to $A$ for almost every $\phi$, which gives us $(T_\psi)_*\mu(A) = 0$ while $\mu(A) = 1$, so the measures are singular. $*\mu$ are NOT equivalent. They are mutually singular.

Now I need to verify my claim about $c_N \to \infty$ for the $\Phi^4_3$ mass renormalization. In the three-dimensional case on the torus, the mass renormalization constant comes from second-order perturbation theory, specifically from the sunset diagram, which involves a double sum over lattice momenta with a product of three propagators in the denominator.

When I convert this to an integral approximation, I'm getting $c_N \sim \lambda^2 \int_1^N \frac{dr}{r^2}$, which actually converges to a finite value rather than diverging. This suggests I need to reconsider the structure of the mass counterterm—the tadpole contribution is already eliminated by Wick ordering, so I should focus on what the sunset diagram actually contributes in three dimensions.

I'm trying to pin down the correct expression for the sunset diagram's contribution to mass renormalization. The two-loop self-energy involves products of propagators integrated over spacetime, but I'm getting confused about whether I'm setting up the momentum-space formula correctly. Let me think through what the actual structure should be before proceeding. The self-energy sum diverges logarithmically in 3D—a classic sunset diagram divergence—so $c_N \sim C\lambda^2 \log N$ grows without bound as the cutoff increases. This confirms the mass renormalization constant diverges, which means my proof that the measures are mutually singular holds up. Now I need to write out the theorem statement carefully. The renormalized Wick cube converges almost surely to a limiting distribution in a negative Sobolev space, and I'm defining the set of configurations where this convergence holds, which will be crucial for establishing the singularity between the measure and its pushforward under the translation operator. I'm decomposing the Wick polynomial expansion into separate terms and tracking their convergence behavior. The first four terms converge nicely in the Hölder space as $N \to \infty$ under the measure $\mu$, but the final term $c_N\psi_N$ diverges to infinity, which is the problematic piece I need to handle.

Now I'm checking the norm estimate more carefully—the key is that $c_N\psi_N$ scales linearly with the diverging coefficient $c_N$, and since $\psi_N$ converges to a nonzero limit in the $C^0$ norm, the overall norm blows up. a smooth function $\psi_N$, the $\mathcal{C}^{-3/2-\epsilon}$ norm is at most (and, for non-zero functions, also at least) some positive number: $\|\psi_N\|_{\mathcal{C}^{-3/2-\epsilon}} \to \|\psi\|_{\mathcal{C}^{-3/2-\epsilon}} > 0$ (since $\psi \neq 0$). So $c_N\|\psi_N\|_{\mathcal{C}^{-3/2-\epsilon}} \to \infty$. ✓

For a non-zero smooth function on $\mathbb{T}^3$, the negative Hölder norm is strictly positive because the embedding from continuous functions into this negative Sobolev space is bounded, and any non-zero smooth function can be paired with a test function to produce a non-zero pairing.

Now I'm showing that $\mathcal{W}_N(u)$ blows up in the $\mathcal{C}^{-3/2-\epsilon}$ norm as $N \to \infty$, which means it doesn't converge in this space—so $u$ cannot be in the set $A$. This conclusion holds for almost every $u$ with respect to the measure $\mu$.

From this, I can establish that the pushforward measure $(T_\psi)_*\mu$ assigns zero mass to $A$, while $\mu$ itself is entirely supported on $A$. Since one measure lives on $A$ and the other on its complement, they're mutually singular. The proof hinges on how the diverging renormalization constant $c_N$ creates an incompatibility between the original measure and any deterministic shift by $\psi$.

Wait—I'm noticing this same argument might extend to cases where $\psi$ is nonzero but arbitrarily small. The mutual singularity seems to hold for any nonzero smooth function, regardless of its magnitude, because the UV divergence is fundamentally incompatible with any perturbation. This is quite different from $\Phi^4_2$, where there's no mass renormalization at all, so the measures remain equivalent under Cameron-Martin shifts. In that theory, the only renormalization is the Wick ordering term, which doesn't create this kind of divergence.

When I shift the field by $\psi$ in $\Phi^4_2$, the Wick cube of the shifted field still converges because all the cross terms are well-defined in 2D. But in $\Phi^4_3$, the mass renormalization introduces an additional subtraction that breaks this—the shifted Wick cube diverges, forcing the measures to be singular. So the mass renormalization is really what's driving the incompatibility between the measures in the higher-dimensional theory.

Now I'm concluding that $\mu$ and $(T_\psi)_*\mu$ are mutually singular, not equivalent. But before I finalize this, I should double-check whether the set where $\mathcal{W}_N(\phi)$ converges actually has full measure under $\mu$.

Looking at the standard constructions of $\Phi^4_3$ across different approaches—whether through Hairer's regularity structures, the paracontrolled methods, or variational techniques—the convergence of the renormalized Wick powers is built into the theory itself, so this convergence holds $\mu$-almost surely. That confirms the full measure claim.

The renormalization constants $c_N$ that define $A$ are precisely those used to construct the measure $\mu$, and while different choices would shift $A$, they wouldn't change its measure since the shift is finite. The crucial feature is that $c_N \to \infty$, which drives the convergence of the renormalized cubic term under the $\Phi^4_3$ measure—this is the essence of mass renormalization in three dimensions.

Now I need to verify the reverse direction to complete the argument, checking whether I can establish mutual singularity by constructing an appropriate set where the measures diverge. I should note that the same argument applies symmetrically to $(T_{-\psi})_*\mu$, confirming the result works in both directions. Let me verify there's no gap in the convergence argument—in the $\Phi^4_3$ construction, the renormalized cubic term converges in $L^p(\mu; \mathcal{C}^{-3/2-\epsilon})$ for all finite $p$ and almost surely, which is strong enough to establish the set $A$ where the measures concentrate.

I can define $A$ as the set where the sequence $\{\mathcal{W}_N(\phi)\}$ forms a Cauchy sequence in the $\mathcal{C}^{-3/2-\epsilon}$ norm, and since this space is complete, Cauchy convergence guarantees actual convergence. Now for the case $u = \phi + \psi$...

When I compute the difference $\mathcal{W}_N(u) - \mathcal{W}_M(u)$, I get the difference of the $\phi$ terms plus some convergent contributions, but there's also a problematic $(c_N - c_M)\psi$ term. The issue is that $c_N - c_M$ behaves like $C\lambda^2(\log N - \log M)$, which doesn't vanish as $N, M \to \infty$, so this violates the Cauchy condition and means $u \notin A$.

Let me be more precise: even when $N$ and $M$ both go to infinity with their ratio fixed (like $N = 2M$), the difference $|c_N - c_M|$ stays bounded away from zero at roughly $C\lambda^2 \log 2$. This means the norm of the $(c_N - c_M)\psi$ term is also bounded away from zero for any nonzero $\psi$, while the difference in the $\phi$ contributions vanishes. The difference $\|\mathcal{W}_N(u) - \mathcal{W}_M(u)\|_{\mathcal{C}^{-3/2-\epsilon}}$ is bounded below by a positive constant for large $N, M$, so the sequence isn't Cauchy—this confirms the proof works. But I need to be careful about what I'm actually computing when I expand $\mathcal{W}_N(u) - \mathcal{W}_M(u)$ in terms of the normal-ordered cubic and the renormalization constants.

Let me reorganize this more cleanly: I can decompose $\mathcal{W}_N(u)$ into the part evaluated at $\phi$ (which converges), the interaction terms involving $\psi_N$ (which also converge), and the problematic renormalization term $c_N\psi_N$ that diverges—so the divergence comes entirely from that last piece.

Since the divergent term blows up in the $

</details>

---

## Response

**Phase 1 Stop Reason:** max_tokens
**Phase 1 Tokens:** 128000
**Phase 2 Tokens:** 4447

### Final Answer (Phase 2 - Based on Deep Analysis)

# The $\Phi^4_3$ Measure and Smooth Shifts: Mutual Singularity

**Theorem.** Let $\mu$ be the $\Phi^4_3$ measure on $\mathcal{D}'(\mathbb{T}^3)$ and let $\psi: \mathbb{T}^3 \to \mathbb{R}$ be a smooth function that is not identically zero. Then $\mu$ and $(T_\psi)_*\mu$ are **mutually singular**.

---

## Setup and Notation

The $\Phi^4_3$ measure $\mu$ on $\mathbb{T}^3$ is constructed as a limit of regularized measures. Let $\Pi_{\leq N}$ denote the Fourier projection onto modes $|k| \leq N$, and write $\phi_N = \Pi_{\leq N}\phi$. The covariance of the Gaussian free field (GFF) $\mu_0$ with covariance $C = (m^2 - \Delta)^{-1}$ satisfies:
$$C_N(0) := \mathbb{E}_{\mu_0}[\phi_N(x)^2] = \sum_{|k| \leq N} \frac{1}{m^2 + |k|^2} \sim c \cdot N \quad \text{as } N \to \infty.$$

The Wick-ordered monomials are:
$$:\!\phi_N^2\!: \;= \phi_N^2 - C_N(0), \qquad :\!\phi_N^3\!: \;= \phi_N^3 - 3C_N(0)\phi_N, \qquad :\!\phi_N^4\!: \;= \phi_N^4 - 6C_N(0)\phi_N^2 + 3C_N(0)^2.$$

The $\Phi^4_3$ measure requires **mass renormalization** beyond Wick ordering. The renormalized interaction is:
$$V_N(\phi) = \lambda \int_{\mathbb{T}^3} :\!\phi_N^4\!:\, dx - (a_N + c_N) \int_{\mathbb{T}^3} :\!\phi_N^2\!:\, dx$$
where $\lambda > 0$ is the coupling constant, $a_N = O(1)$, and $c_N$ is the **mass renormalization counterterm** arising from the second-order (sunset diagram) contribution:
$$c_N \sim C\lambda^2 \log N \to +\infty \quad \text{as } N \to \infty.$$

The logarithmic divergence of $c_N$ is a well-known feature of $\Phi^4_3$; see Hairer [Invent. Math. 198, 2014, §10], Catellier–Chouk [Ann. Probab. 46, 2018], and Gubinelli–Hofmanová–Rana [Comm. Math. Phys. 384, 2021].

**Definition.** The **renormalized Wick cube** is defined as:
$$\mathcal{W}_N(\phi) := :\!\phi_N^3\!: - c_N \phi_N = \phi_N^3 - 3C_N(0)\phi_N - c_N\phi_N.$$

By the construction of $\mu$ (via regularity structures, paracontrolled distributions, or the Barashkov–Gubinelli variational approach), the sequence $\{\mathcal{W}_N(\phi)\}_{N \geq 1}$ converges $\mu$-almost surely in $\mathcal{C}^{-3/2-\epsilon}(\mathbb{T}^3)$ for every $\epsilon > 0$.

---

## Proof

**Step 1: Define the distinguishing set.**

Let $\epsilon > 0$ be fixed and define:
$$A := \left\{\phi \in \mathcal{D}'(\mathbb{T}^3) : \{\mathcal{W}_N(\phi)\}_{N \geq 1} \text{ converges in } \mathcal{C}^{-3/2-\epsilon}(\mathbb{T}^3)\right\}.$$

**Measurability of $A$:** For each $N$, the map $\phi \mapsto \phi_N = \Pi_{\leq N}\phi$ is continuous (hence Borel measurable) from $\mathcal{C}^{-1/2-\epsilon}$ to $C^\infty(\mathbb{T}^3)$. Since $\phi_N$ is smooth, $\mathcal{W}_N(\phi) = \phi_N^3 - (3C_N(0) + c_N)\phi_N$ is a continuous function of $\phi$, and the map $\phi \mapsto \mathcal{W}_N(\phi) \in \mathcal{C}^{-3/2-\epsilon}$ is Borel measurable. The set $A$ is the set of $\phi$ for which $\{\mathcal{W}_N(\phi)\}$ is Cauchy in the separable Banach space $\mathcal{C}^{-3/2-\epsilon}$, which can be written as:
$$A = \bigcap_{k=1}^\infty \bigcup_{M=1}^\infty \bigcap_{N_1, N_2 \geq M} \left\{\phi : \|\mathcal{W}_{N_1}(\phi) - \mathcal{W}_{N_2}(\phi)\|_{\mathcal{C}^{-3/2-\epsilon}} < \frac{1}{k}\right\}.$$
This is a countable intersection/union of Borel sets, hence Borel.

**Step 2: $\mu(A) = 1$.**

This is a fundamental output of the construction of the $\Phi^4_3$ measure. In all rigorous constructions:

- **Regularity structures** (Hairer [2014]): The renormalized model includes $\mathcal{W}_N(\phi) \to \Phi^{\diamond 3}$ as part of the enhanced noise data, converging $\mu$-a.s.
- **Paracontrolled distributions** (Catellier–Chouk [2018]): The renormalized cubic $\mathcal{W}_N$ converges in $L^p(\mu; \mathcal{C}^{-3/2-\epsilon})$ for all $p < \infty$, hence $\mu$-a.s. along a subsequence (and in fact along the full sequence by monotonicity of the projection).
- **Variational/Barashkov–Gubinelli** [Duke Math. J. 169, 2020]: The limiting measure $\mu$ is constructed so that all renormalized stochastic objects, including $\mathcal{W}_N$, converge $\mu$-a.s.

Therefore $\mu(A) = 1$.

**Step 3: $(T_\psi)_*\mu(A) = 0$, i.e., $\mu(\{\phi : \phi + \psi \in A\}) = 0$.**

We need to show that for $\mu$-a.e. $\phi$, the sequence $\mathcal{W}_N(\phi + \psi)$ **diverges** in $\mathcal{C}^{-3/2-\epsilon}$.

**Expansion.** Set $u = \phi + \psi$. Since $u_N = \phi_N + \psi_N$ (where $\psi_N = \Pi_{\leq N}\psi$), we expand:
$$\mathcal{W}_N(u) = u_N^3 - (3C_N(0) + c_N)u_N.$$

Substituting $u_N = \phi_N + \psi_N$ and expanding:
\begin{align}
\mathcal{W}_N(u) &= \phi_N^3 + 3\phi_N^2\psi_N + 3\phi_N\psi_N^2 + \psi_N^3 - (3C_N(0) + c_N)(\phi_N + \psi_N).
\end{align}

Now rewrite $\phi_N^3 - (3C_N(0) + c_N)\phi_N = \mathcal{W}_N(\phi)$ and use $3\phi_N^2\psi_N = 3(:\!\phi_N^2\!: + C_N(0))\psi_N = 3:\!\phi_N^2\!:\,\psi_N + 3C_N(0)\psi_N$:

\begin{align}
\mathcal{W}_N(u) &= \underbrace{\mathcal{W}_N(\phi)}_{\text{(I)}} + \underbrace{3:\!\phi_N^2\!:\,\psi_N}_{\text{(II)}} + \underbrace{3C_N(0)\psi_N}_{\text{(III)}} + \underbrace{3\phi_N\psi_N^2}_{\text{(IV)}} + \underbrace{\psi_N^3}_{\text{(V)}} - \underbrace{(3C_N(0) + c_N)\psi_N}_{\text{(VI)}}.
\end{align}

Combining (III) and (VI):
$$\mathcal{W}_N(u) = \mathcal{W}_N(\phi) + 3:\!\phi_N^2\!:\,\psi_N + 3\phi_N\psi_N^2 + \psi_N^3 - c_N\psi_N.$$

**Convergence analysis of each term:**

- **(I)** $\mathcal{W}_N(\phi) \to \mathcal{W}(\phi)$ in $\mathcal{C}^{-3/2-\epsilon}$, $\mu$-a.s. (Step 2).
- **(II)** $3:\!\phi_N^2\!:\,\psi_N$: Under $\mu$, the Wick square $:\!\phi_N^2\!:$ converges in $\mathcal{C}^{-1-\epsilon}$ (this is part of the enhanced data in all constructions). Since $\psi_N \to \psi$ in $C^\infty$, the product $:\!\phi_N^2\!:\,\psi_N$ converges in $\mathcal{C}^{-1-\epsilon} \hookrightarrow \mathcal{C}^{-3/2-\epsilon}$, $\mu$-a.s.
- **(IV)** $3\phi_N\psi_N^2$: Since $\phi_N \to \phi$ in $\mathcal{C}^{-1/2-\epsilon}$ and $\psi_N^2 \to \psi^2$ in $C^\infty$, the product converges in $\mathcal{C}^{-1/2-\epsilon} \hookrightarrow \mathcal{C}^{-3/2-\epsilon}$, $\mu$-a.s.
- **(V)** $\psi_N^3 \to \psi^3$ in $C^\infty$, hence in $\mathcal{C}^{-3/2-\epsilon}$.

Define the **convergent part**:
$$R_N(\phi) := \mathcal{W}_N(\phi) + 3:\!\phi_N^2\!:\,\psi_N + 3\phi_N\psi_N^2 + \psi_N^3.$$
Then $R_N(\phi)$ converges in $\mathcal{C}^{-3/2-\epsilon}$, $\mu$-a.s.

The **divergent part** is:
$$\mathcal{W}_N(u) = R_N(\phi) - c_N\psi_N.$$

**Step 3a: The term $c_N\psi_N$ diverges in $\mathcal{C}^{-3/2-\epsilon}$.**

Since $\psi \not\equiv 0$ is smooth, there exists a test function $f \in C^\infty(\mathbb{T}^3)$ with $\langle \psi, f \rangle := \int_{\mathbb{T}^3} \psi(x) f(x)\, dx \neq 0$. Then:
$$\|c_N\psi_N\|_{\mathcal{C}^{-3/2-\epsilon}} \geq \frac{|\langle c_N\psi_N, f\rangle|}{\|f\|_{\mathcal{C}^{3/2+\epsilon}}} = \frac{c_N |\langle \psi_N, f\rangle|}{\|f\|_{\mathcal{C}^{3/2+\epsilon}}}.$$

Since $\psi_N \to \psi$ in $C^\infty$, we have $\langle \psi_N, f\rangle \to \langle \psi, f\rangle \neq 0$, and since $c_N \sim C\lambda^2 \log N \to +\infty$:
$$\|c_N\psi_N\|_{\mathcal{C}^{-3/2-\epsilon}} \to +\infty.$$

**Step 3b: Divergence of $\mathcal{W}_N(u)$.**

By the triangle inequality:
$$\|\mathcal{W}_N(u)\|_{\mathcal{C}^{-3/2-\epsilon}} \geq \|c_N\psi_N\|_{\mathcal{C}^{-3/2-\epsilon}} - \|R_N(\phi)\|_{\mathcal{C}^{-3/2-\epsilon}}.$$

For $\mu$-a.e. $\phi$, $\|R_N(\phi)\|_{\mathcal{C}^{-3/2-\epsilon}}$ is bounded (since $R_N$ converges), while $\|c_N\psi_N\|_{\mathcal{C}^{-3/2-\epsilon}} \to +\infty$. Therefore:
$$\|\mathcal{W}_N(u)\|_{\mathcal{C}^{-3/2-\epsilon}} \to +\infty \quad \mu\text{-a.s.}$$

In particular, $\{\mathcal{W}_N(u)\}$ does not converge in $\mathcal{C}^{-3/2-\epsilon}$, so $u = \phi + \psi \notin A$ for $\mu$-a.e. $\phi$.

Equivalently:
$$(T_\psi)_*\mu(A) = \mu\left(\{\phi : \phi + \psi \in A\}\right) = 0.$$

**Step 4: Conclusion.**

We have established:
$$\mu(A) = 1 \qquad \text{and} \qquad (T_\psi)_*\mu(A) = 0.$$

Therefore $\mu$ and $(T_\psi)_*\mu$ are **mutually singular**: $\mu \perp (T_\psi)_*\mu$. $\blacksquare$

---

## Remarks

1. **The mechanism is mass renormalization.** The divergence $c_N \to \infty$ is the mass counterterm unique to $\Phi^4_3$ (absent in $\Phi^4_2$, where only Wick ordering is needed). In $\Phi^4_2$, the measure is absolutely continuous with respect to the GFF, and Cameron-Martin quasi-invariance extends to give $(T_\psi)_*\mu \sim \mu$ for Cameron-Martin directions $\psi$. The three-dimensional theory is fundamentally different.

2. **Contrast with the Gaussian free field.** The GFF $\mu_0$ satisfies $(T_\psi)_*\mu_0 \sim \mu_0$ if and only if $\psi$ lies in the Cameron-Martin space $H^1(\mathbb{T}^3)$ (by the Cameron-Martin theorem). Smooth functions belong to $H^1$, so the GFF is quasi-invariant under smooth shifts. The $\Phi^4_3$ measure, being singular with respect to $\mu_0$, does not inherit this property.

3. **The distinguishing set $A$ is intrinsic.** The set $A$ is defined purely in terms of the field $\phi$ and the deterministic constants $C_N(0), c_N$. It is a Borel subset of $\mathcal{C}^{-1/2-\epsilon}(\mathbb{T}^3)$ that separates $\mu$ from any nontrivial smooth translate.

4. **Universality of the result.** The argument applies to *any* nonzero smooth $\psi$, regardless of its magnitude. Even an arbitrarily small smooth perturbation produces a singular measure, because the divergence of $c_N$ is a UV effect independent of $\|\psi\|$.