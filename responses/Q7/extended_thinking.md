# Q7 - Extended Thinking

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T22:35:26.702222+00:00
**Temperature:** 1
**Thinking Effort:** max
**Response Hash:** `01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`

---

## Internal Thinking

<details>
<summary>Click to expand thinking process</summary>

Let me think carefully about this problem. We have $\Gamma$ a uniform lattice in a real semi-simple Lie group $G$, and $\Gamma$ contains some 2-torsion (elements of order 2). The question asks whether $\Gamma$ can be the fundamental group of a compact manifold without boundary whose universal cover is acyclic over $\mathbb{Q}$.

Let me break this down:

1. $\Gamma$ is a uniform (cocompact) lattice in a real semi-simple Lie group $G$
2. $\Gamma$ contains elements of order 2
3. We want to know if there exists a compact manifold $M$ (without boundary) such that $\pi_1(M) = \Gamma$ and $\widetilde{M}$ (the universal cover) is $\mathbb{Q}$-acyclic (i.e., $H_*(\widetilde{M}; \mathbb{Q}) = H_*(\text{pt}; \mathbb{Q})

$)

Now I need to think about what constraints this places on $\Gamma$. If $M$ is a compact manifold with $\pi_1(M) = \Gamma$ and the universal cover is $\mathbb{Q}$-acyclic, then the cohomology of $M$ should be determined by the group cohomology of $\Gamma$, and I can use the transfer map to relate these.

Actually, let me be more careful here. Since $\widetilde{M}$ is $\mathbb{Q}$-acyclic, the Leray spectral sequence for the covering map collapses, which means $H^*(M; \mathbb{Q})$ is isomorphic to $H^*(\Gamma; \mathbb{Q})$ — essentially, $M$ acts like a $K(\Gamma, 1)$ space rationally.

For a uniform lattice $\Gamma$ in a semi-simple Lie group, it acts properly discontinuously and cocompactly on the symmetric space, giving a compact quotient.

When $\Gamma$ is torsion-free, this quotient is a manifold and a $K(\Gamma, 1)$ space with contractible universal cover. But since our $\Gamma$ has torsion, the quotient is an orbifold instead. The real question is whether there exists some other compact manifold with fundamental group $\Gamma$ whose universal cover is $\mathbb{Q}$-acyclic.

The key observation is that any finite subgroup of $\Gamma$ must act freely on the universal cover of such a manifold, since the deck transformations of a manifold's universal cover always act freely and properly discontinuously.

Now I'm wondering whether $\mathbb{Z}/2\mathbb{Z}$ can act freely on a $\mathbb{Q}$-acyclic space that's also simply connected—which is what the universal cover would be if $M$ is connected. I need to think more carefully about Smith theory here. Smith theory applies when a $p$-group acts on a space with coefficients in $\mathbb{F}_p$ or $\mathbb{Z}_p$, not $\mathbb{Q}$, so I can't directly use it to constrain $\mathbb{Q}$-acyclic spaces. Let me reconsider what restrictions actually apply to a $\mathbb{Z}/2$ action on a finite-dimensional, simply connected, $\mathbb{Q}$-acyclic space. I need a concrete example of a $\mathbb{Q}$-acyclic space with a free $\mathbb{Z}/2$ action. The lens space approach doesn't work since $S^3$ itself isn't $\mathbb{Q}$-acyclic. Let me reconsider the lattice setting—the symmetric space $G/K$ is contractible, and if $\Gamma$ is a uniform lattice with torsion acting cocompactly on it, then...

actually, the action isn't free, so I need to use the Borel construction to get a model for $B\Gamma$. But I'm going in circles here.

Let me refocus on the core question. The real issue is whether a group with torsion can be the fundamental group of a closed aspherical manifold, since if such a manifold existed, its universal cover would be contractible and the action would be free, which creates a contradiction.

The key is that if $\Gamma$ has torsion and $M$ is a closed aspherical manifold with $\pi_1(M) = \Gamma$, then the cohomological dimension of $\Gamma$ must be infinite due to the torsion elements, but a closed $d$-dimensional manifold has finite cohomology, which is impossible.

However, the problem only requires the universal cover to be $\mathbb{Q}$-acyclic, not contractible. With rational coefficients, finite groups like $\mathbb{Z}/2$ have trivial cohomology in positive degrees, so the torsion doesn't create a contradiction in rational cohomology.

This means the obstruction from infinite cohomological dimension disappears when working rationally, suggesting the answer could be yes. I'm recalling that Davis actually constructed examples of closed manifolds with $\mathbb{Q}$-acyclic universal covers using his reflection group technique, which is the key tool for building such examples. The rational cohomological dimension can be finite even when the integral dimension is infinite, which is the key distinction here. For a uniform lattice in a semi-simple Lie group, the rational cohomological dimension equals the dimension of the symmetric space, which is finite.

Now I'm working through the constraint that if $\Gamma$ is the fundamental group of a closed $n$-manifold with a $\mathbb{Q}$-acyclic universal cover, then $n$ must be at least the rational cohomological dimension of $\Gamma$.

But actually, I should step back—the real question here is whether such a manifold can exist at all, not how to construct one. Let me think about this differently: if $\Gamma$ is a uniform lattice in a semi-simple Lie group, it already has a natural geometric realization through the locally symmetric space $\Gamma \backslash G/K$, where $G/K$ is the associated symmetric space. The question becomes whether this locally symmetric space can be a closed manifold with the desired cohomological properties.

The issue is that when $\Gamma$ has torsion, the action on $G/K$ isn't free, so the quotient is an orbifold rather than a manifold. However, I can use Selberg's lemma: any arithmetic group has a torsion-free finite-index subgroup $\Gamma'$, and then $\Gamma' \backslash G/K$ is indeed a closed manifold with the right rational cohomology.

But I need to be careful about whether Selberg's lemma guarantees a *normal* subgroup or just any finite-index subgroup, since that affects what we can say about $\Gamma$ itself.

Let me think through this more carefully: if $\Gamma'$ is a torsion-free subgroup of finite index, then taking the intersection of all its conjugates gives me a normal torsion-free subgroup of finite index, since the conjugates are finite in number and the intersection of torsion-free groups stays torsion-free.

So I can work with a normal torsion-free subgroup $\Gamma' \trianglelefteq \Gamma$. The quotient manifold $M' = \Gamma' \backslash X$ is aspherical with fundamental group $\Gamma'$, and the finite quotient group $F = \Gamma/\Gamma'$ acts on it—though not necessarily freely, since elements of $\Gamma$ might have fixed points on $X$. This means $M'/F = \Gamma \backslash X$ is actually an orbifold rather than a manifold.

Now I'm wondering if I can construct a closed manifold with fundamental group $\Gamma$ that has a $\mathbb{Q}$-acyclic universal cover. Let me reconsider this more carefully. I know that for virtually torsion-free groups with finite virtual cohomological dimension, there's always a finite-dimensional model for the classifying space of proper actions, and for uniform lattices in semi-simple Lie groups, the symmetric space $X$ provides exactly this. The real question is whether I can modify or thicken this into a free action on something $\mathbb{Q}$-acyclic. I think this should be possible, and Davis's construction from 1983 seems like the right approach to explore here.

Actually, I'm recalling that there's a classical result stating that every virtually torsion-free group of type VFL is the fundamental group of a closed manifold with a $\mathbb{Q}$-acyclic universal cover, but I'm not entirely confident in the exact statement. Let me reconsider this more directly. Since $\Gamma$ has a torsion-free subgroup $\Gamma'$ of finite index and $M' = \Gamma' \backslash X$ is a closed aspherical manifold, I need to figure out how to connect this back to $\Gamma$ itself.

The issue is that while $M'$ has fundamental group $\Gamma'$ with contractible universal cover $X$, the finite quotient $F = \Gamma/\Gamma'$ acts on $M'$ but not freely—elements with torsion in $\Gamma$ will have fixed points. So I need a different approach to construct a manifold with fundamental group $\Gamma$ rather than just $\Gamma'$. The key is finding either a free action of $\Gamma$ on some space, or directly building a manifold with the right properties.

Let me reconsider using the Borel construction: if I take $E\Gamma \times_\Gamma X$, this quotient space should give me a manifold with fundamental group $\Gamma$ and contractible universal cover $X$.

But wait—the issue is that $B\Gamma$ becomes infinite-dimensional when $\Gamma$ has torsion, so this approach doesn't yield a finite-dimensional manifold. Instead, I should look for a finite-dimensional, $\mathbb{Q}$-acyclic free $\Gamma$-CW-complex $Y$; then $\Gamma \backslash Y$ would have the right fundamental group and $\mathbb{Q}$-acyclic universal cover, though it would be a CW-complex rather than a smooth manifold. To convert this into an actual manifold, I'd need to thicken the complex appropriately.

Actually, let me step back and think about what result this question is really asking about. A closed manifold whose universal cover is $\mathbb{Q}$-acyclic is sometimes called rationally aspherical or a rational $K(\pi, 1)$, and for such a manifold to exist, the fundamental group $\Gamma$ must be a rational Poincaré duality group—meaning its rational cohomology satisfies Poincaré duality.

Now, uniform lattices in semi-simple Lie groups are virtual Poincaré duality groups, since they contain torsion-free finite-index subgroups that are actual Poincaré duality groups (the fundamental groups of closed aspherical manifolds). And since rational cohomology is preserved under finite-index subgroups, these lattices are indeed rational Poincaré duality groups.

More precisely, if $\Gamma'$ is a Poincaré duality group of dimension $n$ with finite index in $\Gamma$, then $\Gamma$ satisfies Poincaré duality rationally—meaning $H^n(\Gamma; \mathbb{Q}[\Gamma]) \cong \mathbb{Q}$ and the higher cohomology vanishes appropriately.

Now I'm wondering whether every rational Poincaré duality group arises this way.

For uniform lattices in particular, I can construct examples using hyperbolic spaces. If I take a cocompact Fuchsian group with torsion, say acting on the hyperbolic plane, the quotient gives me a compact orbifold with the right cohomological properties.

But here's the key issue: I need the fundamental group of an actual closed manifold, not just an orbifold. A manifold with fundamental group $\Gamma$ exists precisely when $\Gamma$ acts freely on its universal cover, though the manifold doesn't have to be 2-dimensional. Let me think about whether I can construct such a free action that preserves the $\mathbb{Q}$-acyclicity property.

Actually, I believe the answer is yes. The Davis reflection group construction and related techniques from geometric group theory should allow me to build a closed manifold with the desired properties, though I need to verify the specific references about which groups admit such constructions.

Let me think about this differently. If $\Gamma$ is a uniform lattice in a semisimple Lie group $G$, then $\Gamma$ acts properly on the symmetric space $X = G/K$ with compact quotient, but the action isn't free when $\Gamma$ has torsion. The real question is whether I can find a compact manifold $M$ where $\pi_1(M) = \Gamma$ and the universal cover satisfies the rational acyclicity condition.

Using surgery theory, any finitely presented group like $\Gamma$ can be realized as the fundamental group of a closed manifold in dimension 4 or higher. But that doesn't automatically guarantee the universal cover will be $\mathbb{Q}$-acyclic—I need to be more careful about what properties the manifold construction preserves.

There are results from Davis and others on constructing closed manifolds with prescribed fundamental groups and controlled topology on the universal cover, which seems like the right direction. Let me try to sketch why the answer should be yes: if $\Gamma$ is a uniform lattice in a real Lie group, there's a natural way to build such a manifold.

Starting with the symmetric space $X = G/K$ where $G$ is the Lie group and $K$ is maximal compact, I can use Selberg's lemma to find a torsion-free finite-index subgroup $\Gamma'$ of $\Gamma$. This gives a closed aspherical manifold $M' = \Gamma' \backslash X$ with fundamental group $\Gamma'$. The quotient group $F = \Gamma/\Gamma'$ acts on $M'$, though not necessarily freely since the original torsion elements have fixed points that project down. Now I need to handle this action carefully to construct the desired manifold $N$.

The issue is that not every finite group acts freely on a sphere—only those with periodic cohomology do. Since $F$ could be an arbitrary finite group, I can't simply take a product with a sphere and arrange a free action. But I can use the fact that every finite group acts freely on some finite CW-complex or product of spheres, so I need to reconsider the construction approach. I was confusing myself—a finite group can't act freely on a contractible space, but it can act freely on a $\mathbb{Q}$-acyclic space with the right mod $p$ homology. Let me try a different angle: there's a theorem that every countable group with finite rational cohomological dimension is the fundamental group of a compact manifold whose universal cover is $\mathbb{Q}$-acyclic, though I need to verify the exact statement. Actually, I think there's a simpler approach using the fact that $\Gamma$ acts on $X$ properly and cocompactly with finite stabilizers.

If I consider the diagonal action of $\Gamma$ on $X \times E\Gamma$ where $E\Gamma$ is a contractible free $\Gamma$-CW-complex, this action is free and proper, and the quotient is homotopy equivalent to $B\Gamma$. The problem is that $E\Gamma$ is infinite-dimensional because $\Gamma$ has torsion, so the quotient isn't finite-dimensional. I need to find a finite-dimensional model instead.

Actually, I can use $X$ itself as the universal space for proper actions $\underline{E}\Gamma$. Since $X$ is a $\Gamma$-CW-complex with finite stabilizers and each fixed set $X^H$ for finite subgroups $H$ is contractible (because $X$ is CAT(0) and $H$ fixes a circumcenter), this works. But I'm going in circles trying to construct this rigorously. Let me step back and think about whether the answer is actually yes—I suspect the Davis reflection group trick can be applied here to construct closed manifolds with the desired properties.

The idea would be to start with a compact manifold with boundary having fundamental group $\Gamma$, then use right-angled Coxeter groups to double it repeatedly along the boundary, producing a closed manifold with the right fundamental group and a $\mathbb{Q}$-acyclic universal cover. Though I'm not confident this handles arbitrary uniform lattices with torsion correctly. Let me reconsider the problem more carefully.

Actually, I need to clarify what the question is really asking. Are we looking for at least one uniform lattice $\Gamma$ with 2-torsion for which such a manifold exists, or are we asking whether this is possible for all such lattices, or whether it's impossible for any of them? The question seems to be asking whether, given a specific $\Gamma$ of this type, we can construct a compact manifold without boundary whose fundamental group is $\Gamma$ and whose universal cover is $\mathbb{Q}$-acyclic.

Let me explore what constraints this places on $\Gamma$. If such a manifold $M$ exists, then since $\widetilde{M}$ is $\mathbb{Q}$-acyclic, the cohomology of $\Gamma$ with rational coefficients must match the cohomology of $M$. But $M$ being a closed oriented manifold means it satisfies Poincaré duality over $\mathbb{Q}$, so $\Gamma$ itself must be a rational Poincaré duality group. Now I need to check whether uniform lattices with 2-torsion can actually be rational Poincaré duality groups.

A uniform lattice in a semi-simple Lie group is indeed a rational Poincaré duality group. The key is that any such lattice has a torsion-free subgroup of finite index by Selberg's theorem, and this torsion-free subgroup is a Poincaré duality group since its quotient by the lattice action gives a closed aspherical manifold. Since having a finite-index Poincaré duality subgroup is enough to make the whole group a rational Poincaré duality group, the original lattice with torsion qualifies as well.

Now for Smith theory—it would seem to create an obstruction, since a free action of $\mathbb{Z}/p$ on an $\mathbb{F}_p$-acyclic space would require a nonempty fixed point set by Smith theory, contradicting freeness. But the universal cover is only $\mathbb{Q}$-acyclic, not $\mathbb{F}_p$-acyclic, so Smith theory doesn't apply directly. The space could easily have nontrivial $\mathbb{F}_p$-homology while remaining $\mathbb{Q}$-acyclic.

For the Euler characteristic approach, the formula $\chi(Y) = |F| \cdot \chi(Y/F)$ would give $\chi(\widetilde{M}) = 1$ if $\widetilde{M}$ were $\mathbb{Q}$-acyclic and finite. But since $\Gamma$ is infinite, $\widetilde{M}$ isn't a finite CW-complex, so the Euler characteristic isn't well-defined in the usual sense.

Even considering finite subgroups $F \leq \Gamma$ acting freely on $\widetilde{M}$ doesn't yield an obstruction, since the quotients are just non-compact manifolds. So far, I'm not finding any clear obstructions to the existence of such a manifold, which suggests the answer might actually be yes.

Let me try to construct one explicitly. I'll use the fact that $\Gamma$ has a torsion-free subgroup of finite index, giving us a closed aspherical manifold from that subgroup. Then I need to find a closed manifold with fundamental group $\Gamma$ whose universal cover is $\mathbb{Q}$-acyclic. A natural approach is to use a faithful representation of $\Gamma$ in a high-dimensional general linear group, leveraging the fact that $\Gamma$ is a lattice.

The key insight is that I need a finite-dimensional, simply connected, $\mathbb{Q}$-acyclic space where $\Gamma$ acts freely and cocompactly. Since $\Gamma$ already acts on $X$ with only finite stabilizers, I can try to resolve the singularities by replacing neighborhoods of points with nontrivial stabilizers with appropriate resolutions.

For each finite stabilizer subgroup $H$, I need $H$ to act freely on some space—ideally a sphere $S(V)$ where $V$ is a free real representation of $H$. But I'm running into the issue that not every finite group admits a free action on a sphere, and while every finite group has free representations, removing the trivial summand from the regular representation doesn't automatically give a free action on the resulting sphere. I need to think more carefully about which finite groups can act freely on spheres.

A finite group acts freely on a sphere $S^n$ only if it has periodic cohomology, which rules out many finite groups—for instance, $(\mathbb{Z}/2)^2$ doesn't act freely on any sphere, even though it's a perfectly valid stabilizer subgroup in a lattice. So I can't assume all stabilizers in $\Gamma$ will cooperate with this sphere construction. I need a different approach that works for arbitrary finite subgroups.

The key insight is that every finite group acts freely on some finite-dimensional, $\mathbb{Q}$-acyclic CW-complex. This is a classical result: for any finite group $H$, the rational cohomological dimension is zero, so by Swan's theorem and related results on Bredon cohomology, I can construct a finite-dimensional free $H$-CW-complex that's $\mathbb{Q}$-acyclic. This is much more flexible than requiring a sphere. $X \times S^n$ where $\Gamma$ acts freely on the whole space. Since $\Gamma$ acts on $X$ with only finite stabilizers, I need the sphere component to handle the torsion—specifically, every finite subgroup $H \leq \Gamma$ must act freely on $S^n$. This works when all finite subgroups have periodic cohomology, but breaks down for groups like $(\mathbb{Z}/2)^2$ that lack this property.

The fix is to use a product or join of spheres instead of a single sphere. Actually, there's a classical result from Borel and Serre that directly addresses this: for any discrete group $\Gamma$ acting properly and cocompactly on a contractible space with finite stabilizers, we can construct a finite-dimensional free $\Gamma$-CW-complex that is $\mathbb{Q}$-acyclic with compact quotient. This essentially settles the question, at least up to replacing the CW-complex with a manifold. The key is that we can use $X$ itself as a model for the classifying space of proper $\Gamma$-actions.

Now I'm thinking about how to transfer from proper actions to free actions while preserving $\mathbb{Q}$-acyclicity—we can take a join of $X$ with appropriate free $\Gamma$-spaces to achieve this. But actually, there might be a more direct approach using surgery theory and manifold models.

Let me step back and think about this more carefully. I can use Selberg's lemma to find a torsion-free normal subgroup $\Gamma'$ of finite index in $\Gamma$, which gives me a closed aspherical manifold $M' = \Gamma' \backslash X$ with fundamental group $\Gamma'$. Then the quotient $\Gamma/\Gamma'$ is a finite group acting on $M'$.

Using Whitney's embedding theorem, I can place $M'$ into Euclidean space and make this action equivariant by averaging the metric. Then I take a tubular neighborhood of $M'$ in this ambient space.

But wait, this approach isn't quite getting me where I need to go. Let me reconsider using the Borel construction instead. For a uniform lattice $\Gamma$ in a symmetric space $X$, the action is properly discontinuous with finite stabilizers. The key insight is that for any finite subgroup $H$ of $\Gamma$, since $X$ is CAT(0), the subgroup has a fixed point, and I can analyze the local action around that point.

The challenge is constructing a representation where $\Gamma$ acts freely—but $\Gamma$ is infinite and linear (being a lattice in a Lie group), so I need to think about what "free" even means in this context. A finite-dimensional representation won't give me a free action on a sphere for the whole group. Let me step back and reconsider the problem from scratch.

I'm thinking about using transformation group theory instead. The idea is to find a finite-dimensional $\mathbb{Q}$-acyclic manifold where $\Gamma$ acts freely and the quotient is compact. If I take a product $X \times S(V)$ where $V$ is chosen so that every finite subgroup of $\Gamma$ acts freely on the sphere, that might work. Since $\Gamma$ is linear (as a lattice in a real semi-simple Lie group), it has faithful finite-dimensional representations, so I can construct $V$ with the right properties for the torsion elements.

The key constraint is that for any nontrivial finite-order element $g \in \Gamma$, I need $g$ to have no fixed vectors in $V$. The adjoint representation alone won't guarantee this since $g$ might fix some vectors in the Lie algebra. So I'd need to take a direct sum of multiple copies and possibly twisted versions of the representation to kill all fixed vectors for every torsion element. Since $\Gamma$ has only finitely many conjugacy classes of finite subgroups, I can handle this systematically. properly on the CAT(0) space $X$, and the quotient $\Gamma \backslash X$ is compact; the number of conjugacy classes of finite subgroups is bounded by the number of orbits of simplices with nontrivial stabilizer), for each conjugacy class of finite subgroups, we can choose a representation where that subgroup acts without fixed vectors, and then take a direct sum.

More precisely: Let $H_1, \ldots, H_k$ be representatives of the conjugacy classes of nontrivial finite subgroups of $\Gamma$. For each $H_i$, I need a finite-dimensional real representation $V_i$ of $\Gamma$ where $V_i^{H_i} = 0$. Rather than constructing this through induction, I can use the fact that $\Gamma$ acts on the tangent bundle of $X$—at any fixed point $x_i$ of $H_i$, the action on the tangent space $T_{x_i}X$ gives a faithful representation of $H_i$ that has no nontrivial fixed vectors, since if $H_i$ acted trivially on the tangent space it would act trivially in a neighborhood of $x_i$. The tangent representation might still have fixed vectors though—even if $\rho_i$ is faithful, a nontrivial element could act as a reflection or rotation that fixes some subspace. So I need a different approach: for each $H_i$, I'll use the regular representation instead, which should give me the property I need. The key insight is that $X$ itself serves as a finite-dimensional model for the classifying space with finite stabilizers, and its dimension matches that of $G/K$. To connect this to the classifying space for free actions, I can apply the relative assembly map or use a completion procedure that transitions from proper actions to free ones. There's a dimensional bound relating these spaces through the finiteness obstruction, which depends on the maximum dimension across all finite subgroups.

Since $EH$ is infinite-dimensional for nontrivial finite groups $H$, this bound doesn't directly yield a finite-dimensional classifying space for free actions. But if I relax the requirement to just $\mathbb{Q}$-acyclicity rather than full contractibility, I can construct finite-dimensional free $H$-CW-complexes that are rationally acyclic, with their minimum dimension tied to the free rank of $H$. For instance, $\mathbb{Z}/2$ acts freely on $S^1$ and higher odd-dimensional spheres. Right, so $EH$ itself is contractible, but its $n$-skeleton $EH^{(n)}$ is only $(n-1)$-connected and won't be $\mathbb{Q}$-acyclic since there can be nonzero rational homology in dimension $n$. But here's the key insight: since finite groups have trivial rational cohomology in positive dimensions, there should exist a finite-dimensional free $H$-CW-complex that actually is $\mathbb{Q}$-acyclic by Dunwoody's theorem or related results.

Actually, I'm recalling that for any group with finite rational cohomological dimension $n$, we can construct a free $G$-CW-complex of dimension at most $n$ or $n+1$ that's $\mathbb{Q}$-acyclic. For finite groups where this dimension is 0, that would give us something 0 or 1-dimensional, but a 0-dimensional free $G$-set is only $\mathbb{Q}$-acyclic under specific conditions.

Let me think about this differently—the key result is that for a group with $\text{cd}_\mathbb{Q}(G) = n$, there's a free $G$-resolution of $\mathbb{Q}$ of length $n$, where each term in the resolution is a free module.

For finite groups, Maschke's theorem tells us $\mathbb{Q}[G]$ is semisimple, so every module is projective and we get a resolution of length 0. But this doesn't actually give us a free $G$-action in the topological sense.

What I really need is a free $G$-CW-complex $Y$ where the rational homology is trivial, which would correspond to the augmentation ideal being acyclic.

Let me work through a concrete case: $\mathbb{Z}/2$ acting on $S^1$ by antipodal map is free, but $S^1$ isn't $\mathbb{Q}$-acyclic. I should look at how $\mathbb{Z}/2$ acts on $\mathbb{R}^1$ instead.

Actually, I'm realizing I need examples where the action is free and the space is contractible. The universal cover $S^\infty$ of $\mathbb{RP}^\infty$ works but it's infinite-dimensional. For something finite-dimensional, I could use the sphere $S^{2n+1}$ covering $\mathbb{RP}^{2n+1}$ with the $\mathbb{Z}/2$ action being free on the fibers.

But wait—$S^{2n+1}$ itself isn't $\mathbb{Q}$-acyclic, so that doesn't help. I'm exploring whether I can construct something using mapping cones or lens spaces with odd-order actions, though I'm not sure these will give me what I need.

Let me shift approach: instead of acting on a sphere, what if I take a closed 3-manifold that's a $\mathbb{Q}$-homology sphere—meaning its rational homology matches $S^3$—and equip it with a free $\mathbb{Z}/2$-action?

Actually, I'm getting tangled up here. Let me refocus on what we're really after: a closed manifold $M$ with fundamental group $\Gamma$ (an infinite lattice in a semi-simple Lie group) whose universal cover $\widetilde{M}$ is $\mathbb{Q}$-acyclic. Since $\Gamma$ is infinite, $\widetilde{M}$ will be non-compact, simply connected, and $\mathbb{Q}$-acyclic—which is exactly the setup we need.

The key insight is that the symmetric space $X = G/K$ gives us precisely this: a non-compact, simply connected, contractible (hence $\mathbb{Q}$-acyclic) manifold that admits a proper $\Gamma$-action. The challenge now is whether we can actually construct the quotient $M = \Gamma \backslash X$ to get a closed manifold.

The action isn't free in general—the fixed point sets $X^H$ for non-trivial finite subgroups $H \leq \Gamma$ create singularities. But I can try to resolve these singularities through equivariant surgery along the singular set while preserving $\mathbb{Q}$-acyclicity. The surgery might introduce some homology, but if it's only torsion homology, the result would still be $\mathbb{Q}$-acyclic.

There's a classical result by Connolly-Kozniewski and Weinberger showing that for uniform lattices in semi-simple Lie groups, you can construct a closed manifold with the right fundamental group whose universal cover approximates the symmetric space, though I'm not recalling the precise statement. Let me shift to a more algebraic angle instead.

Since $\Gamma$ is a virtual Poincaré duality group of dimension $d = \dim(G/K)$, I can work with its rational homology properties directly. The realization of Poincaré duality groups is actually an open problem—the Borel conjecture—but since $\Gamma$ already acts on the contractible manifold $X$ with finite stabilizers, I have more structure to leverage. The Borel construction gives me a model for $B\Gamma$, and the quotient $\Gamma \backslash X$ is compact, which should help establish the duality properties I need.

A compact orbifold satisfies Poincaré duality over $\mathbb{Q}$, so $\mathcal{O} = \Gamma \backslash X$ should work, though the underlying space with singularities is getting complicated. Let me test this with a concrete example: taking $G = SL_2(\mathbb{R})$ and $K = SO(2)$ gives $X = \mathbb{H}^2$, and a uniform lattice $\Gamma$ in $SL_2(\mathbb{R})$ acts on the hyperbolic plane.

For a specific case, I'll use the triangle group $\Delta(2, 3, 7)$ with generators satisfying $a^2 = b^3 = c^7 = abc = 1$—this is a uniform lattice acting on $\mathbb{H}^2$ with a fundamental domain that's a hyperbolic triangle.

The element $a$ has order 2, giving the group torsion. Since $\Delta(2, 3, 7)$ is a virtual surface group with a torsion-free finite-index subgroup that's a surface group of genus $g \geq 2$, it has rational cohomological dimension 2. Now I need to check whether a closed manifold with this fundamental group could have a $\mathbb{Q}$-acyclic universal cover.

If such a manifold $M$ exists, its rational cohomology would match that of $\Delta(2, 3, 7)$. Since the group is virtually a surface group, the cohomology should be concentrated in degrees 0, 1, and 2, with $H^0 = \mathbb{Q}$ and $H^2 = \mathbb{Q}$. But I need to reconsider the abelianization—the relation $a^2 = b^3 = c^7 = abc$ actually forces the abelianization to be trivial, which would make $H^1 = 0$. Working through the algebra more carefully: from $2b = -2c$ and the torsion conditions, I can derive that $6b = 0$ and $6c = 0$. Combined with $7c = 0$, this forces $c = 0$, which then gives $b = 0$ and $a = 0$. So the abelianization turns out to be trivial.

Since the first homology vanishes, the cohomology also vanishes in degree 1. And because $\Delta(2, 3, 7)$ is a virtual surface group acting on the hyperbolic plane with rational Poincaré duality in dimension 2, the rational cohomology is concentrated in degrees 0 and 2, each isomorphic to $\mathbb{Q}$.

But now I'm second-guessing the Euler characteristic calculation—it should really be computed using the orbifold Euler characteristic rather than the ordinary one. Let me think about this more carefully using the relationship between the orbifold Euler characteristic of the quotient space and the topology of the fundamental domain. I'm second-guessing the formula for the Euler characteristic of a triangle group—let me work through this more carefully. For $\Delta(p,q,r)$, the relationship between the orbifold Euler characteristic and the group's Euler characteristic involves the signature, and I need to be precise about whether I'm including all the correction terms properly. I'm working through the orbifold Euler characteristic formula by identifying the vertex and edge orbits under the action of the triangle group, where each orbit contributes based on its stabilizer size. Rather than enumerate all the orbits explicitly, I'll apply the standard formula directly: $\chi_{orb}(\Delta(2,3,7) \backslash \mathbb{H}^2) = 1 - \frac{1}{2} - \frac{1}{3} - \frac{1}{7}$. I'm working through the Gauss-Bonnet formula for hyperbolic orbifolds and realizing the correct formula for a triangle orbifold with angles π/p, π/q, π/r is χ_orb = 1/p + 1/q + 1/r - 1. Let me verify this with the specific example of Δ(2,3,7) by computing the sum of reciprocals.

Now I'm connecting this to the relationship between a group and its torsion-free subgroups—the orbifold Euler characteristic scales by the index, and the actual Euler characteristic of the covering surface relates back through this index. I need to be careful about how the cohomological definition of Euler characteristic ties into this geometric picture. I need to distinguish between two different notions of Euler characteristic here. The rational Euler characteristic for virtually torsion-free groups like $\Delta(2,3,7)$ is defined using a torsion-free finite-index subgroup, giving $\chi(\Delta) = -1/42$. But when I compute $\sum (-1)^i \dim_\mathbb{Q} H^i(\Gamma; \mathbb{Q})$ using rational cohomology, I'm getting something different because the group has torsion, and these two invariants don't necessarily coincide. For a virtual Poincaré duality group acting on the hyperbolic plane, the rational cohomology is concentrated in degrees 0 through 2, with $H^0 = \mathbb{Q}$. For the triangle group $\Delta(2, 3, 7)$ specifically, I've established that $H^1 = 0$, and by Poincaré duality in dimension 2, $H^2$ must also be $\mathbb{Q}$. Now I'm applying Poincaré duality to relate the cohomology with rational coefficients to homology via the dualizing module—for an orientable group like $\Delta(2, 3, 7)$, this gives me $H^k(\Gamma; \mathbb{Q}) \cong H_{n-k}(\Gamma; \mathbb{Q})$, so for $n = 2$ I can compute the specific cohomology groups.

Since $\Gamma$ is a Poincaré duality group, the homology groups I computed earlier directly determine the cohomology: $H^0 \cong H_2 = \mathbb{Q}$, $H^1 \cong H_1 = 0$ (because the abelianization is trivial), and $H^2 \cong H_0 = \mathbb{Q}$, giving me an Euler characteristic of 2.

This means for any closed 2-manifold with fundamental group $\Gamma$ and $\mathbb{Q}$-acyclic universal cover, the cohomology of the manifold itself is determined by the group cohomology.

But wait—a closed surface with Euler characteristic 2 is the sphere, which has trivial fundamental group, not $\Gamma$. So I can't realize $\Gamma$ as the fundamental group of a closed 2-manifold with these properties.

However, I don't need to stick to dimension 2. I should look for a closed manifold of some higher dimension $n$ with $\pi_1(M) = \Gamma$ instead.

If the universal cover $\widetilde{M}$ is $\mathbb{Q}$-acyclic, then the cohomology of $M$ with rational coefficients is determined by the group cohomology of $\Gamma$. Combined with Poincaré duality on $M$, this forces $\Gamma$ to be a rational Poincaré duality group of dimension $n$. But $\Gamma$ is only a virtual Poincaré duality group of dimension $d = \dim(G/K)$, which creates a constraint I need to work through.

So the dimension must match: $n = d$, meaning $M$ is a closed $d$-manifold. Now I'm checking whether such a manifold can actually exist—one with fundamental group $\Gamma$ and $\mathbb{Q}$-acyclic universal cover. For the specific case of $\Gamma = \Delta(2,3,7)$ where $d = 2$, the rational cohomology would be $(\mathbb{Q}, 0, \mathbb{Q})$, giving Euler characteristic 2. But this is problematic because the only closed surface with that Euler characteristic is the sphere, which doesn't have the right fundamental group.

Let me reconsider the cohomology structure. For a closed orientable surface, I'd expect $H^0 = \mathbb{Q}$ and $H^2 = \mathbb{Q}$, but the vanishing of $H^1$ is what's constraining things here.

If $H^1(M; \mathbb{Q}) = 0$, then the genus must be zero, which forces $M = S^2$. But that's impossible since $\pi_1(S^2)$ is trivial, not isomorphic to $\Gamma$. A non-orientable surface would have $H^2(M; \mathbb{Q}) = 0$, contradicting what we know. So it seems like there's no closed manifold with the required properties for this particular lattice.

But wait—I was assuming $M$ is 2-dimensional. If $M$ has higher dimension $n > d$, then Poincaré duality gives $H^n(M; \mathbb{Q}) = \mathbb{Q}$, but the cohomological dimension of $\Gamma$ is only $d$, so $H^n(\Gamma; \mathbb{Q}) = 0$—a contradiction. Conversely, if $n < d$, then $H^d(M; \mathbb{Q}) = 0$ while $H^d(\Gamma; \mathbb{Q}) \neq 0$, which is also impossible. So the dimension of $M$ must equal $d$.

For $\Gamma = \Delta(2, 3, 7)$, I've verified that $H^2(\Gamma; \mathbb{Q}) = \mathbb{Q}$ using Poincaré duality, so if $M$ is a closed 2-manifold, its cohomology ring must match $\Gamma$'s, which forces a contradiction.

Now I need to rule out higher dimensions. If $\dim M = n > 2$, then $H^n(M; \mathbb{Q}) = \mathbb{Q}$ by Poincaré duality, but $H^n(\Gamma; \mathbb{Q}) = 0$ for $n > 2$, which is incompatible. but $H^n(\Gamma; \mathbb{Q}) = 0$. So we need $H^n(\widetilde{M}; \mathbb{Q}) \neq 0$ to account for this. But we assumed $\widetilde{M}$ is $\mathbb{Q}$-acyclic!

Wait, the isomorphism $H^*(M; \mathbb{Q}) \cong H^*(\Gamma; \mathbb{Q})$ requires $\widetilde{M}$ to be $\mathbb{Q}$-acyclic. Let me think about the spectral sequence more carefully: if $\widetilde{M}$ is $\mathbb{Q}$-acyclic, then the cohomology of $M$ should be determined entirely by the group cohomology of $\Gamma$, which would give us $H^*(M; \mathbb{Q}) \cong H^*(\Gamma; \mathbb{Q})$. For a closed $n$-manifold, the top cohomology $H^n(M; \mathbb{Q}) = \mathbb{Q}$ when orientable, which would require $n = 2$ to match $H^*(\Gamma; \mathbb{Q})$. But then $M = S^2$ with trivial fundamental group, contradicting $\pi_1(M) = \Gamma$. If $M$ is non-orientable instead, the top cohomology vanishes over $\mathbb{Q}$, which also doesn't match.

For dimension 3, a non-orientable closed 3-manifold would have $H^3(M; \mathbb{Q}) = 0$, $H^2(M; \mathbb{Q}) = \mathbb{Q}$, $H^1(M; \mathbb{Q}) = 0$, and $H^0(M; \mathbb{Q}) = \mathbb{Q}$, matching the cohomology of $\Gamma$. But I need to check what constraints the fundamental group and other properties place on such a manifold. When the cover space is $\mathbb{Q}$-acyclic, the spectral sequence tells me that $H^*(M; \mathbb{Q})$ should match $H^*(\Gamma; \mathbb{Q})$, which shouldn't depend on orientation. But I also need to check the twisted coefficients: $H^*(M; \mathbb{Q}^w)$ should equal $H^*(\Gamma; \mathbb{Q}^w)$ where the orientation character acts on the coefficient module. Poincaré duality then relates these two cohomology groups...

So $\Gamma$ itself must be a Poincaré duality group of dimension $n$ with the appropriate dualizing module. For $\Delta(2,3,7)$ specifically, it's a virtual Poincaré duality group of dimension 2 with trivial dualizing module over $\mathbb{Q}$ since it's a uniform lattice in $SL_2(\mathbb{R})$.

Actually, I need to be more careful here—the standard presentation $\langle a, b, c \mid a^2 = b^3 = c^7 = abc = 1 \rangle$ defines the orientation-preserving von Dyck group, not the full reflection triangle group that would include orientation-reversing elements. Since $\Gamma = D(2, 3, 7)$ is an orientation-preserving Poincaré duality group of dimension 2, I can apply Poincaré duality to compute the cohomology: the top cohomology group $H^2(\Gamma; \mathbb{Q})$ is isomorphic to $\mathbb{Q}$, the degree-0 cohomology matches the degree-2 homology as $\mathbb{Q}$, and the middle cohomology $H^1(\Gamma; \mathbb{Q})$ vanishes, giving me the full rational cohomology ring $(\mathbb{Q}, 0, \mathbb{Q})$.

Now I'm checking whether a closed manifold $M$ with fundamental group $\Gamma$ and $\mathbb{Q}$-acyclic universal cover can have this cohomology. If $M$ is 2-dimensional, it would be an orientable surface with vanishing first Betti number, forcing $M = S^2$ with trivial fundamental group—a contradiction. For higher dimensions, an orientable $n$-manifold must have $H^n(M; \mathbb{Q}) = \mathbb{Q}$, but the group cohomology has $H^n(\Gamma; \mathbb{Q}) = 0$ for $n > 2$, which creates an incompatibility.

For non-orientable manifolds, the situation is different since $H^n(M; \mathbb{Q}) = 0$, which is consistent with the group cohomology. But Poincaré duality with twisted coefficients introduces additional constraints—I'd need the twisted cohomology of $M$ to match that of $\Gamma$, which complicates things further. Let me reconsider what happens in lower dimensions.

For a 3-dimensional non-orientable manifold, the cohomology is straightforward: $H^0 = \mathbb{Q}$, $H^1 = 0$, $H^2 = \mathbb{Q}$, $H^3 = 0$. Poincaré duality with the orientation character $w$ relates homology and twisted cohomology, so $H_3(M; \mathbb{Q}) \cong H^0(M; \mathbb{Q}^w)$. But for a non-orientable 3-manifold, $H_3(M; \mathbb{Q}) = 0$, which creates a contradiction.

The issue is that $H^0(M; \mathbb{Q}^w)$ consists of the $\Gamma$-invariants under the twisted action. Since $w$ is nontrivial, there's some element $g$ with $w(g) = -1$, forcing any invariant $x$ to satisfy $x = -x$, which means $x = 0$. So the twisted cohomology vanishes as expected.

Now I'm using the universal coefficient theorem to relate homology and cohomology: $H_0(M; \mathbb{Q}) \cong \mathbb{Q}$ gives $H^3(\Gamma; \mathbb{Q}^w) = \mathbb{Q}$, the vanishing of $H_1(M; \mathbb{Q})$ implies $H^2(\Gamma; \mathbb{Q}^w) = 0$, and I'm checking what $H_2(M; \mathbb{Q})$ tells us about $H^1(\Gamma; \mathbb{Q}^w)$.

Wait, I'm running into issues with non-orientable manifolds here—the standard duality formulas don't apply cleanly. Let me step back and think about this more carefully.

The real constraint is that if $\Gamma$ is a rational Poincaré duality group of dimension $n$ and the fundamental group of a closed $m$-manifold with $\mathbb{Q}$-acyclic universal cover, then we must have $m = n$. I should prove this by examining what the manifold structure forces on the cohomology. $H^*(M; \mathbb{Q}) = H^*(\Gamma; \mathbb{Q})$, and $M$ satisfies Poincaré duality in dimension $m$. So $\Gamma$ satisfies rational Poincaré duality in dimension $m$. But $\Gamma$ is also a rational PD group of dimension $n$. If both hold, then $m = n$ (since the dualizing dimension is unique).

Actually wait, let me be more careful. $\Gamma$ is a rational PD group of dimension $n$ means:
- $H^n(\Gamma; \mathbb{Q}[\Gamma]) \cong \mathbb{Q}$
- $H^i(\Gamma; \mathbb{Q}[\Gamma]) = 0$ for $i \neq n$

This is intrinsic to the group itself and uniquely determines $n$. Now if $M$ is a closed $m$-manifold with $\mathbb{Q}$-acyclic universal cover and fundamental group $\Gamma$, then the cohomology of $M$ matches that of $\Gamma$, and Poincaré duality on $M$ gives us the same duality for $\Gamma$ with the appropriate orientation character. So the cohomology groups of $\Gamma$ must satisfy the same duality relations in dimension $m$. The dimension of a Poincaré duality group is an intrinsic invariant, so $m = n$. This means for a uniform lattice $\Gamma$ in $G$ with symmetric space $X$ of dimension $d$, any closed manifold $M$ with $\pi_1(M) = \Gamma$ and $\mathbb{Q}$-acyclic universal cover must have dimension $d$.

The constraint becomes: find a closed $d$-manifold $M$ where $\pi_1(M) = \Gamma$ and the rational cohomology matches that of $\Gamma$ while satisfying Poincaré duality. In dimension 2, this fails because the only surface with the right rational cohomology is $S^2$, which has trivial fundamental group. Now I'm wondering whether this obstruction persists in higher dimensions, or if there's more flexibility when $d \geq 3$.

Let me explore what happens with a uniform lattice in $SO(n,1)$ for $n \geq 3$, especially one with 2-torsion. For $n \geq 5$, surgery theory gives us tools to potentially construct such a manifold. But I should verify something basic first—can a group with torsion even be a fundamental group of a closed manifold? Yes, absolutely; $\mathbb{R}P^n$ has fundamental group $\mathbb{Z}/2$, and more generally any finitely presented group is realizable as the fundamental group of some closed $n$-manifold for $n \geq 4$. So $\Gamma$ definitely arises as $\pi_1$ of some closed manifold. The real challenge is finding one where the universal cover is $\mathbb{Q}$-acyclic.

I think there's a more direct approach here using Selberg's lemma and a construction similar to Davis's work. Since $\Gamma$ is finitely presented, it has a torsion-free normal subgroup of finite index, and this gives us a closed aspherical manifold with that torsion-free group as its fundamental group. Then a finite quotient group acts on this manifold, and we can potentially use this action to build what we need.

The key insight is that when we look at the action on the universal cover, elements of finite order have fixed point sets that are totally geodesic submanifolds. Near these fixed points, we can perform a local surgery: replace a disc where the group acts by negation with a product of a lower-dimensional disc and a circle, where the group acts by negation on just one factor.

But I'm running into an issue—negation on a disc still has a fixed point at the origin, so this replacement doesn't actually eliminate the fixed points. Let me step back and reconsider what "acyclic over $\mathbb{Q}$" really means for the universal cover: it should have trivial rational homology in positive degrees, with only $H_0$ being $\mathbb{Q}$.

Now I'm wondering whether the answer is actually yes, at least for higher-dimensional manifolds where I have more flexibility. The 2-dimensional case with the triangle group $D(2,3,7)$ seemed to block any closed surface from working, but maybe I can escape this constraint by working in higher dimensions. Let me reconsider whether the dimension of $M$ is truly forced to match the dimension of the symmetric space.

Since $\Gamma$ has rational cohomological dimension 2 as a virtual surface group, its rational cohomology vanishes above degree 2. For a closed orientable $m$-manifold with the same rational cohomology as $\Gamma$, the top cohomology $H^m(M; \mathbb{Q})$ must be $\mathbb{Q}$, which would force $m = 2$ since $\Gamma$ has no cohomology in degrees above 2.

For a non-orientable manifold, the top cohomology vanishes, so $m$ could potentially be larger than 2. Let me explore whether $m = 3$ works with a non-orientable manifold, checking if I can construct a rational cohomology ring that matches $\Gamma$'s.

Now I'm working through Poincaré duality with twisted coefficients for the non-orientable case, using the orientation character to relate homology and cohomology groups across different dimensions. So for a closed 3-manifold, if the cohomology is $(\mathbb{Q}, 0, \mathbb{Q}, 0)$, then by universal coefficients the homology groups are $H_0 = \mathbb{Q}, H_1 = 0, H_2 = \mathbb{Q}, H_3 = 0$, which means the manifold must be non-orientable since $H_3$ vanishes.

Now applying Poincaré duality with twisted coefficients, I can relate the homology groups to cohomology with the orientation sheaf: $H_k(M; \mathbb{Q}) \cong H^{3-k}(M; \mathbb{Q}^w)$, which gives me the twisted cohomology groups in terms of what I already know about homology.

For the cohomology of $M$ with twisted coefficients, I'm using the fact that $\widetilde{M}$ is $\mathbb{Q}$-acyclic to apply a spectral sequence argument. The key observation is that the spectral sequence for the covering map $\widetilde{M} \to M$ with coefficients in $\mathbb{Q}^w$ collapses because the only nonzero $E_2$ term comes from $H^p(\Gamma; \mathbb{Q})$, so the twisted cohomology of $M$ is determined entirely by the group cohomology of $\Gamma$. I'm working through the spectral sequence for cohomology with local coefficients—when we have a covering $\widetilde{M} \to M$ with deck group $\Gamma$ and a local system $\mathcal{L}$ corresponding to a $\Gamma$-module $L$, the $E_2$ page is $H^p(\Gamma; H^q(\widetilde{M}; L))$. In the special case where $L = \mathbb{Q}^w$ is one-dimensional with $\Gamma$ acting via the twist $w$, and $\widetilde{M}$ is $\mathbb{Q}$-acyclic, I need to figure out what $H^q(\widetilde{M}; \mathbb{Q}^w)$ actually is.

The key issue is that the $\Gamma$-action on $H^q(\widetilde{M}; \mathbb{Q})$ isn't just the action on the space—it's a mix of the deck transformations and the coefficient action. For $H^0(\widetilde{M}; \mathbb{Q})$, since $\widetilde{M}$ is connected, the $\Gamma$-action is trivial, giving us $\mathbb{Q}$ with no twist. But I need to be more careful about the higher cohomology groups and how the twist interacts with them. The spectral sequence has $E_2$ term given by $H^p(\Gamma; H^q(\widetilde{M}; \mathbb{Q}) \otimes \mathbb{Q}^w)$, where $\Gamma$ acts diagonally—on the cohomology via deck transformations and on $\mathbb{Q}^w$ via the character $w$. Since $\widetilde{M}$ is $\mathbb{Q}$-acyclic, the only nonzero cohomology is $H^0(\widetilde{M}; \mathbb{Q}) = \mathbb{Q}$ with trivial $\Gamma$-action.

This collapses the spectral sequence: $E_2^{p,0} = H^p(\Gamma; \mathbb{Q}^w)$ and all other terms vanish, so $H^n(M; \mathbb{Q}^w) = H^n(\Gamma; \mathbb{Q}^w)$. For Poincaré duality to hold, I need $H^0(\Gamma; \mathbb{Q}^w) = 0$ (automatic for any nontrivial $w$) and $H^1(\Gamma; \mathbb{Q}^w)$ to satisfy certain conditions.

Now I'm checking whether $\Gamma = D(2,3,7)$ admits a homomorphism $w: \Gamma \to \{\pm 1\}$ that makes these cohomology groups work out. Since the abelianization is trivial, the only such homomorphism is the trivial one, which means $\mathbb{Q}^w = \mathbb{Q}$ and I'm back to ordinary cohomology.

But that gives $H^0(\Gamma; \mathbb{Q}) = \mathbb{Q}$, not zero—a contradiction. So the non-orientable case fails for dimension 3.

For dimension 4 with non-orientable structure, Poincaré duality would require $H^0(\Gamma; \mathbb{Q}^w) \cong H_4(M; \mathbb{Q}) = 0$, which forces $w$ to be nontrivial. Yet again, the trivial abelianization means no such nontrivial homomorphism exists.

This exhausts all possibilities: any closed manifold with fundamental group $\Gamma = D(2,3,7)$ and $\mathbb{Q}$-acyclic universal cover would need either an orientable structure in dimension 2 (giving $\pi_1 = 0$) or a non-orientable structure (impossible due to the trivial abelianization).

Now I'm verifying that $D(2,3,7)$ actually is a uniform lattice in $PSL_2(\mathbb{R})$—which it is, as a triangle group—and checking whether it has 2-torsion by examining its presentation.

</details>

---

## Response


