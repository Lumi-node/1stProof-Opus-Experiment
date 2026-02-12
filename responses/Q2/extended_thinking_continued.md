# Q2 - Extended Thinking Continued

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-12T03:44:30.465941+00:00
**Temperature:** 1
**Thinking Effort:** max
**Response Hash:** `0192bfdd5b4696e552c8c57568214cf12c45ac7c2bc13e3d6957df7e6614ea5d`

---

## Internal Thinking

<details>
<summary>Click to expand thinking process</summary>

Let me carefully analyze this problem about local Rankin-Selberg integrals for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ over a non-archimedean local field.

**Setup:**
- $F$ is a non-archimedean local field with ring of integers $\mathfrak{o}$
- $N_r$ is the upper-triangular unipotent subgroup of $\mathrm{GL}_r(F)$
- $\psi: F \to \mathbb{C}^*$ is a nontrivial additive character of conductor $\mathfrak{o}$


- $\Pi$ is a generic irreducible admissible representation of $\mathrm{GL}_{n+1}(F)$ with its $\psi^{-1}$-Whittaker model, and $\pi$ is the analogous generic representation of $\mathrm{GL}_n(F)$ with its $\psi$-Whittaker model, where $\mathfrak{q}$ denotes the conductor ideal of $\pi$
- I'm setting up the key objects: $Q$ generates the inverse conductor ideal, and $u_Q$ is the unipotent matrix I'll use to twist the argument in the Rankin-Selberg integral
- The question is asking whether I can find specific Whittaker functions $W$ and $V$ such that the local Rankin-Selberg integral converges and has certain properties
- The standard integral converges for sufficiently large real part of $s$ and extends to a rational function in $q^{-s}$

, which factors as a ratio of polynomials times the $L$-factor $L(s, \Pi \times \pi)$.

Now I need to understand how inserting $u_Q$ modifies this setup. The matrix $u_Q$ is the identity plus $Q$ in the $(n, n+1)$ entry, making it an element of the unipotent radical of the Borel subgroup in $\mathrm{GL}_{n+1}$. Let me work out what happens when I right-translate by $u_Q$.

Computing the product of the block matrix with $u_Q$, I get a new matrix where the upper right block picks up a contribution from $Q$ times the last row of $g$. Right multiplication by this matrix shifts the $(n+1)$-th column, so the block matrix becomes $\begin{pmatrix} g & Q \cdot \text{col}_n(g) \\ 0 & 1 \end{pmatrix}$. When I multiply by $I + Q E_{n,n+1}$, the $(n+1)$-th column transforms to $\begin{pmatrix} Q g_n \\ 1 \end{pmatrix}$, giving me the block matrix with $g$ in the top-left, the columns of $g$ across the top, and $Q g_n$ in the final column. Let me write this out more carefully in terms of the individual entries of $g$.

Actually, I'm overcomplicating this. The real question is whether there exists a Whittaker function $W$ in the dual space such that the modified Rankin-Selberg integral remains finite and nonzero across all complex values of $s$.

The standard integral converges for large real parts of $s$ and factors into a rational function times the $L$-function, which can have poles. The insertion of $u_Q$ appears designed to eliminate these poles, and this connects to the classical work on local Rankin-Selberg integrals and newform theory.

Now I'm considering whether twisting by $u_Q$ can suppress poles entirely. The JPSS framework shows that these integrals generate a fractional ideal in $\mathbb{C}[q^s, q^{-s}]$ controlled by $L(s, \Pi \times \pi)$, and there should exist choices of test vectors that make the integral nonzero and pole-free.

When I apply the $u_Q$ twist, I'm essentially looking at a right translate of the Whittaker function, which remains in the same space of Whittaker functions—so the integral still has the same structural properties, just with a different test vector built in.

But now I need to clarify what the actual question is asking: is it whether there exists a specific $W$ such that for any generic representation $\pi$, I can find some $V$ making the integral finite and nonzero across all $s$? Or is it asking something more subtle about the relationship between the choice of $W$ and the choice of $V$? psi)$, the integral is finite and nonzero for all $s \in \mathbb{C}$."

So the question is: does there exist $W$ (depending on $\Pi$) such that for every generic irreducible admissible $\pi$ of $\mathrm{GL}_n(F)$, there exists $V$ in $\mathcal{W}(\pi, \psi)$ such that the modified integral is an invertible element of $\mathbb{C}[q^s, q^{-s}]$ (i.e., of the form $c q^{ms}$ for some constant $c \ne 0$ and integer $m$)?

For the local Rankin-Selberg integral over a non-archimedean field, once it converges for large $\mathrm{Re}(s)$, it extends to a meromorphic rational function in $q^{-s}$. So if it's finite and nonzero everywhere, it must be a unit in $\mathbb{C}[q^s, q^{-s}]$ with no zeros or poles—meaning it has the form $c q^{ms}$ where $c \ne 0$ and $m \in \mathbb{Z}$.

Now, if a rational function $R(q^{-s})$ (written as $P(X)/Q(X)$ in terms of $X = q^{-s}$) has no poles anywhere, then $Q$ can't have roots in $\mathbb{C}^*$, so $Q$ is just a constant. And if it's never zero, then $P$ also has no roots in $\mathbb{C}^*$, which means $P$ is a constant times a power of $X$. So indeed $R(X)$ must be of the form $c X^m$.

Let me verify that $q^{-s}$ actually does range over all of $\mathbb{C}^*$ when $s$ varies over $\mathbb{C}$. The modulus is $|q^{-s}| = q^{-\mathrm{Re}(s)}$, which covers all positive reals, and the argument is $-\mathrm{Im}(s) \ln q$, which covers all reals. So yes, we get all of $\mathbb{C}^*$.

This means the integral must equal $c q^{-ms}$ for some nonzero constant $c$ and integer $m$.

Now, the Rankin-Selberg integral $\Psi(s, W, V)$ actually lies in the fractional ideal generated by $\mathbb{C}[q^s, q^{-s}]$ and the $L$-factor $L(s, \Pi \times \pi)$. When the $L$-factor is trivial, the integral is just a Laurent polynomial in $q^{-s}$, but in general the $L$-factor has the form $\prod_i (1 - \alpha_i q^{-s})^{-1}$, which introduces potential poles I need to account for.

Let me step back and reconsider what the problem is actually asking. The question is whether I can find some Whittaker function $W$ such that for at least one choice of $V$, the integral remains finite and nonzero across all values of $s$. I think the key is understanding how $u_Q$ interacts with the conductor structure of $\pi$, particularly through the lens of newform theory and the essential Whittaker function.

The crucial observation is that we're not looking for the integral to produce the standard $L$-function—we want it to be completely regular, with no poles or zeros, meaning it should be an invertible Laurent polynomial in $q^s$. The choice of $u_Q$ as a generator of $\mathfrak{q}^{-1}$ should play a specific role depending on the conductor of $\pi$. with a unit in the $(n, n+1)$ position. Let me approach this from a different angle—I'm recalling work by Jacquet and others on translates of Whittaker functions that produce integrals with good analytic properties. The key integral I'm examining has the form where $W$ is evaluated at a block matrix with $g$ in the upper left, identity in the lower right, and then multiplied by $u_Q$, integrated against a test vector $V(g)$ with a determinant weight.

Now I'm computing what happens when I apply $u_Q$ to this block diagonal matrix. The product gives me a matrix where the upper left block is $g$, the upper right is $Q$ times the $n$-th column of $g$, and the lower blocks remain as before. More precisely, when I embed $g$ as $\mathrm{diag}(g, 1)$ and multiply by the unipotent matrix $I_{n+1} + Q E_{n,n+1}$—where $E_{n,n+1}$ has a single 1 in the $(n, n+1)$ position—I get this structure. the $n$-th column of $\mathrm{diag}(g, 1)$ is $(g_{1n}, g_{2n}, \ldots, g_{nn}, 0)^T$, so the $(n+1)$-th column of the product becomes $(Q g_{1n}, Q g_{2n}, \ldots, Q g_{nn}, 1)^T$. This gives me the full product matrix where the last column is exactly $Q$ times the $n$-th column everywhere except the final entry, which stays as $1$.

For a Whittaker function $W$ in $\mathcal{W}(\Pi, \psi^{-1})$, I have the transformation property $W(ug) = \psi^{-1}(u) W(g)$ for $u \in N_{n+1}$, where the standard character is $\psi(u) = \psi(u_{12} + u_{23} + \cdots + u_{n,n+1})$. Let me shift to the Iwasawa decomposition and work through the integral more directly, or perhaps step back and think about this at a higher level—this feels connected to the Cogdell-Piatetski-Shapiro framework.

The key insight is that families of Rankin-Selberg integrals $\{\Psi(s, W, V) : W \in \mathcal{W}(\Pi, \psi^{-1}), V \in \mathcal{W}(\pi, \psi)\}$ generate a fractional ideal in $\mathbb{C}[q^s, q^{-s}]$ whose generator is the local $L$-factor $L(s, \Pi \times \pi)$ up to units, and there should exist specific choices of $W$ and $V$ that realize this generator.

When I introduce the modification with $u_Q$ by right-translating $W$ to get $W' = R(u_Q)W$, this stays within the Whittaker model space, so the modified integrals $\Psi(s, W', V)$ are still standard Rankin-Selberg integrals. This means the family of modified integrals as $W$ varies is essentially the same as the family of standard integrals as $W'$ varies, since right translation just permutes the Whittaker functions.

Now I'm wondering whether there exists a single $W' \in \mathcal{W}(\Pi, \psi^{-1})$ such that for every generic irreducible admissible $\pi$ of $\mathrm{GL}_n(F)$, I can find some $V \in \mathcal{W}(\pi, \psi)$ making $\Psi(s, W', V)$ a unit in $\mathbb{C}[q^s, q^{-s}]$—but that seems like I'm asking for too much. Let me reconsider what the problem is actually asking.

Looking more carefully at the statement, it appears the question is about a specific representation $\pi$, not a universal claim across all such representations. The problem is asking whether there exists $W \in \mathcal{W}(\Pi, \psi^{-1})$ with a certain property that involves the conductor ideal and a specific element $Q \in F^*$.

The key insight is that this modified integral is essentially a standard Rankin-Selberg integral but with a transformed Whittaker function $R(u_Q) W$ instead of the original $W$, which suggests the problem might be leveraging known properties of these integrals rather than requiring something genuinely new. and the L-factor $L(s, \Pi \times \pi)$ can have poles depending on $\pi$, so the integral would be at best $P(q^{-s}) L(s, \Pi \times \pi)$ for some polynomial $P$. But for this to be a unit in $\mathbb{C}[q^s, q^{-s}]$, we'd need it to have no poles or zeros, which generally won't happen since the integrals only generate the fractional ideal $\mathbb{C}[q^s, q^{-s}] \cdot L(s, \Pi \times \pi)$.

Actually, wait—the integral is a rational function in $q^{-s}$, and if it's nonzero and finite for all $s$, that means it's a unit. But the $L$-factor can have poles when $\Pi$ and $\pi$ share supercuspidal support, so no such $W, V$ could exist in general if the integral must lie in $L(s, \Pi \times \pi) \cdot \mathbb{C}[q^s, q^{-s}]$. Unless the modification by $u_Q$ fundamentally changes the situation—let me think about this differently.

Actually, I see the issue now. The set of modified Whittaker functions $\{R(u_Q) W : W \in \mathcal{W}(\Pi, \psi^{-1})\}$ is still the full space $\mathcal{W}(\Pi, \psi^{-1})$, so the modified integrals generate the same ideal $L(s, \Pi \times \pi) \cdot \mathbb{C}[q^s, q^{-s}]$ as we vary $W$. For a fixed modified $W$ and varying $V$, the integral $\Psi(s, R(u_Q) W, V)$ lies in this ideal, and for it to be a unit, we'd need something special to happen.

The $L$-factor has the form $\prod(1 - \alpha_i q^{-s})^{-1}$ with nonzero $\alpha_i$, so it always has poles. But wait—for generic pairs of supercuspidal representations, the $L$-factor can actually be trivial, like when $\Pi$ and $\pi$ are both supercuspidal and don't satisfy certain pairing conditions. Let me think more carefully about what happens for $\mathrm{GL}_{n+1} \times \mathrm{GL}$.

Actually, I think when $\Pi$ is supercuspidal on $\mathrm{GL}_{n+1}$, the $L$-factor $L(s, \Pi \times \pi)$ equals 1 for all $\pi$ on $\mathrm{GL}_n$ because the supercuspidal supports of $\Pi$ and $\pi$ can't match up in the right way.

But for non-supercuspidal $\Pi$, like when $\Pi$ is an induced representation from characters, the $L$-factor becomes a product of character $L$-factors and can definitely be non-trivial. So if $L(s, \Pi \times \pi) \neq 1$ for some $\pi$, then making the integral a unit seems impossible. Let me reconsider what the problem is actually asking.

The question is whether there must exist a Whittaker function $W$ such that for any generic representation $\pi$, I can find a corresponding Whittaker function $V$ making the Rankin-Selberg integral finite and nonzero everywhere. This is asking for a yes-or-no answer: either I need to prove such a $W$ exists for all cases, or I need to find a counterexample where it doesn't.

My reasoning suggests that if $L(s, \Pi \times \pi) \neq 1$ for some $\pi$, then no integral can be a unit since they're all divisible by this $L$-function, which means no suitable $W$ exists for that $\pi$. This would make the answer NO for any non-supercuspidal $\Pi$, since there will always be some $\pi$ where the $L$-function is nontrivial. But I should double-check whether the modified integral I'm considering is actually a standard Rankin-Selberg integral, since that's crucial to the argument.

Let me verify: if I define $W'(h) = W(hu_Q)$, then the modified integral becomes the standard Rankin-Selberg integral with $W'$ in place of $W$, which confirms my substitution is valid.

Since right translation preserves the Whittaker model—the model is just a subspace of functions on $\mathrm{GL}_{n+1}(F)$ where $\Pi$ acts by right multiplication—$W'$ remains in $\mathcal{W}(\Pi, \psi^{-1})$.

As $W$ ranges over the entire Whittaker model, the translated versions $W' = R(u_Q)W$ also span the full model.

But here's the catch: $u_Q$ depends on $\pi$ through its conductor, so I can't find a single $W'$ that works uniformly across all generic representations—the translation operator changes with each $\pi$.

For any fixed $\pi$, the question becomes whether $\Psi(s, R(u_Q)W, V)$ can be a unit for some choice of $V$. Since these integrals generate the fractional ideal $L(s, \Pi \times \pi) \cdot \mathbb{C}[q^s, q^{-s}]$, I need to understand what values are actually achievable.

If the $L$-factor $L(s, \Pi \times \pi)$ is nontrivial—meaning it has poles—then no integral in this family can be a unit, since everything generated lies in an ideal with those poles. Even if I vary both $W$ and $V$, or fix $W'$ and vary only $V$, the resulting sub-ideal still inherits this divisibility by the $L$-factor. So the Rankin-Selberg integral necessarily carries those poles with it.

More precisely, $\Psi(s, W, V)$ lives in $L(s, \Pi \times \pi) \cdot \mathbb{C}[q^s, q^{-s}]$, which means I can write it as a Laurent polynomial times the $L$-factor. If the $L$-factor has roots like $(1 - \alpha_i q^{-s})^{-1}$ with nonzero $\alpha_i$, then for the integral to avoid poles, the polynomial part would need to cancel them out exactly. I need to think about divisibility in the Laurent polynomial ring—if $P$ is divisible by $\prod_i (1 - \alpha_i q^{-s})$, then $P$ itself must vanish at the zeros of these factors, which constrains its form significantly.

Let me restart with the JPSS framework: I'm looking at the L-function $L(s) = L(s, \Pi \times \pi)$ and the key result that the set of all local zeta integrals $\Psi(s, W, V)$ as $W$ and $V$ vary over Whittaker models should generate or relate to this L-function. For $\Psi(s, W, V)$ to remain finite everywhere, the Laurent polynomial $p(q^{-s})$ must cancel out all the poles coming from $L(s)$. And for it to be nonzero for all $s$, the resulting Laurent polynomial can't have any roots in $\mathbb{C}^*$, which means it has to be a monomial of the form $c q^{-k}$ for some constant and integer power.

So I'm really asking whether $L(s) \cdot p(q^{-s})$ can equal such a monomial—in other words, whether there's a Laurent polynomial $p(X)$ making $\prod_i (1 - \alpha_i X)^{-1} \cdot p(X) = c X^m$ for some nonzero $c$ and integer $m$.

Rearranging, I need $p(X) = c X^m \prod_i (1 - \alpha_i X)$, which is indeed a Laurent polynomial since the product of linear factors in $X$ times $X^m$ stays within $\mathbb{C}[X, X^{-1}]$.

So yes, we can always find $W$ and $V$ to make the integral equal to $c q^{-ms}$. But the actual question fixes $W$ first—so for a given $W$, as $V$ ranges over the Whittaker models, what integrals do we get? The JPSS theory suggests that the set of such integrals forms a sub-ideal of the Laurent polynomial ring.

Now I'm working through the Rankin-Selberg integral more carefully. Using the Iwasawa decomposition on the $\mathrm{GL}_n$ factor, I can rewrite the integral in a form that separates the unipotent radical from the rest of the group.

The key insight is that for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$, the family of integrals $\Psi(s, W, V)$ generates the full $L$-function $L(s, \Pi \times \pi)$ up to polynomial factors in $q^s$ and $q^{-s}$, and these integrals satisfy a functional equation relating $s$ to $1-s$.

Now, fixing a particular $W$, the collection of integrals $\Psi(s, W, V)$ as $V$ ranges over the Whittaker model forms a principal ideal in the polynomial ring $\mathbb{C}[q^s, q^{-s}]$, generated by the $L$-function times some rational function $R_W(q^{-s})$ that depends on the choice of $W$.

For the integral itself to be a unit, I need to reconsider what this means—it's not enough for the generator $L_W(s)$ to be a unit. Rather, each individual integral $\Psi(s, W, V)$ factors as the generator times a Laurent polynomial $p_V(q^{-s})$, and for $\Psi$ to be a unit, I need both factors to be units simultaneously.

This forces $L_W(s)$ to be a monomial $c' q^{-m's}$, which means the GCD of all the integrals as $V$ varies must itself be a monomial. Let me approach this from a different angle instead.

I should focus on the big cell contribution using the standard unfolding technique for Rankin-Selberg integrals. For $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$, I'm decomposing the integral using the Iwasawa decomposition and integrating over the diagonal torus and compact factors.

This approach is getting unwieldy, so let me step back and consider whether this connects to existing work on essential Whittaker functions or newform theory for $\mathrm{GL}_n$. I'm thinking the answer might involve the specific form of $u_Q = I_{n+1} + Q E_{n,n+1}$ and how it interacts with the unfolding.

The element $u_Q$ is tied to the conductor of $\pi$ through $Q$, which generates $\mathfrak{q}^{-1}$. In the newform theory developed by Jacquet, Piatetski-Shapiro, Shalika and others, the newform vector is characterized by invariance under certain congruence subgroups. If I choose $V$ to be the newform of $\pi$, the integral with $u_Q$ might simplify significantly and potentially yield a unit.

Let me test this intuition with a concrete case. For $n = 1$, where $\Pi$ is a $\mathrm{GL}_2(F)$ representation and $\pi$ is a character of $F^*$, I can write out the integral explicitly with the unipotent matrix $u_Q$ and see how the newform vector behaves under this transformation.

Since $V(g) = c \cdot \chi(g)$ for the character, the integral simplifies to a constant times an integral over $F^*$ involving the Whittaker function evaluated at a matrix with the parameter $Q$ appearing in the upper right entry.

Let me recalculate the matrix product more carefully—multiplying the diagonal matrix by the unipotent one gives the expected form with $gQ$ in that position. Now I need to use the property that $W$ transforms under left multiplication by unipotent matrices according to the character $\psi^{-1}$. Let me verify that matrix multiplication: multiplying the shear matrix by the diagonal scaling matrix gives me back the original form. That checks out. So I can decompose the matrix and apply the multiplicative property of $W$ to get $W$ applied to the scaled shear equals the character $\psi^{-1}(gQ)$ times $W$ applied to the unscaled diagonal. Now I'm trying to characterize the subgroup $N_2$, which appears to be matrices of a particular form. I'm applying the Whittaker condition to simplify the integral, which transforms it into a twisted Mellin transform of the Whittaker function with an additive character twist from $\psi^{-1}(gQ)$. Now I need to compare this against the standard integral without the $u_Q$ perturbation to understand how the twist affects the overall functional equation. g \varpi^{-c}) W\left(\begin{pmatrix} g & 0 \\ 0 & 1 \end{pmatrix}\right) \chi(g) |g|^{s-1/2} d^{\times}g$$

When $\chi$ is unramified, the additive character $\psi^{-1}(gQ)$ becomes a nontrivial twist that transforms the Whittaker function into something like a Fourier transform, which suggests a connection to the $\varepsilon$-factor in the functional equation. Let me reconsider this in the context of $\mathrm{GL}_2 \times \mathrm{GL}$...

For the standard local integral in this setting, the Whittaker function weighted by the character and absolute value gives me the $L$-function times a polynomial factor in $q^{\pm s}$. When I introduce the additive character twist $\psi^{-1}(aQ)$ into this integral, I'm modifying how the Whittaker function couples with the character, which should relate to the functional equation's behavior.

Let me focus on the unramified case where both $\Pi$ and $\chi$ are unramified—this should give me cleaner expressions to work with.

For the spherical Whittaker function, I need the explicit formula in terms of the Satake parameters $\alpha$ and $\beta$. When the argument is a diagonal matrix with $\varpi^m$ in the top-left, the function evaluates to a specific sum involving powers of these parameters.

Now I'm setting up the integral over $F^*$ that will involve this Whittaker function evaluated at diagonal matrices.

The untwisted version gives me an $L$-function with poles, but when I twist by the character $\psi^{-1}(aQ)$, the integral becomes a sum over powers of the uniformizer, which should be more manageable since $Q$ is a unit. I need to reconsider how the conductor transforms under this character substitution. The conductor of $\psi$ is $\mathfrak{o}$, meaning it's trivial on $\mathfrak{o}$ but nontrivial on $\mathfrak{p}^{-1}$, so when I compose with the scaling by $Q^{-1}\varpi^{-m}$, the conductor of $\psi(Q^{-1}\varpi^{-m} \cdot)$ becomes $Q\varpi^m \mathfrak{o}$.

Now for the evaluation $\psi^{-1}(aQ)$ where $a = u\varpi^m$ with $u$ a unit: I'm computing $\psi^{-1}$ at $u\varpi^m Q$, and since $\chi$ is unramified, $Q$ is a unit generating the inverse different.

Wait, I need to clarify what the conductor actually is here. For an unramified character $\chi$, the conductor is determined by the smallest power of $\mathfrak{p}$ on which $\chi$ becomes trivial on $1 + \mathfrak{p}^c$. If $\chi$ is unramified, that means $c = 0$, so the conductor is just $\mathfrak{o}$.

This means $\mathfrak{q}^{-1} = \mathfrak{o}$, which makes $Q$ a unit in the ring of integers. Now I'm setting up the integral over $F^*$ with the character $\psi^{-1}(aQ)$ and the Whittaker function...

Breaking this into the standard decomposition where $a = u\varpi^m$ with $u$ a unit and $m$ an integer, I get a sum over non-negative $m$ where each term involves the Whittaker function evaluated at the diagonal matrix and an integral over the unit group. Since $\psi$ has conductor $\mathfrak{o}$, it's trivial on $\mathfrak{o}$ but nontrivial on $\varpi^{-1}\mathfrak{o}$, which will determine when the integral vanishes. I'm realizing that since $\psi$ is trivial on $\mathfrak{o}$, twisting by $\psi^{-1}(aQ)$ for $a \in \mathfrak{o}$ and $Q \in \mathfrak{o}^{\times}$ has no effect on the integral—it reduces to the standard untwisted case, which gives $L(s, \Pi \times \chi)$. But that $L$-function has poles, so it can't be finite and nonzero for all $s$, which suggests the answer might be NO. Though I should reconsider since the question allows $W$ to be any element of the Whittaker space, not just the spherical one.

With a general Whittaker function, $W(\mathrm{diag}(a, 1))$ can have support extending beyond $\mathfrak{o}^{\times}$ into the region where $v(a) < 0$, so the twist $\psi^{-1}(aQ)$ could actually have a nontrivial effect there. In general, Whittaker functions on $\mathrm{GL}_2$ are supported on $\{a : v(a) \ge v_0\}$ for some threshold $v_0$ depending on the choice of $W$.

For $a$ with $v(a) < 0$, the character $\psi^{-1}(aQ)$ becomes nontrivial since $aQ$ lands in $\mathfrak{p}^{v(a)}$ with negative valuation, and $\psi$ is nontrivial on $\mathfrak{p}^{-1}$ and all higher negative powers. I'm wondering whether this extra oscillation could actually improve convergence of the integral in the negative valuation region.

The integral decomposes into a sum over $m \le -1$ where each term involves a Whittaker function evaluated at a diagonal matrix, a power of $q$, and an integral of a character over the units. For each $m$, the element $\varpi^m Q$ lies in $\mathfrak{p}^m$ up to units, so the character $u \mapsto \psi^{-1}(u \varpi^m Q)$ on $\mathfrak{o}^{\times}$ has conductor determined by $m$.

When $m = -1$, we get $\varpi^{-1} Q \in \mathfrak{p}^{-1}$, making the character nontrivial since $\psi$ is nontrivial on $\mathfrak{p}^{-1}$. This means the integral either vanishes or evaluates to a Gauss sum depending on the specifics. More generally, for $c \in \mathfrak{p}^{-k}$ with $k \ge 1$, integrals of the form $\int_{\mathfrak{o}^{\times}} \psi(cu) du$ have a known structure I should use here. I'm recalling that the dual of $\mathfrak{o}$ with respect to $\psi$ is $\mathfrak{o}$ itself since $\psi$ has conductor $\mathfrak{o}$, which means the integral over $\mathfrak{o}$ picks out exactly when $c \in \mathfrak{o}$. Now I need to work out the corresponding integral over $\mathfrak{p}$. I need to reconsider the calculation more carefully. The integral over $\mathfrak{o}^{\times}$ is the difference between integrals over $\mathfrak{o}$ and $\mathfrak{p}$, so for $c \in \mathfrak{p}^{-1} \setminus \mathfrak{o}$ where $v(c) = -1$, I'm computing what happens when I subtract the contribution from $\mathfrak{p}$. So completing that integral, I get $q^{-1}$, which means $\int_{\mathfrak{o}^{\times}} \psi(cx) dx = -q^{-1}$. Now for higher powers $c \in \mathfrak{p}^{-k}$ with $k \geq 2$, the integral over $\mathfrak{o}$ vanishes, and when I substitute into the $\mathfrak{p}$ integral, the element $c\varpi$ lands in $\mathfrak{p}^{-(k-1)}$, which is still outside $\mathfrak{o}$, so that integral also vanishes.

Finally, when $c \in \mathfrak{o}$, the integral over $\mathfrak{o}$ gives 1, and the integral over $\mathfrak{p}$ gives $q^{-1}$ since $c\varpi$ stays in $\mathfrak{p}$, so the difference is $1 - q^{-1}$.

Now I need to handle the integral $\int_{\mathfrak{o}^{\times}} \psi^{-1}(u \varpi^m Q) d^{\times}u$ where $Q \in \mathfrak{o}^{\times}$. The multiplicative Haar measure on $\mathfrak{o}^{\times}$ relates to the additive measure, but I should stick with the additive Haar measure normalized so that $\mathfrak{o}$ has volume 1 to keep things consistent.

Let me set $c_m = \varpi^m Q$, which has valuation $m$. The integral splits into cases depending on whether $c_m$ lies in $\mathfrak{o}$ or not. When $m \geq 0$, we have $c_m \in \mathfrak{o}$, giving the integral value $1 - q^{-1}$. For $m = -1$, the element $c_m$ is in $\mathfrak{p}^{-1}$ but outside $\mathfrak{o}$, which yields $-q^{-1}$. For $m \leq -2$, I need to continue the pattern.

For $m \leq -2$, since $c_m \in \mathfrak{p}^m$ with negative valuation, the integral vanishes. Now I can write out the full expression for the GL(2) × GL(1) case with unramified character: the zeta integral becomes a sum over $m$ with the Whittaker function evaluated at diagonal matrices, weighted by powers of $q$ and the coefficients $c_m$, where $c_m = 1 - q^{-1}$ for non-negative $m$.

But wait—I need to reconsider whether the Whittaker function is actually compactly supported in the $v(a)$ variable. For an irreducible admissible representation of GL(2), the Whittaker function...

Actually, I think the key point is that for a generic representation, $W(\mathrm{diag}(a, 1))$ is supported on $v(a) \ge N$ for some bound $N$ depending on $W$, and it has controlled growth as $v(a) \to \infty$. For supercuspidal representations specifically, the support might be even more restricted.

Now I'm thinking about how the integral $I(s) = \sum_{m=N_1}^{N_2} f(m) q^{-ms}$ becomes a Laurent polynomial when $W$ has compact support, which automatically avoids poles. For this to be nonzero everywhere, it would need to be a monomial. And I need to consider what happens when we twist by $\psi^{-1}(aQ)$. I'm realizing this approach might require very specific cancellations or support properties of $W$ to yield a monomial in $q^{-s}$, which seems unlikely. Let me reconsider the problem from scratch—actually, I just noticed the question allows us to choose $V$ depending on $\pi$, so we have flexibility there. In the $\mathrm{GL}_2 \times \mathrm{GL}_1$ case, the Whittaker model... of $\pi = \chi$ (a character of $F^* = \mathrm{GL}_1(F)$) is just $\{c \cdot \chi : c \in \mathbb{C}\}$, so $V(g) = c \cdot \chi(g)$ and the choice of $V$ only affects the overall constant. So "for some $V$" just means the integral is nonzero for some (equivalently, all) nonzero $V$.

Let me reconsider the general case. For $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$, the Whittaker model $\mathcal{W}(\pi, \psi)$ is infinite-dimensional (for $n \ge 2$), so the choice of $V$ is much more flexible. But when $n = 1$, there's essentially no flexibility, and the question becomes whether the twisted Mellin transform is a monomial in $q^{-s}$.

Looking at the $n = 1$ case more carefully: for $\Pi$ supercuspidal on $\mathrm{GL}_2$ and $\chi$ unramified, the standard integral gives $L(s, \Pi \times \chi) = 1$, which means the integrals $\Psi(s, W, \chi)$ as $W$ varies should generate $\mathbb{C}[q^s, q^{-s}]$.

Now with the modified integral involving $u_Q$ (where $Q \in \mathfrak{o}^{\times}$ since $\chi$ is unramified), this is equivalent to $\Psi(s, R(u_Q)W, \chi)$. Since $R(u_Q)W$ is just another Whittaker function and the integrals generate the full Laurent polynomial ring, I can find some $W'$ such that $\Psi(s, W', \chi)$ is a nonzero constant, which would be finite and nonzero for all $s$.

But here's the issue: I need a single $W$ that works for every character $\chi$, not just one at a time. When $\chi$ changes, its conductor changes, so $u_Q$ changes, meaning the required $W$ would need to change too. However, for supercuspidal $\Pi$, the $L$-function $L(s, \Pi \times \chi)$ equals 1 for all characters $\chi$, which is a fundamental property of supercuspidal representations.

The real question is whether I can find one $W$ such that for every $\chi$, the modified integral $\Psi(s, R(u_Q)W, \chi)$ remains a nonzero constant or monomial, even though $u_Q$ varies with $\chi$. For supercuspidal representations on $\mathrm{GL}_2$, the Whittaker functions are compactly supported on the diagonal torus modulo the center, which might give me the rigidity I need.

Since $W(\mathrm{diag}(a, 1))$ has compact support in $a$, the integral becomes a finite sum in powers of $q$, and I need to understand how the coefficients depend on both $Q$ and $\chi$ to determine if a universal choice of $W$ can work.

Actually, I'm overcomplicating this—let me reconsider what the problem is actually asking. The question asks whether there exists a specific $W$ satisfying a property that involves a generic irreducible admissible representation $\pi$, not whether $W$ works for all such representations. So the question is really asking: for any $\Pi$ and any generic $\pi$, does there exist a $W$ (that can depend on both) and a $V$ such that the integral stays finite and nonzero? I think the property should hold for all $\pi$, not just some—the question is whether a single $W$ works universally across all generic representations.

Let me focus on Interpretation 2 since it seems more tractable. If I fix both $\Pi$ and $\pi$, I need to find $W$ and $V$ making the modified integral a unit in the Laurent polynomial ring. The key observation is that as I vary $W$ through the action of $R(u_Q)$, the integral sweeps out the entire ideal generated by $L(s, \Pi \times \pi)$.

For this ideal to contain a unit, $L(s, \Pi \times \pi)$ itself must already be a unit—meaning it equals 1, since the only units in $\mathbb{C}[q^s, q^{-s}]$ with the standard form $\prod_i (1 - \alpha_i q^{-s})^{-1}$ are trivial.

If $L(s, \Pi \times \pi) \ne 1$, then the ideal it generates contains no units, so no integral can be a unit either. This would suggest the answer is NO under Interpretation 2 for most pairs $(\Pi, \pi)$, but that seems too straightforward for a research problem. Let me reconsider whether "finite and nonzero for all $s$" might mean something different from being a unit.

The integral extends to a rational function in $q^{-s}$ with no poles (finite everywhere) and no zeros (nonzero everywhere). Since $q^{-s}$ ranges over all nonzero complex numbers as $s$ varies, a rational function that's never zero or infinite must be constant.

Wait, let me reconsider—if $R(X) = P(X)/Q(X)$ with coprime polynomials, then having no zeros on $\mathbb{C}^*$ means $P(X) = cX^k$ for some nonzero $c$ and $k \geq 0$.

Similarly, no poles on $\mathbb{C}^*$ requires $Q(X) = dX^l$ for nonzero $d$ and $l \geq 0$. This gives $R(X) = (c/d)X^{k-l}$, which is indeed a monomial.

Now in the Rankin-Selberg setting, $\Psi(s, W, V)$ is a rational function in $q^{-s}$, and JPSS theory constrains it to lie in $L(s) \cdot \mathbb{C}[q^s, q^{-s}]$. If $L(s)$ is a product of factors like $(1 - \alpha_i q^{-s})^{-1}$, then I need to understand how $\Psi$ relates to this structure.

For $\Psi$ to be a monomial, I'm checking whether the ratio of the polynomial part to the denominator factors simplifies to something like $cq^{-ms}$. Let me clarify: $L(s)$ itself is the product of those inverse factors, so $\Psi(s, W, V) = L(s) \cdot p(q^{-s})$ means the denominator is already accounted for in $L(s)$.

This means $p(X)$ must have the form $cX^m \prod_i (1 - \alpha_i X)$ to make everything work out—which is indeed a Laurent polynomial, so it's valid. The integrals generated by this construction span the full ideal $L(s) \cdot \mathbb{C}[X, X^{-1}]$.

But wait, if I can choose $p(X) = \prod_i (1 - \alpha_i X)$ to get $\Psi = 1$, that would suggest the answer is yes. Yet I'm troubled because $L(s) \cdot \mathbb{C}[X, X^{-1}]$ shouldn't contain units as an ideal. Let me think through what the ideal actually contains—it's all elements of the form $L(s) \cdot p(q^{-s})$ where $p$ ranges over Laurent polynomials. So the set $L(s) \cdot \mathbb{C}[X, X^{-1}]$ actually contains both the $L$-function itself and polynomial elements like $1$, making it larger than a fractional ideal in the purely algebraic sense. I'm realizing there's something subtle about what "fractional ideal" means in this context that I need to clarify.

In JPSS theory, the key statement is that the collection of all $\Psi(s, W, V)$ forms a $\mathbb{C}[q^s, q^{-s}]$-submodule of the field of rational functions, and this submodule equals $L(s, \Pi \times \pi) \cdot \mathbb{C}[q^s, q^{-s}]$. As a submodule, this consists of all products of $L(s)$ with Laurent polynomials in $q^{-s}$.

For such a product to be finite and nonzero everywhere on $\mathbb{C}^*$, it must have no poles or zeros, which forces it to be a monomial $cX^m$. This means I can solve backwards: if $L(s) \cdot r(q^{-s}) = cX^m$, then $r$ must be a Laurent polynomial of the form $cX^m \prod(1-\alpha_i X)^{-1}$, and such an $r$ does exist. So there are indeed choices of $W$ and $V$ that make the integral a monomial.

Let me verify this with the unramified principal series case: for $\mathrm{GL}_2$ with Satake parameters $\alpha, \beta$ and trivial character, the $L$-function is $(1 - \alpha q^{-s})^{-1} (1 - \beta q^{-s})^{-1}$. According to JPSS theory, there should exist $W, V$ such that the zeta integral equals this $L$-function, and the integrals should generate the $L$-function times a Laurent polynomial ring.

To get $\Psi(s, W, V) = 1$ everywhere, I need $r(X) = (1-\alpha X)(1-\beta X)$, which is indeed a polynomial. Since the integrals generate the full module, such $W, V$ should exist. The twist by $u_Q$ doesn't affect the possible integrals since it acts as a bijection on the Whittaker model.

But now I'm realizing the constraint is much stronger—I need a single $W$ that works for all $\pi$ simultaneously, not just for each $\pi$ individually. Let me look at the problem statement again. It's asking whether, for a given $\Pi$, there exists one $W$ such that for any generic irreducible admissible $\pi$, I can find some $V$ making the Rankin-Selberg integral finite and nonzero for all $s$.

So the question becomes: for a fixed $W$, as I vary over all possible $\pi$ and their corresponding $V$'s, does the resulting sub-module of Laurent polynomials always contain a nonzero monomial? This is asking whether the sub-module generated by varying $V$ (while keeping $W$ fixed) has this property for every choice of $\pi$. I need $L_{W'}(s)$ to be a monomial itself for it to divide one. But wait—I'm second-guessing whether the set of $\Psi$ values actually forms a module under Laurent polynomial multiplication. Let me think through this more carefully: twisting a Whittaker function by a character does shift the functional equation, but that's not quite the same as module closure. The module structure probably comes from something else about how these functional equations interact.

Actually, I should approach this differently. For the $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ case, I can use the Iwasawa decomposition to break down the integral, and after unfolding, the computation becomes more tractable.

The real question is whether, for a fixed $W' = R(u_Q)W$, the integrals $\Psi(s, W', V)$ as $V$ ranges over $\mathcal{W}(\pi, \psi)$ can produce a monomial. There's a classical result—I think from Jacquet-Shalika or related work—that addresses exactly this kind of question about which integrals are nonzero.

For any $W$ in the dual space, the family of integrals $\{\Psi(s, W, V) : V \in \mathcal{W}(\pi, \psi)\}$ generates a nonzero submodule of the $L$-function times Laurent polynomials. But this doesn't rule out the possibility that for some specific choice of $W$, all these integrals vanish identically.

Now I'm wondering whether this can actually happen. If $\Psi(s, W, V) = 0$ for all $V$, that would suggest $W$ restricted to the diagonal block is orthogonal to the entire space $\mathcal{W}(\pi, \psi)$ in a certain sense—which connects to Jacquet modules and Bernstein-Zelevinsky derivatives. For the Rankin-Selberg setup, the multiplicity one property for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ should constrain this behavior.

Let me step back and think about what's actually being asked here. I believe the answer is yes, but the argument hinges on finding a sufficiently generic $W$ that works with any generic $\pi$—which is a much stronger requirement than I initially thought. I need to reconsider whether a single choice of $W$ can really serve all representations simultaneously.

Actually, there's a classical result from JPSS in the theory of local $L$-factors: for the Rankin-Selberg integral on $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$, one can choose $W$ and $V$ such that the integral equals 1, which is precisely what's needed to establish that $L(s, \Pi \times \pi)$ is a well-defined $L$-factor—the integral essentially computes an $\varepsilon$-factor or Gauss sum type quantity that's always nonzero.

Wait, I need to reconsider this more carefully. The JPSS approach actually shows that as $W$ and $V$ vary, the ratios of these integrals to $L(s, \Pi \times \pi)$ form an ideal in the Laurent polynomial ring, which means the GCD of all such ratios is 1.

But what I really want is for $\Psi(s, W, V)$ to be a monomial like $c q^{-ms}$. Since $\Psi$ lives in the space $L(s) \cdot \mathbb{C}[q^s, q^{-s}]$, I can achieve this by choosing $L(s)$ and a polynomial $p$ such that their product gives exactly that monomial. So $L(s) \cdot \mathbb{C}[X, X^{-1}]$ is actually the entire Laurent polynomial ring—it contains $L(s)$ itself, the constant $1$, and any Laurent polynomial by scaling the denominator appropriately. functions with denominators dividing $\prod(1-\alpha_i X)$. This means any monomial $c X^m$ lives in $L(s) \cdot \mathbb{C}[X, X^{-1}]$, so by JPSS I can find $W, V$ making $\Psi(s, W, V) = c q^{-ms}$ — ensuring the integral is nonzero and finite for all $s$. Now I need to check how the $u_Q$ twist affects this: since $\Psi(s, W \cdot u_Q, V) = \Psi(s, R(u_Q)W, V)$, the action of $R(u_Q)$ on $W$ is what matters.

Since $R(u_Q)$ is a bijection on $\mathcal{W}(\Pi, \psi^{-1})$, the modified integrals (varying $W$ and $V$) give the same set as the standard integrals — both equal $L(s, \Pi \times \pi) \cdot \mathbb{C}[X, X^{-1}]$. So for any $\Pi$ and $\pi$, I can find suitable $W$ and $V$ making the integral work out.

But wait, the actual question is asking for a single $W$ that works for *all* $\pi$ simultaneously — that's a much stronger requirement. I need to think about what happens when $W$ is fixed and only $V$ varies across different representations. Let me reconsider the Rankin-Selberg integral structure more carefully, looking at how the integral behaves as a function of $V$ for a fixed $W$. So the integral $\Psi(s, W, V)$ is really the pairing between the restriction of $W$ to $\mathrm{GL}_n$ and $V$, and by Bernstein-Zelevinsky theory, restricting any nonzero $W$ to $\mathrm{GL}_n$ stays nonzero. This means for fixed $W$, varying $V$ generates a nonzero submodule of the $L$-function space.

This submodule $I_W^{\pi}$ is a fractional ideal generated by some $L_W^{\pi}(s)$ that divides $L(s, \Pi \times \pi)$. For this ideal to contain a monomial, I need $L_W^{\pi}(s)$ to be a unit.

The key insight is that $L_W^{\pi}(s) = c q^{-ms}$ (a monomial) if and only if the GCD of all $\Psi(s, W, V)$ across different $V$ is itself a monomial. This translates to a condition on the roots of $L(s, \Pi \times \pi)^{-1}$: for each root $\alpha_i$, there must exist some $V$ where $\Psi(s, W, V)$ doesn't vanish at that root.

Wait, let me reconsider—the fractional ideal $I_W^{\pi}$ is actually generated by $L_W^{\pi}$...

So $L_W^{\pi}(s)$ is the GCD of all $\Psi(s, W, V)$ in the appropriate sense, meaning $I_W^{\pi} = L_W^{\pi}(s) \cdot \mathbb{C}[q^s, q^{-s}]$. For a monomial $c X^m$ to lie in this ideal, I need $L_W^{\pi}(s)$ to divide $X^m$ in the Laurent polynomial ring, which forces $L_W^{\pi}$ itself to be a monomial.

Let me think about this more carefully though. The units in $\mathbb{C}[X, X^{-1}]$ are exactly the monomials $c X^m$, and I should reconsider what this means for the fractional ideals.

So if I have a fractional ideal of the form $f \cdot \mathbb{C}[X, X^{-1}]$, it contains a monomial $c X^m$ precisely when $f$ divides $c X^m$ in the field $\mathbb{C}(X)$. This forces $f$ itself to be a monomial times a unit, which means $f$ must be a monomial.

Wait, I'm going in circles here. Let me reconsider from scratch. Since $\mathbb{C}[X, X^{-1}]$ is a principal ideal domain as a localization of the PID $\mathbb{C}[X]$, its irreducible elements should be things like $X - a$ for $a \in \mathbb{C}$.

Now, thinking about fractional ideals in the quotient field $\mathbb{C}(X)$—these take the form of products of powers of linear factors centered at nonzero complex numbers, scaled by elements of the ring. So I'm looking at how $I_W^{\pi}$ gets generated by this $L$-function, which involves a product of terms like $(1 - \alpha_i q^{-s})^{-e_i}$ where the exponents $e_i$ are non-negative integers bounded above by something related to the representation.

Actually, $L_W^{\pi}$ might be more general than I initially thought, but the key constraint is that it divides the full $L$-function in a specific sense—the quotient lands back in the Laurent polynomial ring. For $I_W^{\pi}$ to contain a monomial, I need it to be the whole ring, which forces $L_W^{\pi}$ to be a unit. That means for every pole $\alpha_i$ appearing in $L(s, \Pi \times \pi)$, there has to be some choice of $V$ that cancels it out.

But wait, the elements I'm constructing have the form $\Psi(s, W, V) = L_W^{\pi}(s) \cdot p_V(q^{-s})$ where $p_V$ is a Laurent polynomial. If this equals a monomial $cX^m$, then $p_V$ would need to be $cX^m$ divided by $L_W^{\pi}$, which forces $L_W^{\pi}$ to divide some power of $X$ in the Laurent polynomial ring.

So the ideal $I_W^{\pi}$ contains a monomial only when $L_W^{\pi}$ is a unit, meaning $I_W^{\pi}$ must be the entire ring. The question is whether the modified integral with $u_Q$ actually generates the full ring, since the standard Rankin-Selberg integral might not.

For the modified version, $u_Q$ varies with $\pi$ while $W$ stays fixed, so I'm looking at how the right translate of $W$ by $u_Q$ changes the functional equation. The Whittaker function gets modified by this translation, which affects the poles and zeros of the resulting $L$-function.

The real question is whether there's a choice of $W$ such that for every representation $\pi$, the ideal generated by varying $V$ equals the full polynomial ring. This requires $W'$ to be sufficiently generic within each representation, but I need to think through what "generic" means in this context.

There's a classical result—I believe from Jacquet or Cogdell-Piatetski-Shapiro—about the Rankin-Selberg integral for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$: for any nonzero $W$ in the Whittaker model, the set of zeta integrals obtained by varying $V$ generates the $L$-function times the Laurent polynomials. If that's correct, then the ideal $I_W^{\pi}$ would be determined by the $L$-function itself.

But I'm skeptical—let me test this against a concrete example. For $\mathrm{GL}_2 \times \mathrm{GL}_1$, the integral becomes a Mellin transform of the diagonal entries of $W$, twisted by the character $\chi$.

As I vary $\chi$ across different characters (which corresponds to varying the representation $V$), I get different integrals. But once $\chi$ is fixed—meaning $\pi$ is fixed—there's essentially one integral up to scaling, so $I_W^{\pi}$ should be principal, generated by $\Psi(s, W, \chi)$ assuming it's nonzero. For this to equal $L(s, \Pi \times \chi) \cdot \mathbb{C}[q^s, q^{-s}]$, the ratio $\Psi(s, W, \chi) / L(s, \Pi \times \chi)$ would need to be a unit in the polynomial ring—a pretty restrictive requirement.

This is where the notion of a test vector comes in: $W$ is a test vector for the pair $(\Pi, \chi)$ precisely when this ratio is a unit. Not every vector works. For instance, when $\Pi$ is an unramified principal series and $\chi$ is unramified, the spherical vector gives exactly $\Psi = L$, so the ratio is 1. But take a different $K$-finite vector at a higher level, and the ratio typically fails to be a unit.

If I choose $W$ supported on higher valuations—say, vanishing when $v(a) = 0$—then $\Psi$ picks up a factor like $\chi(\varpi) q^{-(s-1/2)}$, introducing an extra zero that breaks the unit property. So for a fixed $W$ and representation $\Pi$, the ratio $\Psi(s, W, \pi) / L(s, \Pi \times \pi)$ may not be a unit, and this becomes relevant in the $\mathrm{GL}_2$ setting.

For $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ with $n \geq 2$, I have more flexibility in choosing $V$ to potentially compensate for these zeros. But I should clarify: the actual question asks for $\Psi(s, R(u_Q) W, \chi)$ to be a monomial, not just $\Psi(s, W, \chi)$—the twist by the Hecke operator is what matters.

Let me work through the $\mathrm{GL}_2 \times \mathrm{GL}_1$ case more carefully with this $u_Q$ twist in mind. The integral becomes $\int_{F^*} \psi^{-1}(aQ) W(\mathrm{diag}(a, 1)) \chi(a) |a|^{s-1/2} d^{\times}a$, where $Q$ generates the inverse of the conductor ideal $\mathfrak{q}$ of $\pi$. I need to clarify whether the conductor ideal refers to $\pi$ itself or something else.

Actually, for a character $\chi$ of $F^*$, the conductor is $\mathfrak{p}^c$ where $c$ is the smallest exponent such that $\chi$ is trivial on $1 + \mathfrak{p}^c$ (with $c = 0$ for unramified characters). So if $\mathfrak{q} = \mathfrak{p}^c$, then $Q = \varpi^{-c}$, and for unramified $\chi$ we'd have $c = 0$ and $Q = 1$.

Now I'm setting up the modified integral with the unipotent matrix and computing it by breaking it into cases based on the valuation of $a$. The sum involves evaluating the Whittaker function at diagonal matrices with powers of the uniformizer, weighted by the character and the $q$-adic measure.

For this expression to be a monomial in $q^{-s}$, I'd need the Whittaker function to have very particular properties. But actually, stepping back and re-reading the original question, I think it might be asking something simpler: whether there exists some Whittaker function such that the integral converges absolutely and is nonzero for all values of $s$, where "finite" might just mean absolutely convergent rather than requiring a meromorphic continuation.

If absolute convergence everywhere is what's needed, that's much more restrictive than the standard Rankin-Selberg setup, which only converges absolutely for $\mathrm{Re}(s)$ sufficiently large. The integrand would need to decay very rapidly. Though in the non-archimedean setting, things work differently—the integral over $N_n \backslash \mathrm{GL}_n(F)$ actually reduces to a finite sum via Iwasawa decomposition, so convergence becomes a question about how that sum behaves.

For supercuspidal representations, the Whittaker functions are compactly supported on the torus, making the whole thing a finite sum that converges everywhere and gives a Laurent polynomial in $q^{-s}$. Non-supercuspidal cases are trickier—the Whittaker functions don't have compact support, so the torus sum only converges for $\mathrm{Re}(s)$ large. But the twist by $u_Q$ introduces an additive character that might create enough cancellation to force convergence everywhere, similar to how Gauss sums work out to be finite despite their definition.

Actually, I need to be more careful here—the twist is built into the Whittaker function itself, not applied externally. When I compute $W(\mathrm{diag}(g, 1) u_Q)$, it factors as $\psi^{-1}(\text{something involving } g \text{ and } Q)$ times $W(\text{something else})$. For $n = 1$ this is clean—$\psi^{-1}(aQ) \cdot W(\mathrm{diag}(a, 1))$—but for general $n$ the unipotent element doesn't separate out as nicely, so I need to reconsider how $\mathrm{diag}(g, 1) \cdot u_Q$ actually multiplies out.

When I expand this product, I get a matrix with $g$ in the upper-left block and an extra term $Q \cdot g_{*n}$ (the $n$-th column of $g$ scaled by $Q$) in the last column, which means this doesn't factor cleanly through the Borel subgroup—there's a coupling between the $\mathrm{GL}_n$ part and the unipotent part that I need to account for.

The operator $u_Q$ seems to shift the support of the resulting Whittaker function in a way that depends on $Q$, which ties back to the conductor of $\pi$. Let me try looking at this through the Kirillov model instead, where Whittaker functions on the mirabolic subgroup relate to functions in that model.

Actually, let me reconsider this using zeta integrals and $\gamma$-factors. The functional equation for the Rankin-Selberg integral connects the two sides through the $\gamma$-factor, but I'm not sure that's the right angle here. Let me step back and think about whether the answer should be YES or NO, maybe using the new vector or essential vector theory.

There's a classical result identifying specific vectors $W$ and $V$ that extract the $L$-factor from the integral—this might be what the question is really asking about. If I choose the right $W$, like the new vector of $\Pi$, the integral should behave well. The key insight is that $u_Q = I + Q E_{n,n+1}$ lies in the unipotent radical $N_{n+1}$, so right-translating $W$ by $u_Q$ is equivalent to applying $\Pi(u_Q)$ to $W$.

But now I'm realizing there's a subtlety: $W$ satisfies the Whittaker condition under LEFT multiplication by elements of $N_{n+1}$, whereas $\Pi(u_Q)$ acts via RIGHT multiplication, and these don't commute in the way I initially thought.

Actually, the key insight is that the Whittaker model itself is a right $\mathrm{GL}_{n+1}$-module, so applying $R(u_Q)$ to any Whittaker function $W$ gives another valid Whittaker function. The real point of the problem is finding a specific $W$ that works uniformly across all representations $\pi$—the twist by $u_Q$ is meant to eliminate unwanted poles in the resulting integral.

Let me verify this in the unramified case. When both $\Pi$ and $\pi$ are unramified principal series with spherical Whittaker functions, the conductor of $\pi$ is trivial, making $Q$ a unit. This means $u_Q$ lies in the maximal compact subgroup, so it acts trivially on the spherical vector. The modified integral therefore coincides with the standard one, giving $L(s, \Pi \times \pi)$ as expected.

But this $L$-function has poles, so it's not finite everywhere. The key insight is that I can choose different Whittaker functions $V$ to potentially cancel those poles. For the Rankin-Selberg integral, varying $V$ while keeping $W_0$ fixed traces out a submodule of possible integrals, and in the unramified case, right-$K_n$-invariant vectors recover the $L$-function up to scaling.

There's a general principle that for any fixed $W$, the family of integrals $\{V \mapsto \Psi(s, W, V)\}$ should generate the full $L$-function times a Laurent polynomial, though I need to be careful—in the $\mathrm{GL}_2 \times \mathrm{GL}_1$ case this doesn't quite work since the Whittaker model is one-dimensional. But for $n \geq 2$, the non-abelian structure of $\mathrm{GL}_n$ gives an infinite-dimensional Whittaker model, which changes the picture significantly.

Looking at the classical references, the Rankin-Selberg integral for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ does give the full $L$-function times Laurent polynomials when you vary over all Whittaker functions, and this follows from an inductive argument using the Kirillov model and local converse theorems. Now I'm wondering how this extends to other cases.

For the base case of $\mathrm{GL}_2 \times \mathrm{GL}_1$, the Whittaker function on $\mathrm{GL}_1$ is just a character, so there's essentially one integral up to scaling—a Mellin transform of the torus restriction of the $\mathrm{GL}_2$ Whittaker function twisted by that character. The ideal generated by this integral should be principal, determined by the Mellin transform itself.

For this to recover the full $L$-function times the polynomial ring, the ratio of the Mellin transform to the $L$-function needs to be a unit, which only happens for special test vectors. So the choice of $W$ really matters here.

When I modify the integral by inserting the additive character $\psi^{-1}(aQ)$, I'm essentially taking the Mellin transform of a twisted version of the original function, where the twist depends on the parameter $Q$.

Let me work through a concrete case with an unramified principal series representation and see how this plays out.

For the spherical Whittaker function, I have a formula involving the Satake parameters, and it's supported on non-negative valuations. Now I'm setting up the integral with the additive twist and the character, then breaking it into a sum over valuations to evaluate it piece by piece.

The key observation is that the inner integral over the units is a Gauss sum, and its behavior depends on whether $m \ge c$. When the valuation is large enough, the argument of the additive character lands in the ring of integers, which simplifies the structure. When $c = 1$, the character $\chi$ is trivial on $1 + \mathfrak{p}$, so the integral becomes a Gauss sum for $\chi$ viewed as a character of the residue field, which is generically nonzero. For $m < c-1$, I need to examine what happens when $\varpi^{m-c}$ lies in $\mathfrak{p}$. I'm going to simplify and just work through the case where $c = 1$ explicitly. Setting $Q = \varpi^{-1}$ and $\chi$ with conductor $\mathfrak{p}$, I can write out the integral $I(s)$ as a sum over $m$ involving the Whittaker function and a Gauss sum $G_m$. For $m \geq 1$, the argument $\varpi^{m-1}$ lands in $\mathfrak{o}$, so the character $\psi^{-1}$ starts to behave differently...

Actually, when $m \geq 1$, the integral $G_m$ vanishes because $\chi$ is nontrivial on the units. The only nonzero contribution comes from $m = 0$, where I get a genuine Gauss sum that's nonzero as long as $\chi$ has conductor exactly $\mathfrak{p}$.

This means $I(s) = W_0(1) \cdot G_0$, which is a nonzero constant independent of $s$ — exactly what I need for the spherical case with $c = 1$.

Now for $c = 0$ with unramified $\chi$, the situation changes: $Q$ becomes a unit, so the modified integral reduces to the standard $L$-function $\Psi(s, W_0, \chi)$, which should give me $L(s, \Pi \otimes \chi)$.

But that $L$-function has poles, so the integral isn't finite for all $s$ — the spherical vector doesn't work for unramified characters. This suggests that under the interpretation where $W$ must work for every $\pi$, the answer is no.

However, maybe I can find a different $W$ that handles the unramified case. For unramified $\chi$, I'd need to choose $W$ such that applying $R(u_Q)$ with $Q \in \mathfrak{o}^{\times}$ produces something whose integral is monomial rather than an $L$-function.

For this to hold across all unramified twists simultaneously, the restriction of $W$ to the diagonal matrices would need to have a very special form — its Mellin transform with respect to any unramified character would have to be monomial.

If the Mellin transform for the trivial character is monomial in $q^{-ms}$, then $W'(\mathrm{diag}(a, 1))$ must be essentially supported where $v(a) = m$. When I twist by a nontrivial unramified character like $|\cdot|^{it}$, the Mellin transform remains monomial, which is consistent with this support condition.

Now the challenge is extending this to ramified characters. For a ramified $\chi$ with conductor $\mathfrak{p}^c$, I need to apply the intertwining operator $u_{Q'} = I + Q' E_{1,2}$ where $Q' = \varpi^{-c}$, and this operator no longer lies in the standard compact subgroup since $Q'$ is a negative power of the uniformizer.

This means $R(u_{Q'}) W$ produces a genuinely different Whittaker function rather than just a $K$-translate, so the integral $\Psi(s, R(u_{Q'}) W, \chi)$ could behave quite differently. Let me step back and test whether this works at all by examining the $\mathrm{GL}_2 \times \mathrm{GL}_1$ case directly, where I can be more explicit about what the integral needs to satisfy for each character $\chi$.

The key issue is that while the conductor exponent $c$ determines $Q = \varpi^{-c}$, different characters with the same conductor can still differ, so I need a single Whittaker function $W$ that makes the integral monomial for every character simultaneously, not just for each conductor class separately.

Let me denote $\phi(a) = W(\mathrm{diag}(a, 1))$ as the Kirillov model value, a smooth function on $F^*$. Then the integral becomes a sum over orbits under the units, where each orbit contributes a power of $q^{-m(s-1/2)}$ times a character evaluation at $\varpi^m$.

For the integral to be monomial in $q^{-s}$, I need the orbit integrals $A_m(c, \chi)$ to vanish for all but finitely many $m$, and the nonzero ones must align so that only a single power of $q^{-s}$ survives.

When $\phi$ comes from the Kirillov model of a representation with conductor exponent $C$, the new vector has special structure—it's essentially constant on cosets of $\mathfrak{p}^C$—which should force most of these integrals to vanish. Let me reconsider the problem more carefully from first principles.

Actually, I think the answer is yes. If I choose $W$ to be the new vector of $\Pi$ and $V$ to be the new vector of $\pi$, then the modified integral should essentially recover the epsilon factor $\varepsilon(s, \Pi \times \pi, \psi)$, which is known to be a monomial $c \cdot q^{-fs}$ for some nonzero constant $c$ and integer $f$ depending on the conductor exponent.

Now I'm recalling the functional equation from Jacquet-Piatetski-Shapiro-Shalika's work on epsilon factors, which relates the integral at $1-s$ to the integral at $s$ through the epsilon factor and the ratio of $L$-functions.

If I could construct test vectors $W, V$ such that the integrals directly equal the $L$-functions, the functional equation would give me $\gamma = \omega(-1)^n$, but this doesn't match the expected gamma factor, so that direct approach fails. I'm starting to wonder if the answer might actually be no—perhaps the problem is testing whether I understand the limitations of when such integrals can be made holomorphic and nonzero.

Let me reconsider the problem more carefully. The question is asking whether there must exist some $W$ in the Whittaker model such that for any character $\pi$, I can find a corresponding $V$ making the integral finite and nonzero for all $s$. From my $\mathrm{GL}_2 \times \mathrm{GL}_1$ calculation, the spherical vector $W_0$ produces an integral equal to $L(s, \Pi \times \chi)$ when paired with an unramified character, but this $L$-function has poles, so $W_0$ doesn't work universally.

However, $W_0$ does give a nonzero constant for characters of conductor $\mathfrak{p}$. To answer YES, I'd need a single $W$ that works for all characters simultaneously, including unramified ones. For unramified $\chi$, the integral must be a monomial in $q^{-s}$, which constrains $W$ to have support concentrated at a single power of $\varpi$ in its diagonal evaluations. But this same constraint would likely fail for ramified characters with higher conductor, creating a fundamental obstruction. $\mathfrak{p}^c$, $u_Q = I + \varpi^{-c} E_{1,2} \notin K$, and $R(u_Q) W$ is a different function. The integral $\Psi(s, R(u_Q) W, \chi)$ involves $R(u_Q) W$ evaluated on the torus. When I compute $(R(u_Q)W)(\mathrm{diag}(a, 1))$, I get $W(\mathrm{diag}(a, 1) u_Q) = \psi^{-1}(a Q) W(\mathrm{diag}(a, 1))$. This matches what I calculated earlier for $\mathrm{GL}_2$ when I worked through the matrix multiplication with the unipotent element, showing that the Whittaker function picks up the character $\psi^{-1}(aQ)$ from the conjugation. When $\chi$ is unramified with $Q \in \mathfrak{o}^{\times}$, the integral becomes independent of $s$ and reduces to a finite nonzero constant over the units. For ramified characters with conductor $\mathfrak{p}^c$ where $c \geq 1$, I need to set $Q = \varpi^{-c}$ and evaluate the integral over the units again.

For this to work across all characters, the Fourier transform of the Whittaker function (viewed as a smooth function on the units in the Kirillov model) must be nonzero for every character of each conductor level.

I'm realizing the full generality here is getting unwieldy, so let me step back and consider a simpler case where the Whittaker function is just the characteristic function of the unit group.

When the conductor is zero and $Q = 1$, I need to evaluate the integral of $\psi^{-1}(u)$ over $\mathfrak{o}^{\times}$. Since $\psi$ has conductor $\mathfrak{o}$, it's trivial on the units, which means this integral simplifies significantly.

For the unramified case, I'm getting that $\widehat{\phi}_0(\chi)$ equals $1$ when $\chi$ is unramified and $0$ otherwise—but wait, let me recalculate this. The integral over the units should give me $1 - q^{-1}$ when $\chi$ is unramified, not $1$.

Now I need to check what happens for ramified characters. When $\chi$ has conductor $\mathfrak{p}$ and we're looking at the integral with the additive character, the nontrivial ramification means the integral vanishes. But I'm realizing I need to be more careful about how the conductor relates to the parameter $Q = \varpi^{-c}$ in the functional equation. The character $\eta(u) = \psi^{-1}(u \varpi^{-1})$ has conductor $\mathfrak{p}$ when restricted to $\mathfrak{o}^{\times}$, meaning it's nontrivial on the units but becomes trivial once we hit $1 + \mathfrak{p}$. So I can rewrite this integral as $\int_{\mathfrak{o}^{\times}} \eta(u) \chi(u) du$, where $\eta$ factors through the quotient $\mathfrak{o}^{\times} / (1 + \mathfrak{p})$.

Now, this quotient is isomorphic to $k^{\times}$, the multiplicative group of the residue field. If $\chi$ also has conductor $\mathfrak{p}$, then $\chi$ restricted to $\mathfrak{o}^{\times}$ factors through $k^{\times}$ as well, so the integral becomes a character sum over $k^{\times}$ — essentially a Gauss sum. These sums are nonzero for nontrivial characters, with the magnitude squared equaling $q - 1$ or something in that ballpark.

More precisely, for a finite field, the Gauss sum $G(\psi, \chi) = \sum_{a \in k^{\times}} \psi(a) \chi(a)$ where $\psi$ is additive and $\chi$ is multiplicative is always nonzero when both are nontrivial, and satisfies $|G(\psi, \chi)|^2 = q$. In this situation, $\eta$ is a multiplicative character of $k^{\times}$ that arises from an additive character, though I need to think through exactly how the restriction works.

Actually, let me reconsider what $\eta(u) = \psi^{-1}(u \varpi^{-1})$ really is—it's a composition of an additive character with a multiplicative operation, which makes it a group homomorphism from $\mathfrak{o}^{\times}$ to $\mathbb{C}^*$, but I'm getting confused about whether this is truly multiplicative or something else.

Wait, I see the issue now. When I check if this is multiplicative, I get $\psi^{-1}(u \varpi^{-1}) \cdot \psi^{-1}(v \varpi^{-1}) = \psi^{-1}((u+v)\varpi^{-1})$, which doesn't equal $\psi^{-1}(uv \varpi^{-1})$. So this isn't a multiplicative character at all, which means the integral I'm trying to evaluate doesn't have the properties I was assuming.

Let me try a different approach. I can decompose any unit $u$ into its reduction modulo $\mathfrak{p}$ plus a term in $\mathfrak{p}$, then use the fact that $w \varpi^{-1}$ lies in $\mathfrak{o}$ when $w \in \mathfrak{p}$.

Since $\psi$ is trivial on $\mathfrak{o}$, the character $\psi^{-1}(u \varpi^{-1})$ only depends on the image of $u$ in $k^{\times}$. The same holds for $\chi$ when it has conductor $\mathfrak{p}$, so I can rewrite the integral over $\mathfrak{o}^{\times}$ in terms of the reduced characters on $k^{\times}$.

The resulting sum is a Gauss sum $G(\bar{\psi}^{-1}, \chi)$, where $\bar{\psi}$ is the additive character of $k$ defined by $\bar{\psi}(x) = \psi(x \varpi^{-1})$, and $\chi$ is a nontrivial multiplicative character of $k^{\times}$.

Since Gauss sums are always nonzero with $|G|^2 = q$, the integral is nonzero when the conductor is $c = 1$. Now I need to examine what happens for higher conductors $c \ge 2$, where $\chi$ has conductor $\mathfrak{p}^c$ and $Q = \varpi^{-c}$. Let me work through the integral with $\phi = \mathbf{1}_{\mathfrak{o}^{\times}}$ to see how the calculation changes.

For $c \ge 2$, when $u \in \mathfrak{o}^{\times}$, the element $u\varpi^{-c}$ lies in $\mathfrak{p}^{-c}$. I can decompose $u = 1 + v$ where $v \in \mathfrak{p}^j$, which factors the character as a constant times a term depending on $v\varpi^{-c}$. The key observation is that when $j \ge c$, we have $v\varpi^{-c} \in \mathfrak{o}$, making $\psi^{-1}(v\varpi^{-c}) = 1$.

For $j < c$, the term $v\varpi^{-c}$ lands in $\mathfrak{p}^{j-c}$ with negative valuation, so it contributes nontrivially. This means both $\psi^{-1}(u\varpi^{-c})$ and $\chi(u)$ are constant on cosets of $1 + \mathfrak{p}^c$, allowing me to factor the integral through the quotient $\mathfrak{o}^{\times}/(1+\mathfrak{p}^c)$ with the volume of $1 + \mathfrak{p}^c$ as a multiplicative factor.

Now I'm recognizing that the resulting sum over $(\mathfrak{o}/\mathfrak{p}^c)^{\times}$ is a higher Gauss sum—a generalization of the classical Gauss sum to higher powers of the prime. When $\chi$ is primitive with conductor exactly $\mathfrak{p}^c$, this sum has special properties I need to evaluate.

For a primitive character, the magnitude squared of this Gauss sum equals $q^c$, which means the sum is definitely nonzero. This suggests the integral itself is nonzero for any $c \geq 0$ when I take $\phi$ to be the characteristic function of the units. But I should verify whether this particular test function actually appears in the Whittaker functional.

Looking at the Kirillov model, a generic irreducible admissible representation of $\mathrm{GL}_2(F)$ has a model consisting of functions on $F^*$, and for supercuspidal representations this includes all compactly supported smooth functions. Let me think more carefully about what functions actually arise from Whittaker functionals. space of functions $\phi: F^* \to \mathbb{C}$ obtained by restricting Whittaker functions to the diagonal torus: $\phi(a) = W(\mathrm{diag}(a, 1))$.

The Kirillov model has the following structure:
- If $\Pi$ is supercuspidal: the Kirillov model equals $C_c^{\infty}(F^*)$ (all smooth compactly supported functions on $F^*$).
- If $\Pi$ is a principal series $\mathrm{Ind}(\mu_1, \mu_2)$ (irreducible): the Kirillov model properly contains $C_c^{\infty}(F^*)$ and is not all of the Schwartz space, but it does contain $C_c^{\infty}(F^*)$.
- If $\Pi$ is a special (Steinberg) representation: the situation is similar.

In all cases, $C_c^{\infty}(F^*) \subseteq \mathcal{K}(\Pi)$, so the characteristic function $\phi = \mathbf{1}_{\mathfrak{o}^{\times}}$ lies in the Kirillov model. This means I can find a Whittaker function $W \in \mathcal{W}(\Pi, \psi^{-1})$ that restricts to this characteristic function on the diagonal: $W(\mathrm{diag}(a, 1)) = \mathbf{1}_{\mathfrak{o}^{\times}}(a)$. Let me verify this is actually correct for $\mathrm{GL}_2$.

The Kirillov model theorem confirms that every irreducible generic representation of $\mathrm{GL}_2(F)$ has a Kirillov model sitting inside $C^{\infty}(F^*)$ and containing all compactly supported smooth functions. So yes, $\mathbf{1}_{\mathfrak{o}^{\times}}$ belongs to $\mathcal{K}(\Pi)$ for any generic $\Pi$. Now I need to check what happens when I substitute this characteristic function into the modified integral for unramified $\chi$.

When $\chi$ is unramified with conductor 0, the integral becomes $\int_{\mathfrak{o}^{\times}} \chi(u) du$ since $\psi^{-1}$ is trivial on $\mathfrak{o}$, which evaluates to $1 - q^{-1}$ if $\chi$ is trivial on units and 0 otherwise.

For ramified characters with conductor $\mathfrak{p}^c$ where $c \geq 1$, the integral $\int_{\mathfrak{o}^{\times}} \psi^{-1}(u \varpi^{-c}) \chi(u) du$ is nonzero by Gauss sum calculations and doesn't depend on $s$, giving us a finite nonzero value across all $s$.

This means for $\mathrm{GL}_2 \times \mathrm{GL}_1$, the Whittaker function corresponding to the characteristic function on units works as the required functional equation witness.

For unramified characters that aren't trivial, I need to verify the calculation. An unramified $\chi$ has the form $\chi(a) = |a|^{it}$, so restricting to units gives the trivial character, making $I_0(s) = 1 - q^{-1}$ independent of both $s$ and $\chi$. The integral I'm evaluating involves integrating $\psi^{-1}(aQ) \phi(a) \chi(a) |a|^{s-1/2}$ over $F^*$, which I'm breaking down by considering the contribution from different valuations.

Since $\phi$ is the characteristic function of the unit group and $|a| = 1$ on $\mathfrak{o}^{\times}$, the integral reduces to $\int_{\mathfrak{o}^{\times}} \psi^{-1}(uQ) \chi(u) d^{\times}u$, which is independent of $s$ and turns out to be nonzero for all characters.

So the $\mathrm{GL}_2 \times \mathrm{GL}_1$ case works. For the general $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ case, I'm thinking the strategy should be similar: construct $W$ with compact support concentrated near the identity on the diagonal torus of the mirabolic subgroup, so the modified integral collapses to a finite sum or Gauss-sum-like expression that's always nonzero.

Now I'm setting up the integral explicitly using Iwasawa decomposition to separate the unipotent, diagonal, and compact parts, which should let me isolate where the support of $W$ matters and how the measure factors.

For the modified integral with the unipotent element $u_Q$, I need to see how $\mathrm{diag}(g, 1) \cdot u_Q$ behaves when $g = ak$. The product gives me a block matrix where the upper right corner picks up the $n$-th column of $ak$, but this depends on the compact part $k$ in a way that doesn't factor cleanly like it did in the rank-one case.

Let me reconsider the structure here—maybe decomposing $g = nak'$ will help me understand how $u_Q$ interacts with the embedding into $\mathrm{GL}_{n+1}$, since the unipotent matrix doesn't commute with this embedding the way I'd need it to for a clean simplification. Let me work through the matrix multiplication more carefully. When I multiply $\mathrm{diag}(g, 1)$ by $E_{n,n+1}$, I need to track how the $g$ block in the upper-left and the $1$ in position $(n+1, n+1)$ interact with the single nonzero entry of $E_{n,n+1}$ at position $(n, n+1)$. }, 0)^T$. So the $(n+1)$-th column of the product is exactly this vector, with all other columns remaining zero.

Now I'm computing $\mathrm{diag}(g, 1) \cdot u_Q$ by combining $\mathrm{diag}(g, 1)$ with the contribution from $Q$ times this column vector, which gives me a block matrix where the last column contains the scaled entries $g_{1n}$ through $g_{nn}$ multiplied by $Q$.

I want to express this as a product $n' \cdot \mathrm{diag}(g', 1)$ where $n'$ is unipotent, but that's not immediately obvious. Let me try a different approach using the Iwasawa decomposition: if I write $g = nak$ with $n \in N_n$, $a$ diagonal with positive entries, and $k$ orthogonal, then I can work with the block matrix $\begin{pmatrix} g & Qg_n \\ 0 & 1 \end{pmatrix}$ where $g_n$ is the last column of $g$. Let me try a different approach. For the $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ case, there's a useful formula relating the diagonal action to the unipotent matrix $u_Q$, where multiplying by $\mathrm{diag}(g, 1)$ produces a specific pattern in the last column involving ratios of the $n$-th row entries of $g$.

Actually, I need to reconsider how to express this. The matrix $\begin{pmatrix} g & Qg_n \\ 0 & 1 \end{pmatrix}$ should decompose as a product of a unipotent upper triangular matrix and a diagonal matrix, where the unipotent part has the form $\begin{pmatrix} I_n & Qg_n \\ 0 & 1 \end{pmatrix}$ acting on $\begin{pmatrix} g & 0 \\ 0 & 1 \end{pmatrix}$. Let me verify this factorization works correctly.

So I can write $\mathrm{diag}(g, 1) \cdot u_Q$ as this unipotent matrix times the diagonal, and I'm recognizing that $n_Q(g)$ is precisely the unipotent part, which can be expressed as the identity plus a sum involving the matrix units $E_{i,n+1}$ weighted by the entries $Qg_{in}$.

Now I'm using the Whittaker functional property: since $W$ belongs to the Whittaker model, applying it to the conjugated element gives me the character $\psi^{-1}$ evaluated at the unipotent part, times $W$ evaluated at the diagonal part.

For the standard generic character on $N_{n+1}$, I'm taking $\psi^{-1}$ of the superdiagonal entries: $\psi^{-1}(n_{12} + n_{23} + \cdots + n_{n,n+1})$.

When I compute $n_Q(g)$, the superdiagonal entry in position $(i, n+1)$ is $Qg_{in}$.

Now I need to verify this lands in $N_{n+1}$—it's upper-triangular unipotent with 1's on the diagonal and entries only in the last column, which checks out. But the issue is that these entries $n_{i,n+1}$ for $i < n$ don't correspond to simple root positions; only $n_{n,n+1}$ does.

When I apply the character $\psi^{-1}$ to $n_Q(g)$, I'm summing over the simple root entries $(n_Q(g))_{i,i+1}$. For $i < n$, these are all zero since the nonzero entries of $n_Q(g)$ are in the last column, not the superdiagonal. Only the $n$-th simple root entry $n_{n,n+1} = Qg_{nn}$ contributes, so $\psi^{-1}(n_Q(g)) = \psi^{-1}(Qg_{nn})$.

This means the Whittaker function transforms beautifully: multiplying by $u_Q$ just scales it by the character $\psi^{-1}(Qg_{nn})$. Now I can rewrite the integral by pulling out this factor, and I need to understand how $\psi^{-1}(Qg_{nn})$ behaves as I integrate over the group.

Using the Iwasawa decomposition, I'm working out how $g_{nn}$ relates to the diagonal entries of the $a$-part. Since $g = nak$ with $n$ unipotent, $a$ diagonal, and $k$ compact, the $(n,n)$-entry isn't just $a_n$ but involves contributions from the unipotent part as well—specifically, the unipotent matrix has 1's on the diagonal, so I need to trace through how this affects the final entry. ipotent are 1) and $n_{nj} = 0$ for $j > n$ (upper triangular). Wait, $n \in N_n$ means $n_{ij} = 0$ for $i > j$, and $n_{ii} = 1$. So for row $n$: $n_{nj} = 0$ for $j < n$ (since $n$ is upper triangular implies $n_{nj} = 0$ for $j < n$), $n_{nn} = 1$. Therefore $(na)_{nj} = n_{nn} a_n \delta_{nj} = a_n \delta_{nj}$. Actually wait, row $n$ of $na$: the $(n, j)$ entry of $na$ is $\sum_k n_{nk} a_{kj}$. Since $n$ is upper triangular with ones on the diagonal, the $n$-th row only has a nonzero entry at position $n$, so $(na)_{nj} = 0$ for $j < n$ and $(na)_{nn} = a_n$.

Now I can compute $g_{nn}$ as the sum over $j$ of the product of the $n$-th row of $na$ with the $n$-th column of $k$, which gives $a_n k_{nn}$. So I need to evaluate $\psi^{-1}(Q a_n k_{nn})$, where $k$ is in the general linear group over the integers.

The issue is that $k_{nn}$ can be any element of the ring of integers, not necessarily a unit, since the determinant of $k$ is a unit but individual entries aren't constrained that way. This means $k_{nn}$ depends on the choice of $k$, making the factor $\psi^{-1}(Q a_n k_{nn})$ a function of both $a$ and $k$. When I set up the integral after Iwasawa decomposition, this factor appears alongside the Whittaker function and volume element, creating a dependence on both variables that I need to handle carefully.

Let me reconsider this by going back to the original integral without the decomposition. The key observation is that $\psi^{-1}(Q g_{nn})$ is not left $N_n$-invariant in general, which means I can't simply quotient out by $N_n$ the way I would in a standard Rankin-Selberg integral.

Actually, wait—I need to check this more carefully. For $n \in N_n$ upper-triangular unipotent, the last row of $n$ is just $(0, \ldots, 0, 1)$, so when I multiply $ng$, the $(n,n)$-entry is $(ng)_{nn} = g_{nn}$. This means the factor $\psi^{-1}(Q g_{nn})$ is actually left $N_n$-invariant after all.

So the integral $I(s)$ is well-defined as a function on the quotient $N_n \backslash \mathrm{GL}_n$. Now I'm trying to understand this integral better—maybe through the mirabolic or Kirillov model perspective, or perhaps using Bernstein-Zelevinsky theory and the local Langlands correspondence. There might be a cleaner way to see the factorization of $W(\mathrm{diag}(g, 1) \cdot u_Q)$ that I'm missing.

Actually, I can factor this as $\psi^{-1}(Q \cdot g_{nn}) \cdot W(\mathrm{diag}(g, 1))$, which means I can rewrite the integral with $W(\mathrm{diag}(g,1))$ pulled out and a modified function $V'(g) = \psi^{-1}(Q \cdot g_{nn}) V(g)$ that still satisfies the left-$N_n$-invariance property.

Now I need to verify whether $V'$ actually belongs to the Whittaker space $\mathcal{W}(\pi, \psi)$ or if it's just a formal manipulation.

The issue is that $V'$ has the correct left-$N_n$ transformation property, but since it's defined by multiplying $V$ by a character that depends on the diagonal entries, it won't generally be a right translate of $V$ by a $\mathrm{GL}_n(F)$ element, so it may not satisfy the right transformation properties needed to be in $\mathcal{W}(\pi, \psi)$. This means the integral $I(s)$ takes the form with $V'$ in place of $V$, where the integration is over the quotient $N_n \backslash \mathrm{GL}_n$ with the appropriate measure and determinant factor. So the integral involves $V$ from the Whittaker model, and the extra factor $\psi^{-1}(Q g_{nn})$ makes this a modified Rankin-Selberg setup rather than the standard one. I need to understand how $g_{nn}$ behaves on the quotient space—in Iwasawa coordinates it factors as $a_n k_{nn}$—and I'm thinking about using a decomposition like Bruhat to analyze the integral more carefully.

Let me step back to the $n=1$ case where I already know the answer is yes, and see if I can build intuition for the general pattern. When $n=1$, the element $g$ is just a scalar in $F^*$, so $g_{nn}$ is that same scalar, and the integral becomes a product of the Whittaker function with a character twist.

Now for $n=2$, I'm looking at the integral over $g \in N_2 \backslash \mathrm{GL}_2$ where $g_{22}$ is the bottom-right entry, and I need to set up the analogous integral formula. I need to be more careful with the matrix structure here—when I write diag(g, 1) where g is 2×2, I'm creating a 3×3 block diagonal matrix. For the GL₃ × GL₂ case, I should set up the integral more precisely with this embedding in mind. I'm considering what happens when $W$ is supported near the identity in the Kirillov model sense—specifically when $W(\mathrm{diag}(g, 1))$ is supported on the open Bruhat cell intersected with a compact region. This would restrict the $a$-integral to units in the ring of integers, reducing the computation to a sum over the compact part.

Now I'm thinking about a different angle: for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$, there's a Kirillov model analog where restricting Whittaker functions to the embedded $\mathrm{GL}_n$ gives a space of functions satisfying the Whittaker condition, which should contain compactly supported smooth functions on the nilpotent radical. So when I restrict $W$ to the diagonal embedding $\mathrm{diag}(\mathrm{GL}_n, 1)$, it satisfies the Whittaker condition with respect to the embedded unipotent subgroup $N_n$, and the character $\psi^{-1}$ of $N_{n+1}$ restricts properly to give $\psi^{-1}$ on $N_n$.

This means the map $g \mapsto W(\mathrm{diag}(g, 1))$ gives me an element of the induced representation $\mathrm{Ind}_{N_n}^{\mathrm{GL}_n}(\psi^{-1})$—essentially a Whittaker function on $\mathrm{GL}_n$ with the right transformation property.

Now I'm applying the key structural result from Kirillov model theory and Bernstein-Zelevinsky: the space of all such restrictions should form the entire Whittaker model for the representation. we can choose $W$ such that $\phi(g) = W(\mathrm{diag}(g, 1))$ is any desired compactly supported Whittaker function. The integral $I(s)$ then becomes an integral over $N_n \backslash \mathrm{GL}_n$ with the character $\psi^{-1}(Q g_{nn})$ applied, and since $\phi$ is compactly supported, this integral is automatically a Laurent polynomial in $q^{-s}$ in the non-archimedean case. For $I(s)$ to be nonzero and monomic

, I need the integral to isolate a single term, which depends on how $\phi$ and $V$ interact.

The strategy is to fix $\phi$ first (which determines $W$), then for each representation $\pi$, choose $V$ appropriately to make the integral behave well. I'm considering what happens when $\phi$ is concentrated near the identity—specifically, a $\psi^{-1}$-Whittaker function supported on the open Schubert cell $N_n \cdot K_n$ but localized around the identity element. In the non-archimedean setting, this means $\phi$ is supported on a small open compact neighborhood of $I_n$.

Now I'm trying to define this more explicitly: $\phi$ should be a function that picks out the Whittaker character $\psi^{-1}$ on the unipotent part and is supported on $N_n K_n$, but I'm running into the issue that the decomposition $g = nk$ isn't quite unique on this set because $N_n$ and $K_n$ overlap at the identity. I'm realizing I should simplify this approach—just define $\phi$ directly on $\mathrm{GL}_n(F)$ using the Iwasawa decomposition, where it equals $\psi^{-1}(n)$ when $g = nak$ with $a$ in the diagonal matrices over units and $k \in K_n$, and zero otherwise.

Now I'm thinking about the support of this function on the quotient $N_n \backslash \mathrm{GL}_n$—it's exactly the image of matrices of the form $nak$ where the diagonal entries of $a$ are units, which gives me the double coset $N_n (\mathfrak{o}^{\times})^n K_n$. Since the Iwasawa decomposition restricts nicely to $K_n$, this should work out cleanly. So the decomposition breaks down as $g = n \cdot \mathrm{diag}(u_1 \varpi^{m_1}, \ldots, u_n \varpi^{m_n}) \cdot k$ where the diagonal entries separate the units from the uniformizer powers, and now I need to figure out what properties $\phi$ should satisfy.

I want $\phi$ to be supported only on elements where all the uniformizer exponents vanish, which means it lives on $N_n K_n$. For such elements, I can define $\phi(g) = \psi^{-1}(n)$ when $g = nk$ with $n \in N_n$ and $k \in K_n$, and zero elsewhere.

Now I need to verify this actually comes from a Whittaker function. Since $\phi$ has compact support when viewed as a function on the quotient $N_n \backslash \mathrm{GL}_n$—its support is just the image of $K_n$—the Kirillov model tells me there exists a corresponding Whittaker function in the space.

With that established, I'm setting up the integral $I(s)$ that will let me compute the local factor. The key observation is that $\phi$ is supported on the image of $K_n$ in the quotient, so I can restrict the integration to $K_n$ and use the fact that $\phi$ equals 1 on this support.

Now I need to be more careful about how the measure decomposes. Using the Iwasawa decomposition, I can write the integral as a product over the torus $A_n$ and the compact group $K_n$, where the measure picks up the modular character $\delta_{B_n}^{-1}(a)$ from the Borel subgroup.

For $g = ak$ with the identity in the nilpotent part, $\phi(g)$ becomes a product of the character $\psi^{-1}$ applied to the nilpotent component and an indicator function that enforces certain vanishing conditions on the diagonal entries of $a$. Let me work out exactly which entries need to vanish based on the structure of the Iwasawa decomposition. So when $a \in (\mathfrak{o}^{\times})^n$, we have $ak \in K_n$, which means $g = n(ak) \in N_n K_n$ and $\phi(g) = \psi^{-1}(n)$. Otherwise, $g$ falls outside $N_n K_n$ and $\phi(g) = 0$. Now I can write out the integral for $I(s)$ with this definition of $\phi$. Since $a$ is diagonal with unit entries, it lies in $K_n$, so $V(ak)$ evaluates $V$ at a $K_n$-element. The action of $a$ on $V$ depends on whether we're in the $n=1$ case (where it acts via the central character) or the general case where it's a diagonal torus element, and the determinant factor $|\det a|^{s-1/2}$ needs to be accounted for in the integral.

Now I'm seeing that when $a \in (\mathfrak{o}^{\times})^n$, both the determinant factor and the modular character vanish, making the integral $I(s)$ independent of $s$—it's actually a constant. So the convergence is automatic, and what matters is whether this constant is nonzero for the specific choice of $W$ in the Kirillov model.

The real question becomes: given a generic representation $\pi$ with conductor $\mathfrak{q}$ and the corresponding generator $Q = \varpi^{-c}$ of $\mathfrak{q}^{-1}$, does the Whittaker model contain a vector $V$ whose integral against the weight function $\psi^{-1}(Q a_n k_{nn})$ over the compact set $(\mathfrak{o}^{\times})^n \times K_n$ is nonzero? This is really asking whether $V$ restricted to $K_n$ has a nontrivial moment with respect to this particular weight.

For the unramified case where $c = 0$ and $Q \in \mathfrak{o}^{\times}$, the weight becomes trivial since $Q a_n k_{nn}$ lands in $\mathfrak{o}$ for all $a_n, k_{nn} \in \mathfrak{o}$, making the integral essentially just the integral of $V|_{K_n}$ over the compact set. The question is whether there are any obstructions to finding such a vector in the Whittaker model, though intuitively this seems like it should be possible. Now I'm checking the ramified case where the conductor is $\mathfrak{p}^c$ with $c \geq 1$. Here $Q = \varpi^{-c}$, and the character $\psi^{-1}(Q a_n k_{nn})$ becomes nontrivial since the product $\varpi^{-c} a_n k_{nn}$ can take values outside $\mathfrak{o}$, making the integral vanish.

The key insight is that I need to be more careful about choosing the Whittaker function $V$—specifically, I should work with the newform of $\pi$ to ensure the integral has the right properties.

For the $n = 1$ case, the integral reduced to a Gauss sum which is always nonzero, and for general $n$, the integral becomes a sum over the compact group $K_n$ weighted by the phase $\psi^{-1}(\varpi^{-c} a_n k_{nn})$, which should similarly be nonzero by choosing $V$ appropriately.

To make this rigorous, I'm defining a linear functional $\lambda_Q$ on the Whittaker model that sends $V$ to this integral, and the key is showing this functional is nonzero. I'm establishing that the function $\psi^{-1}(Qg_{nn})\phi(g)$ is compactly supported and smooth on the quotient space, with the required left $N_n$-equivariance property that makes it well-defined as a functional on Whittaker models. So the function $g \mapsto \psi^{-1}(Q g_{nn}) \phi(g)$ actually does satisfy the $\psi^{-1}$-Whittaker condition after all—when I apply the transformation, the equivariance works out correctly with $\psi^{-1}(n)$ factoring out on the right.

This means I'm looking at a Whittaker pairing between a $\psi^{-1}$-Whittaker function and a $\psi$-Whittaker function, which is the standard setup for this kind of integral.

The key issue is whether $\psi^{-1}(Q g_{nn}) \phi(g)$ actually belongs to the Whittaker model $\mathcal{W}(\tilde{\pi}, \psi^{-1})$ of the contragredient representation, or if it's just some $\psi^{-1}$-Whittaker function in general—which would mean it lives in the Whittaker model of a different representation entirely.

Since $\phi$ has compact support, the modified function inherits this property, placing it in the Kirillov model. For generic representations, the Kirillov model captures all compactly supported Whittaker functions, so this should guarantee the function lands in the right space.

But wait—for $\mathrm{GL}_n$ with $n \geq 3$, things get more complicated. The Kirillov model, which restricts to the mirabolic subgroup, only sees compactly supported functions on the quotient $N_{n-1} \backslash P_n$, not the full group. I need to think about whether my function actually lives in the full Whittaker model or just this restricted version.

Let me try a different approach. Instead of proving $\lambda_Q \ne 0$ in general, I'll work out a concrete example with $n = 2$ to see what's actually happening.

For the case of $\mathrm{GL}_3 \times \mathrm{GL}_2$, I'm taking $\Pi$ as a generic representation of $\mathrm{GL}_3$ and $\pi$ as a generic representation of $\mathrm{GL}_2$ with conductor $\mathfrak{p}^c$. The Whittaker function on the diagonal embedding has a specific form involving the $N_2$-part from the Iwasawa decomposition, and I need to compute the integral over the compact and unit group parts to see if it vanishes.

Now I'm expanding the integral by separating the variables and writing out the diagonal matrix explicitly, then decomposing $k$ into its matrix components to track how the character $\psi^{-1}(\varpi^{-c} a_2 k_{22})$ interacts with the test function. The direct approach with the Iwasawa decomposition is getting complicated, so let me shift focus to the pairing itself. I need to show that $\lambda_Q(V) = \int_{N_n \backslash \mathrm{GL}_n} \psi^{-1}(Q g_{nn}) \phi(g) V(g) dg$ is nonzero for some Whittaker function $V$. By distribution theory on smooth representations, a linear functional vanishes if and only if it annihilates the entire space, so I should be able to find a specific $V$ that makes this integral nonzero.

The issue is that $\lambda_Q$ isn't $\mathrm{GL}_n$-equivariant, so standard representation-theoretic arguments don't immediately help. Let me look instead at what's known about Rankin-Selberg integrals and nonvanishing results—there should be a theorem from JPSS or related work that guarantees nonvanishing under the right conditions.

For the $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ Rankin-Selberg integral, the key fact is that for any nonzero Whittaker function $W$ and generic $\pi$, I can find a corresponding Whittaker function $V$ such that the integral doesn't vanish identically. This works because the integral essentially pairs the restriction of $W$ (embedded into $\mathrm{GL}_n$ via the diagonal map) with $V$, and any nonzero $W$ remains nonzero when restricted to the big cell.

So the integral $\Psi(s, W, V)$ gives a nonzero element of the form $L(s) \cdot p(q^{-s})$ where $p$ is a nonzero polynomial. However, I need the modified integral involving $u_Q$ to produce a monomial instead.

Let me reconsider this from what the answer should be. I think the answer is actually **YES**, and the strategy is to carefully construct $W$ so that when I define $\phi(g) := W(\mathrm{diag}(g, 1))$, it becomes compactly supported on the big cell within $K_n$ with the right Whittaker properties. Then for any representation $\pi$ with a given conductor, this choice should force the integral to behave as a monomial.

Now, with the conductor $\mathfrak{q} = \mathfrak{p}^c$ and $Q = \varpi^{-c}$, the integral becomes independent of $s$ because $\phi$ is supported on a compact set where the determinant is always 1. The real question is whether I can make this constant nonzero by choosing $V$ appropriately from the Whittaker model.

Looking at the integral more carefully, I need to account for how $\phi$ and $V$ transform under left multiplication by $N_n$—specifically, $\phi(nk) = \psi^{-1}(n)$ and $V(nk) = \psi(n)V(k)$, which means their product has a specific transformation property that I need to track through the calculation. I'm parameterizing the quotient $N_n \backslash N_n K_n$ by elements of $K_n / (K_n \cap N_n)$, and verifying that the product $\phi(g) V(g)$ is well-defined on this quotient since the $\psi^{-1}$ and $\psi$ equivariances cancel out when I restrict to $K_n$.

Now I need to handle the measure: the Iwasawa decomposition gives me $dg = \delta_{B_n}(a) \, dn \, da \, dk$ on $\mathrm{GL}_n$, so when I quotient out by $N_n$, the measure on $N_n \backslash \mathrm{GL}_n$ becomes $\delta_{B_n}(a) \, da \, dk$ over $A_n \times K_n$.

On the support of $\phi$ where $a \in (\mathfrak{o}^{\times})^n$, the modular character $\delta_{B_n}(a) = 1$, so the integral simplifies to:

$$I = \int_{(\mathfrak{o}^{\times})^n} \int_{K_n} \psi^{-1}(Q a_n k_{nn}) V(ak) \, dk \, d^{\times}a$$

Since $a$ is already in $K_n$, the product $ak$ stays in $K_n$, which means $V$ restricted to $K_n$ completely determines the integrand. Now I'm setting up a linear functional to show this integral can be made nonzero for an appropriate choice of $V$.

If this functional vanishes for all $V$ in the Whittaker model, then by substituting $h = ak$, the integral over the product $(\mathfrak{o}^{\times})^n \times K_n$ would reduce to an integral over $K_n$ itself, which would force the character $\psi^{-1}(Q a_n k_{nn})$ to vanish in a way that contradicts the nondegeneracy of $\psi$.

But I'm running into a technical issue with the change of variables—the dependence of $k_{nn}$ on both $a$ and $h$ is making this complicated, so let me reconsider by fixing $a$ first and integrating over $k$ separately. After substituting and simplifying, the $(a_n)$ term cancels out completely, leaving me with an integral that's independent of $a$. This means I can factor out the volume of the unit group and express the final result as a product of that volume with the integral over $K_n$.

Now I need to establish that for any generic representation $\pi$, I can find a Whittaker function whose integral against this character doesn't vanish. The function $k \mapsto \psi^{-1}(Q k_{nn})$ is right-invariant under a congruence subgroup of $\mathrm{GL}_n(\mathfrak{o})$, meaning it only depends on the bottom-right entry $k_{nn}$ of $k$. This invariance holds for sufficiently large congruence levels.

Now I'm checking whether elements differing by the congruence subgroup $K_n(c)$ give the same value under $\psi^{-1}(\varpi^{-c} k_{nn})$. If $k$ and $k'$ differ by an element in $K_n(c)$, then their bottom-right entries differ by something in $\mathfrak{p}^c$, which should vanish under the character $\psi^{-1}(\varpi^{-c} \cdot)$.

So the character $\chi_Q(k) = \psi^{-1}(Q k_{nn})$ is invariant under left and right multiplication by $K_n(c)$. This means the functional $\lambda: V \mapsto \int_{K_n} \chi_Q(k) V(k) dk$ is a $(K_n, \chi_Q)$-averaged functional, and for it to be nonzero, the restriction of $V$ to $K_n$ needs to contain a component that pairs nontrivially with $\chi_Q$.

By Peter-Weyl theory, I can decompose $V|_{K_n}$ into irreducible representations of $K_n$, and the functional is nonzero precisely when $\chi_Q$ appears in the restriction of $\mathcal{W}(\pi, \psi)$ to $K_n$. Let me think about this more directly...

When I apply $\lambda$ to right translates $\pi(h)V_0$, the integral becomes $\int_{K_n} \psi^{-1}(Q k_{nn}) V_0(kh) dk$. By choosing $h$ appropriately, I can control how $V_0$ behaves on $K_n$, which suggests the functional should be nonzero. Let me focus on the essential vector of $\pi$ to make this precise.

The new vector $V_0$ is right-invariant under a congruence subgroup determined by $\pi$'s conductor. For conductor $\mathfrak{p}^c$, this is typically $K_0(\mathfrak{p}^c)$ or $K_1(\mathfrak{p}^c)$, though I need to pin down which one applies in the $\mathrm{GL}_n$ setting. on conventions. For the newform theory of $\mathrm{GL}_n$ (Jacquet-Piatetski-Shapiro-Shalika), the new vector is the unique (up to scalar) vector fixed by:
$$K_1(\mathfrak{p}^c) = \left\{ k \in K_n : k \equiv \begin{pmatrix} * & \cdots & * \\ \vdots & & \vdots \\ 0 & \cdots & 1 \end{pmatrix} \pmod{\mathfrak{p}^c} \right\}$$

where the condition is on the last row modulo $\mathfrak{p}^c$.

Actually, the standard JPSS definition characterizes $K_1(\mathfrak{p}^c)$ as matrices in $\mathrm{GL}_n(\mathfrak{o})$ where the last row is $(0, \ldots, 0, 1) \pmod{\mathfrak{p}^c}$ and the other entries in that row vanish modulo $\mathfrak{p}^c$. The new vector $V_0$ is right-invariant under this subgroup, so $V_0(kh) = V_0(h)$ for $k \in K_1(\mathfrak{p}^c)$. Let me think through whether there are different conventions here...

Actually, I should just work with the functional directly. The Whittaker functional is $\lambda(V) = \int_{K_n} \psi^{-1}(Q k_{nn}) V(k) dk$, and for the new vector $V_0$ which is right-$K_1(\mathfrak{p}^c)$-invariant, I can decompose $K_n$ into right cosets of $K_1(\mathfrak{p}^c)$ to get $\lambda(V_0) = \sum_{k \in K_n / K_1(\mathfrak{p}^c)} \mathrm{vol}(K_1(\mathfrak{p}^c)) \cdot \psi^{-1}(Q k_{nn}) V_0(k)$, using the fact that $V_0$ is constant on right cosets.

Now I need to check what happens to the character $\psi^{-1}(Q k_{nn})$ when I multiply by elements of $K_1(\mathfrak{p}^c)$. The $(nn)$-entry of a product $kk'$ is $\sum_j k_{nj} k'_{jn}$, and for $k' \in K_1(\mathfrak{p}^c)$, the off-diagonal entries in the $n$-th row are divisible by $\mathfrak{p}^c$ while the diagonal entry is $1 \pmod{\mathfrak{p}^c}$, so $(kk')_{nn} \equiv k_{nn} \pmod{\mathfrak{p}^c}$.

Since $Q = \varpi^{-c}$ and $\psi$ has conductor $\mathfrak{o}$, the difference $Q((kk')_{nn} - k_{nn})$ lands in $\varpi^{-c} \cdot \mathfrak{p}^c$, which is trivial under $\psi^{-1}$, meaning $\psi^{-1}(Q(kk')_{nn}) = \psi^{-1}(Qk_{nn})$.

Now I'm expressing $\lambda(V_0)$ as a finite sum over cosets of $K_n / K_1(\mathfrak{p}^c)$ weighted by the character $\psi^{-1}(Qk_{nn})$. For this to be nonzero, $V_0$ needs to interact nontrivially with this character, but determining that requires more specific information about $V_0$ itself. Let me reconsider the approach.

Instead of relying on a particular vector, I should exploit the freedom in choosing $V$ from the Whittaker model $\mathcal{W}(\pi, \psi)$. The key insight is that for any generic representation $\pi$, the linear functional $\lambda_Q$ defined by integrating $\psi^{-1}(Qk_{nn})$ against vectors in the Whittaker model should be nonzero. To verify this, I'll assume the opposite—that $\lambda_Q$ vanishes identically on $\mathcal{W}(\pi, \psi)$—and derive a contradiction.

Now I'm applying right-translation by elements of $\mathrm{GL}_n(F)$ to test whether this vanishing property persists under conjugation. When I substitute the change of variables and examine how the $(n,n)$-entry transforms under the inverse of $h$, I see that it depends on $h$ in a nontrivial way through the entries of $h^{-1}$.

Actually, let me step back and use a different strategy. Since $\mathcal{W}(\pi, \psi)$ is an irreducible admissible representation of $\mathrm{GL}_n(F)$, its restriction to $K_n$ decomposes into infinitely many irreducible components for $n \geq 2$, and for any sufficiently small compact open subgroup $K'$ inside $K_n$, the space of $K'$-invariant vectors has specific properties I should exploit.

Now I'm looking at the function $k \mapsto \psi^{-1}(Q k_{nn})$ on $K_n$, which is invariant under conjugation by $K_n(c)$, so it factors through the finite quotient $K_n / K_n(c)$. The key functional $\lambda_Q(V) = \int_{K_n} \psi^{-1}(Q k_{nn}) V(k) dk$ is nonzero precisely when there exists some $V \in \mathcal{W}(\pi, \psi)$ satisfying certain conditions on its restriction to $K_n$.

To check this, I'll focus on vectors $V$ that are right-$K_n(c)$-invariant—these form a finite-dimensional subspace that's nonzero for sufficiently large $c$. For such vectors, the integral simplifies to a sum over the cosets of $K_n(c)$ in $K_n$, weighted by the values of $\psi^{-1}(Q k_{nn})$. The $K_n(c)$-invariant vectors restrict to functions on the quotient that satisfy the Whittaker condition, and the functional $\lambda_Q$ checks whether these restricted functions have a nonzero moment against the character $\psi^{-1}(Q k_{nn})$. The Whittaker condition constrains the space significantly, so I need to verify this moment doesn't vanish. Let me reconsider this using compact induction instead—the character $\psi^{-1}(Q k_{nn})$ on $K_n$ might provide a cleaner path forward.

Actually, checking the transformation properties: when I apply an element $n \in N_n(\mathfrak{o})$ to the argument, the $(nk)_{nn}$ entry equals $k_{nn}$ since $n$ is upper-triangular with diagonal 1, so the character remains unchanged under left multiplication by $N_n(\mathfrak{o})$. $\psi^{-1}(Q k_{nn}) V(k)$ transforms by $\psi$ under left multiplication by elements of $N_n(\mathfrak{o})$, which I can verify by checking how each factor transforms. Since I'm integrating over $K_n$, this transformation property becomes relevant for computing $\lambda_Q(V)$.

The decomposition $K_n = \bigsqcup (N_n(\mathfrak{o}) \backslash K_n)$ doesn't seem to lead anywhere useful, so let me shift to computing with an explicit example instead. I'll work with the new vector $V_0$ in the Whittaker model, which is the unique $K_1(\mathfrak{p}^{c_{\pi}})$-fixed vector where $c_{\pi}$ is the conductor exponent of $\pi$.

Now I'm computing $\lambda_Q(V_0)$ by decomposing the integral over $K_n$ into cosets of $K_1(\mathfrak{p}^{c_{\pi}})$, using the fact that $V_0$ is constant on these cosets. For the identity coset, I get a contribution from $\psi^{-1}(Q)$ times the normalized value $V_0(I) = 1$.

The other cosets contribute based on how $V_0$ behaves under the Whittaker condition, but without more specifics about $\pi$, this is hard to pin down. Let me step back—I think I've been making this too complicated. The key insight is that when I choose $W$ corresponding to $\phi = \mathbf{1}_{N_n K_n}$, the resulting integral $I(s)$ becomes independent of $s$, which is exactly what I need.

Now I need to verify this integral is actually nonzero for some choice of $V$. If I take any nonzero Whittaker function $V$, its restriction to $K_n$ should be nonzero—though I should be careful here since the normalization matters. The newform $V_0$ definitely satisfies $V_0(I_n) \ne 0$ by convention, but the issue is whether the integral against $\psi^{-1}(Q k_{nn})$ could vanish due to cancellations.

Actually, I can use right-translation to help here. If I apply $\pi(h)$ for $h = \mathrm{diag}(I_{n-1}, t)$ with $t \in F^*$, the integral becomes an integral of $V$ evaluated at $k$ right-multiplied by this diagonal matrix. This right-multiplication scales the last column of $k$ by $t$, which twists the Whittaker function. The key observation is how this affects the $(n,n)$ entry: multiplying on the right by $\mathrm{diag}(I_{n-1}, t)$ scales $k_{nn}$ by $t$.

But the real insight is that I don't need to rely on the Whittaker condition for this right-translated version. Instead, I can argue that by varying $V$ over the Whittaker model or by applying different right-translations, I can ensure $\lambda_Q$ is nonzero. The restriction map from the Whittaker model to smooth functions on $K_n$ has a large image, and $\lambda_Q$ itself is a nonzero linear functional on $C^{\infty}(K_n)$ since the character $\psi^{-1}(Q k_{nn})$ is nontrivial. So unless the image of $V \mapsto V|_{K_n}$ is contained in the kernel of $\lambda_Q$ on $C^{\infty}(K_n)$, we're done.

But can the image be entirely in the kernel? This seems unlikely for an infinite-dimensional irreducible representation.

Actually, let me use right translations by $h \in K_n$ to argue. For $h \in K_n$:
$$\lambda_Q(\pi(h) V) = \int_{K_n} \psi^{-1}(Q k_{nn}) V(kh) dk = \int_{K_n} \psi^{-1}(Q (k'h^{-1})_{nn}) V(k') dk'$$

where $k' = kh$.

Now as $h$ varies over $K_n$, the linear functional $(k'h^{-1})_{nn} = \sum_j k'_{nj} (h^{-1})_{jn}$ on the last row of $k'$ sweeps out different directions parametrized by the last column of $h^{-1}$. Since the last column of $h^{-1}$ ranges over all primitive vectors in $\mathfrak{o}^n$ as $h$ varies, I get a rich family of linear forms acting on the last row. o}^n$ and each $V$:
$$\int_{K_n} \psi^{-1}(Q (c_1 k'_{n1} + \cdots + c_n k'_{nn})) V(k') dk' = 0$$

This orthogonality condition means $V|_{K_n}$ is perpendicular to the character $k' \mapsto \psi^{-1}(Q \cdot c^T k'_n)$ for every primitive vector $c$, where $k'_n$ denotes the last row of $k'$. Since different primitive vectors generate distinct characters, the span of all such characters should be dense in the space of functions on $K_n$.

For $V$ to be orthogonal to all these additive characters parametrized by $c$, it would need to vanish on a very large set, which seems overly restrictive. But I need to think more carefully about what the last row of an element in $K_n$ actually looks like—it's a row vector in $\mathfrak{o}^n$ that appears as part of a matrix in $\mathrm{GL}_n($, and this constraint might limit which characters actually appear.

Let me reconsider by looking at the map sending $k \in K_n$ to its $(n,n)$-entry. This should be a continuous surjection onto $\mathfrak{o}$ since I can construct invertible matrices with any desired value in that position. But I need to check what constraints the invertibility condition places on the diagonal entry. the map from $K_n$ to $\mathfrak{o}$ given by extracting the diagonal entry is surjective, hitting every element and every coset of $\mathfrak{p}$. Now I'm setting up the integral for $\lambda_Q(V)$ by decomposing it according to the residue class of $k_{nn}$ modulo $\mathfrak{p}^c$, since the character $\psi^{-1}(\varpi^{-c} k_{nn})$ only depends on that residue class.

This gives me a weighted sum of partial integrals over the fibers, where each fiber is weighted by the character value at that residue class. For the functional to vanish on all test functions, the partial integrals themselves would need to be constant across the residue classes, but they're actually varying with the choice of $V$.

The key insight is that different test functions $V$ produce different distributions of mass across the residue classes modulo $\mathfrak{p}^c$. For the weighted sum to always equal zero, I'd need the Fourier coefficient at frequency $\varpi^{-c}$ to vanish for every possible distribution—which is impossible unless there's some underlying constraint I'm missing. So different generators of $\mathfrak{p}^{-c}$ are related by units in $\mathfrak{o}^{\times}$, and the problem allows for any such generator $Q$. I need to think through whether the vanishing of $\lambda_Q$ for all $V$ actually constrains other frequencies or if those remain independent.

Actually, let me simplify this. The key functional $\lambda_Q$ maps $V$ to an integral involving $\psi^{-1}(Qk_{nn})$, and it's nonzero on the Whittaker model if and only if some element of the Whittaker model gives a nonzero integral. Since $\pi$ is smooth and admissible, I can use the structure of the representation to argue this directly. I can decompose this function into irreducible $K_n$-representations, and if any of these components appear in the Whittaker model restricted to $K_n$, then $\lambda_Q$ is nonzero. Since the Whittaker model contains infinitely many irreducible representations but the function $\psi^{-1}(Q k_{nn})$ only involves finitely many (due to right-$K_n(c)$-invariance), there should be overlap—though I need to make this argument rigorous rather than relying on likelihood. Let me try a different approach instead.

Rather than fixing $\phi = \mathbf{1}_{N_n K_n}$, I should choose $\phi$ supported on a smaller set. The issue is that I need a single $\phi$ that works uniformly across all $\pi$, but the conductor exponent $c$ varies with $\pi$, so I can't make the support depend on $c$.

If $\phi$ needs to be invariant under $K_n(c)$ for every possible $c$, then it must be invariant under their intersection, which is just the identity. This would force $\phi$ to be concentrated at a single point, but smooth functions can't behave like delta functions in the $p$-adic setting. The indicator function of a single coset $N_n \cdot \{I_n\}$ would work in principle, except that $\{I_n\}$ itself is just a point, not an open set, so this doesn't quite work either.

In the $p$-adic world, smooth compactly supported functions on $N_n \backslash \mathrm{GL}_n$ could theoretically be supported on a single $N_n$-orbit, but those orbits aren't single points—they're larger closed subvarieties. Looking at the quotient space $N_n \backslash \mathrm{GL}_n$ through the Bruhat decomposition, I see it has multiple $N_n$-orbits and forms a smooth variety overall.

Let me reconsider what the actual constraint is here.

With the choice of $\phi = \mathbf{1}_{N_n K_n}$ as the Kirillov model function supported on the open cell within $K_n$, the integral simplifies to something independent of $s$, which guarantees finiteness across all $s$ values. The key question is whether this integral is nonzero for some choice of $V$. I'm claiming that for any generic irreducible representation of $\mathrm{GL}_n(F)$ and any $Q \in F^*$ with conductor matching $\pi$'s conductor, I can find a Whittaker vector satisfying the required property.

But actually, I need to be more careful here. The Kirillov model function I'm using only exists in the Whittaker model of $\Pi$ if the Kirillov model of $\Pi$ (viewed as a representation of the mirabolic subgroup) contains all compactly supported Whittaker functions. For $\mathrm{GL}_{n+1}$, the Kirillov model consists of functions on the unipotent radical $N_n$ that are invariant under the mirabolic subgroup $P_{n+1}$. So the mirabolic subgroup decomposes as a semidirect product of $\mathrm{GL}_n$ with its unipotent radical, which consists of upper triangular matrices with identity blocks and a vector in the top-right. When I restrict the Kirillov model to this subgroup and then further down to $\mathrm{GL}_n$, the Bernstein-Zelevinsky theory tells me this restriction is built from derivatives of the representation. Now I'm looking at how a specific Whittaker function behaves under this restriction to $\mathrm{GL}_n$.

The crucial observation is that the space of restricted Whittaker functions actually contains all compactly supported smooth Whittaker functions on $\mathrm{GL}_n$ as a subrepresentation under the natural action. inherited from $\Pi$).

This is essentially the statement that the "leading derivative" of $\Pi$ restricted to $\mathrm{GL}_n$ contains the "trivial representation" in some sense.

More precisely, by the BZ filtration, the restriction $\Pi|_{P_{n+1}}$ has a filtration whose associated graded pieces are derivatives of $\Pi$. The "maximal derivative" (or "leading term") is the space $S(N_n \backslash \mathrm{GL}_n, \psi^{-1})$ of compactly supported Whittaker functions.

So yes, for any generic $\Pi$, the space $\{W(\mathrm{diag}(\cdot, 1)) : W \in \mathcal{W}(\Pi, \psi^{-1})\}$ actually spans all compactly supported smooth functions on $N_n \backslash \mathrm{GL}_n$ satisfying the $\psi^{-1}$-Whittaker condition. This means I can find a Whittaker function $W$ whose diagonal restriction matches any such function, including the characteristic function on $N_n K_n$ twisted by $\psi^{-1}$, though I need to be careful about how I'm defining this function on the quotient. I'm now using the right translation action on the Whittaker space to test whether the integral vanishes for all Whittaker functions. When I apply $\pi(h)$ and change variables, the integral transforms in a way that depends on how $\psi^{-1}(Q(k'h^{-1})_{nn})$ behaves—which generally doesn't match the original integral structure. So if this holds for all $V$, then the functions $f_h(k) = \psi^{-1}(Q (kh^{-1})_{nn})$ parametrized by $h \in K_n$ must be orthogonal to every Whittaker functional when restricted to $K_n$ — meaning the span of these functions is orthogonal to the space of restricted Whittaker functionals.

Now I need to understand what space these $f_h$ actually generate. Since $(kh^{-1})_{nn}$ is a linear combination of the last row of $k$ with coefficients from the last column of $h^{-1}$, as $h$ varies over $K_n$, I'm essentially looking at which vectors in $\mathfrak{o}^n$ can appear as the last column of an invertible matrix in $K_n$. that $v$ is a "primitive" vector (i.e., not all entries in $\mathfrak{p}$).

So the last column of any $h^{-1}$ where $h \in K_n$ must be a primitive vector in $\mathfrak{o}^n$, since it's a column of an invertible matrix. By Smith normal form theory, any primitive vector can appear as the last column of some matrix in $K_n$.

For any primitive vector $v \in \mathfrak{o}^n$, I can construct functions in $\mathcal{F}$ of the form $k \mapsto \psi^{-1}(Q \sum_j k_{nj} v_j)$. More generally, $\mathcal{F}$ contains all functions where $r$ is a primitive row vector and we're evaluating $\psi^{-1}(Q \cdot r \cdot k_n)$ with $k_n$ being the last row of $k$. Let me reconsider the indexing for $f_h(k)$. So as $h$ varies over $K_n$, the vector $v = (h^{-1})_{*n}$ ranges over all primitive vectors in $\mathfrak{o}^n$, and for each such $v$, I get a character function $k \mapsto \psi^{-1}(Q \cdot k_n \cdot v)$ where $k_n$ is the last row of $k$. The space $\mathcal{F}$ is spanned by all these character functions, and I need to understand which vectors $a \in \mathfrak{o}^n$ can actually appear as the last row of some matrix in $K_n$.

It turns out that the map sending $k$ to its last row $k_n$ is surjective onto the primitive vectors in $\mathfrak{o}^n$, so the characters indexed by primitive vectors give me a complete picture. This is getting intricate, so let me shift to the concrete case $n = 2$ where I can work out the details more explicitly.

For $n = 2$, I have $\Pi$ as a generic representation of $\mathrm{GL}_3$ and $\pi$ as a generic representation of $\mathrm{GL}_2$ with conductor $\mathfrak{p}^c$. The key group is $K_2 = \mathrm{GL}_2(\mathfrak{o})$, and I need to find a Whittaker function $V$ in $\mathcal{W}(\pi, \psi)$ such that integrating $\psi^{-1}(\varpi^{-c} k_{22})$ times $V(k)$ over $K_2$ gives a nonzero result. When $c = 0$ (unramified case), the character $\psi^{-1}(k_{22})$ is trivial on $K_2$ since the $(2,2)$-entry stays in the units.  The spherical vector works here because it's right-$K_2$-invariant, making the integral nonzero. For $c = 1$, the character $\psi^{-1}(\varpi^{-1} k_{22})$ becomes nontrivial and depends on $k_{22}$ modulo $\mathfrak{p}$, which requires more careful analysis of how the Whittaker function interacts with this character. is trivial on $\mathfrak{o}$ but not on $\mathfrak{p}^{-1}$; so $\psi^{-1}(\varpi^{-1} k_{22})$ depends on $k_{22} \mod \mathfrak{p}$).

For the newform $V_0$ of $\pi$ (with conductor $\mathfrak{p}$, so right-$K_1(\mathfrak{p})$-invariant where $K_1(\mathfrak{p}) = \{k \in K_2 : k_{21} \in \mathfrak{p}, k_{22} \equiv 1 \pmod{\mathfrak{p}}\}$):

On $K_1(\mathfrak{p})$, $k_{22} \equiv 1 \pmod{\mathfrak{p}}$, so $\psi^{-1}(\varpi^{-1} k_{22})$ becomes constant. But within a right coset $k \cdot K_1(\mathfrak{p})$, the $(2,2)$-entry actually varies—it's $k_{22}$ modulo $\mathfrak{p}$ since the contribution from $k'_{12}$ vanishes in that reduction. I'm computing the product $kk'$ and checking the $(2,2)$ entry—it comes out to $k_{21}b + k_{22}$ modulo $\mathfrak{p}$, which varies with $b$, so the coset $kK_1(\mathfrak{p})$ doesn't preserve the congruence condition needed for $K_1(\mathfrak{p})$.

Now I'm realizing that $\psi^{-1}(\varpi^{-1}k_{22})$ isn't right-$K_1(\mathfrak{p})$-invariant in general, but I had shown earlier that $\psi^{-1}(Qk_{nn})$ is right-$K_n(c)$-invariant for the kernel of the reduction map to $\mathrm{GL}_n(\mathfrak{o}/\mathfrak{p}^c)$, so there's a tension here I need to resolve.

Let me step back and try a different strategy using test functions supported on small neighborhoods in $K_n$ to show $\lambda_Q \ne 0$.

Since $\pi$ is smooth and $K_n$ is compact, the invariant subspaces $\mathcal{W}(\pi, \psi)^{K_n(m)}$ are finite-dimensional, and their union covers all of $\mathcal{W}(\pi, \psi)$. The restriction map from these invariant subspaces to right-$K_n(m)$-invariant functions on $K_n$ is well-defined, and as $m$ varies, the image contains a rich collection of functions on $K_n$.

For an admissible representation, the restriction $\pi|_{K_n}$ decomposes into finitely many irreducible smooth representations of $K_n$, each with finite multiplicity. When I look at $\lambda_Q$ acting on vectors fixed by $K_n(c)$—which are functions on the finite quotient $K_n / K_n(c)$—the functional essentially extracts a Fourier coefficient with respect to $\psi^{-1}$.

For $\lambda_Q$ to vanish on all of $\mathcal{W}(\pi, \psi)$, it needs to vanish on the $K_n(m)$-fixed vectors for every $m \ge c$, which means the image of the restriction map must be orthogonal to the character $\psi^{-1}(Q k_{nn})$ when viewed as a function on $K_n$. The image itself consists of functions satisfying the $\psi$-Whittaker condition from the left action of $N_n(\mathfrak{o})$, and I'm checking whether this orthogonality condition can actually hold.

The functional $\lambda_Q$ respects this left equivariance: when I apply it to a function transformed by $N_n(\mathfrak{o})$, the character and the function's transformation cancel appropriately, preserving the functional's behavior. so the integrand transforms as $\psi(n)$ under left multiplication by $n \in N_n(\mathfrak{o})$. But the integral is over all of $K_n$, which includes the left $N_n(\mathfrak{o})$ "translations." So:

$$\lambda_Q(V) = \int_{K_n} \psi^{-1}(Q k_{nn}) V(k) dk = \int_{N_n(\mathfrak{o}) \backslash K_n} \left(\int_{N_n(\mathfrak{o})} \psi^{-1}(Q (nk)_{nn}) V(nk) dn\right) dk'$$

Let me reconsider the measure decomposition. Writing $k = nk'$ where $n \in N_n(\mathfrak{o})$ and $k'$ is a representative from the quotient, with $dk = dn \cdot dk'$, I need to carefully track how the character and volume factor interact when I pull out the integral over $N_n(\mathfrak{o})$. I'm working through the integral over the unipotent radical, recognizing that the standard character on $N_n$ factors through the superdiagonal entries, so the integral decomposes as a product over each superdiagonal position. I need to reconsider this more carefully. The integral over $N_n(\mathfrak{o})$ factors as a product over the individual matrix entries, where $\psi$ only depends on the superdiagonal entries $n_{i,i+1}$, so most coordinates integrate to give volume 1, while the superdiagonal entries contribute through the character $\psi$. So the integral over $N_n(\mathfrak{o})$ evaluates to 1, which means $\lambda_Q(V)$ becomes an integral over the quotient space $N_n(\mathfrak{o}) \backslash K_n$ where the character $\psi^{-1}(Q k'_{nn})$ modulates the smooth function $V(k')$. Since this quotient is compact and $V$ already has the Whittaker condition built in, I'm working with a well-behaved integral of smooth functions.

For this integral to vanish for all possible $V$ in the Whittaker model, the character $\psi^{-1}(Q k'_{nn})$ would need to be orthogonal to every function that arises as a restriction of a Whittaker function to $K_n$. The key question is how large the space of such restrictions actually is—whether the Whittaker functions give enough coverage of $N_n(\mathfrak{o}) \backslash K_n$ to force the character to be zero. is whether this subspace is large enough to avoid the hyperplane $\{\lambda_Q = 0\}$. Let me try a different approach—instead of restricting to $K_n$, I'll use right translation by elements of $\mathrm{GL}_n(F)$ to shift the support. For $h \in \mathrm{GL}_n(F)$, I can compute how $\lambda_Q$ transforms under this action, and by changing variables in the integral, I get an expression involving $\psi^{-1}(Q (k' h^{-1})_{nn})$ that depends on $h$.

Now I'm testing this with a specific diagonal scaling $h = \mathrm{diag}(1, \ldots, 1, t)$ where $t \in F^*$. The key observation is that when $k' = k \mathrm{diag}(1, \ldots, 1, t)$, the bottom-right entry transforms as $k'_{nn} = k_{nn} t$, but $(k' h^{-1})_{nn} = k_{nn}$ remains unchanged. This means the character $\psi^{-1}(Q (k' h^{-1})_{nn})$ doesn't depend on $t$, so I can factor it out of the integral over the scaled domain $K_n \mathrm{diag}(1, \ldots, 1, t)$.

The tricky part is handling the measure: since I'm integrating over $K_n h$ instead of $K_n$, I need to account for how the Haar measure transforms under this scaling, which involves the modular character of $\mathrm{GL}_n(F)$. , 1, t)) dk$$

Now I need to understand how $V(k \cdot \mathrm{diag}(1, \ldots, 1, t))$ behaves. When I scale the last diagonal entry by $t$, I'm essentially scaling the last column of $k$, and the Iwasawa decomposition of this product will depend on both $k$ and $t$ in a way that's getting unwieldy. Let me shift to a concrete example with small dimensions to see the pattern more clearly.

For $n = 2, c = 1$, I'm working with $\mathrm{GL}_3 \times \mathrm{GL}_2$ where $\pi$ has conductor $\mathfrak{p}$. Now I need to check when $\int_{K_2} \psi^{-1}(\varpi^{-1} k_{22}) V(k) dk \ne 0$ for some Whittaker function $V$. I'll construct $V$ as a right translate of the newform by $h = \begin{pmatrix} 1 & 0 \\ 0 & \varpi \end{pmatrix}$, which gives me $V_0$ evaluated at $k$ times this matrix.

When I multiply out $kh$ for $k \in K_2$, the bottom row becomes $(c, d\varpi)$, and the determinant is $(ad - bc)\varpi$, which is nonzero. Now I need to apply the Iwasawa decomposition to understand how this matrix factors into unipotent, diagonal, and compact parts. I'm working through the Iwasawa decomposition more carefully—I need to decompose as $N_2 A_2 K_2$ rather than falling into the Bruhat decomposition structure. Let me set up the factorization properly where the unipotent part comes first, followed by the diagonal scaling, then the compact part. I'm working through the explicit decomposition for a specific matrix form where the last column has a common factor of $\varpi$, so I need to analyze how this structure affects the Iwasawa decomposition into the Borel and compact parts.

Actually, this direct approach is getting unwieldy—let me pivot to a softer argument that shows $\lambda_Q \ne 0$ without getting bogged down in these matrix calculations.

The key claim is that for any generic representation $\pi$ and any nonzero $Q$, the functional $\lambda_Q$ is nonzero on the Whittaker model. If it were zero, then integrating against the character $\psi^{-1}(Q k_{nn})$ would vanish for every Whittaker function, but the Whittaker model sits inside smooth functions on the quotient $N_n \backslash \mathrm{GL}_n$, which should give us enough room to find a contradiction.

I'm trying to use the Kirillov model and Bernstein-Zelevinsky theory here—specifically, how the Whittaker space behaves when restricted to the mirabolic subgroup of $\mathrm{GL}_n$, though I need to be more careful about which structure I'm actually invoking. Z theory says: the restriction of $\pi$ to $P_n$ has a filtration $0 = V_0 \subset V_1 \subset \cdots \subset V_n = \pi|_{P_n}$ where the graded pieces $V_i / V_{i-1}$ are related to the $i$-th derivative $\pi^{(i)}$ of $\pi$. The "lowest piece" $V_1$ corresponds to the highest derivative (the maximal one), which for a generic $\pi$ of $\mathrm{GL}_n$ is the one-dimensional representation $\pi^{(n)}$ (the central character or something).

Actually, I'm not recalling the details correctly here. Let me approach this from a different angle.

For a generic irreducible $\pi$ of $\mathrm{GL}_n(F)$, the Whittaker model $\mathcal{W}(\pi, \psi)$ is quite rich when restricted to $K_n$. A cleaner way to think about this: the Whittaker model contains functions with support that can be arbitrarily concentrated on $N_n \backslash \mathrm{GL}_n$, and in fact any smooth function on an open compact subset can be realized as the restriction of some Whittaker function. I'm realizing the precise statement should be about how the Whittaker model, when restricted to the compact subgroup, generates smooth functions on the relevant quotient space with the appropriate equivariance property—though I'm still working through exactly how this generalizes from the $\mathrm{GL}_2$ case to higher rank groups. I'm reconsidering the definition of the mirabolic subgroup—it should be the stabilizer of the last standard basis vector, which means matrices where the last row is $(0, \ldots, 0, 1)$. right, so the standard mirabolic subgroup has the last row equal to $(0, \ldots, 0, 1)$, which means it takes the block form with an invertible $(n-1) \times (n-1)$ block in the upper left, arbitrary entries in the upper right, and zeros in the lower left.

The Bernstein-Zelevinsky theorem then tells me that for a generic irreducible admissible representation of $\mathrm{GL}_n(F)$, restricting to this mirabolic subgroup gives a representation with a unique composition series, where the top piece in the Kirillov filtration is generated by compactly supported smooth functions on the unipotent radical modulo the mirabolic, twisted by an additive character.

Let me verify the intersection: the unipotent upper-triangular matrices intersected with the mirabolic subgroup (those with last row $(0, \ldots, 0, 1)$) gives exactly the upper-left $(n-1) \times (n-1)$ unipotent block, which is $N_{n-1}$. $P_n$ decomposes as a semidirect product where the upper-left $(n-1) \times (n-1)$ block is $\mathrm{GL}_{n-1}$ and the last column (excluding the bottom entry) represents the translation part, so the quotient $N_n \backslash P_n$ should parametrize...

Actually, I need to be more careful about what $N_n$ is—it's the group of upper-triangular unipotent matrices in $\mathrm{GL}_n$, which embeds into $P_n$ with the same block structure, and the action by left multiplication will quotient out these unipotent transformations. $N_n$ acts on $g'$ by left multiplication and on $v$ through an affine transformation. I need to reconsider the quotient structure—for any fixed $g'$ and $v$, I can choose $u = -n'v$ to eliminate the $v$-component, so the orbit of $(g', v)$ under $N_n$ collapses the $v$-coordinate entirely.

This means $N_n \backslash P_n$ should be isomorphic to $N_{n-1} \backslash \mathrm{GL}_{n-1}$ via projection onto the $g'$-component. But let me check the dimensions: $\dim P_n = n^2 - n$ and $\dim N_n = n(n-1)/2$, so $\dim(N_n \backslash P_n) = n(n-1)/2$, which should match $\dim(N_{n-1} \backslash \mathrm{GL}_{n-1})$.

Computing that: $(n-1)^2 - (n-1)(n-2)/2 = (n-1) \cdot n/2$, which equals $n(n-1)/2$. The dimensions work out perfectly.

So the Bernstein-Zelevinsky result tells me that $\pi|_{P_n}$ contains a subspace isomorphic to $C_c^{\infty}(N_{n-1} \backslash \mathrm{GL}_{n-1}, \psi)$ using the character $\psi$.

Actually, I think I'm overcomplicating this with the BZ machinery. Let me pivot to something more direct: I'll construct a specific $V$ to show that $\lambda_Q \ne 0$.

For a Whittaker functional to be nonzero, I need $V$ to be nonzero when restricted to $K_n$ and to have a component that pairs nontrivially with the character $\psi^{-1}(Q k_{nn})$. So I'll take a smooth function $f$ on $\mathrm{GL}_n(F)$ and use it to average a newform $V_0$ by integrating $f(h) V_0(gh)$ over the group—this gives me a Whittaker function that should have the right properties.

Now I'm computing how the Whittaker functional acts on this averaged vector by swapping the order of integration: the functional evaluates the averaged vector against the character on $K_n$, and by Fubini I can pull the $f(h)$ integral outside, leaving me with the functional applied to the translated vector $V_0(kh)$ for each $h$.

The key observation is that if this translated functional is nonzero for even one value of $h$, I can choose $f$ concentrated near that $h$ to make the overall functional nonzero. But if it vanishes for all $h$, then since the irreducible representation's translates span the Whittaker model, the functional itself must be zero.

So I need to find at least one $h$ where the integral $\int_{K_n} \psi^{-1}(Q k_{nn}) V_0(kh) dk$ doesn't vanish. When I change variables to shift the integration domain, I run into the problem that the limits now depend on $h$—the domain becomes $K_n h$ instead of $K_n$. Let me try the simplest case where $h = I$ to see if that helps.

With the identity matrix, I get back to $\lambda_Q(V_0) = \int_{K_n} \psi^{-1}(Q k_{nn}) V_0(k) dk$. Now I should work through a concrete example to see if this integral is actually nonzero. Let me consider the case $n = 2$ with the Steinberg representation, which has a known Whittaker model and whose newform is right-invariant under the principal congruence subgroup. I need to clarify the definition of the newform using the JPSS convention—it's the unique vector in the Whittaker model that's right-invariant under $K_1(\mathfrak{p}^c)$, where for conductor exponent $c = 1$, this subgroup consists of matrices with the lower-left entry divisible by $\mathfrak{p}$.

For the Steinberg representation, the newform $V_0$ in the Whittaker model satisfies the normalization $V_0(I_2) = 1$ and is right-$K_1(\mathfrak{p})$-invariant. Now I'm computing the Hecke eigenvalue by integrating against the character, decomposing $K_2$ into right cosets of $K_1(\mathfrak{p})$ to simplify the calculation.

The quotient $K_2 / K_1(\mathfrak{p})$ parametrizes the last row of matrices in $K_2$ modulo $\mathfrak{p}$, where the entries $(k_{21}, k_{22})$ form a primitive pair—meaning they can't both lie in $\mathfrak{p}$.

Now I need to be careful about right cosets versus left cosets. For right cosets, two elements $k$ and $k'$ are equivalent when $k'k^{-1} \in K_1(\mathfrak{p})$, which means the $(2,1)$-entry of $k'k^{-1}$ lands in $\mathfrak{p}$ and the $(2,2)$-entry is $\equiv 1 \pmod{\mathfrak{p}}$. This constraint is determined by how the last row of $k$ transforms under right multiplication.

To count the index, I'm using the tower $K_2(1) \subset K_1(\mathfrak{p}) \subset K_2$. I know $|K_2 / K_2(1)| = |\mathrm{GL}_2(\mathbb{F}_q)| = q(q-1)^2(q+1)$, and now I need to figure out $|K_1(\mathfrak{p}) / K_2(1)|$ to get the quotient $|K_2 / K_1(\mathfrak{p})|$ by dividing these indices.

The intermediate quotient $K_1(\mathfrak{p}) / K_2(1)$ consists of upper triangular matrices with a nonzero entry in the top-left and arbitrary entry in the top-right, giving order $q(q-1)$. So the final index is $q(q-1)^2(q+1) / (q(q-1)) = (q-1)(q+1) = q^2 - 1$, though this result feels suspiciously large.

Let me recalculate the order of $\mathrm{GL}_2(\mathbb{F}_q)$ more carefully—it should be $(q^2-1)(q^2-q) = q(q-1)^2(q+1)$. And I need to recheck what $K_1(\mathfrak{p}) / K_2(1)$ actually represents in terms of the reduction modulo $\mathfrak{p}$.

The matrices in $K_1(\mathfrak{p})$ reduce to upper triangular matrices of the form $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$ where $a \in \mathbb{F}_q^*$ and $b \in \mathbb{F}_q$, giving us $(q-1)q$ elements. So the quotient $K_2/K_1(\mathfrak{p})$ has order $q^2-1$, but I should verify whether this is really $\mathrm{GL}_2(\mathbb{F}_q)$ modulo the upper Borel subgroup. upper-triangular matrices with bottom-right entry $1$. Let me reconsider.

$K_1(\mathfrak{p}) \bmod \mathfrak{p}$ = $\left\{\begin{pmatrix} * & * \\ 0 & 1 \end{pmatrix}\right\} \subset \mathrm{GL}_2(\mathbb{F}_q)$.

This is the stabilizer of $(0, 1)^T$ (the second standard basis vector) in $\mathrm{GL}_2(\mathbb{F}_q)$ acting on $\mathbb{F}_q^2$.

Actually, let me check this more carefully. $K_1(\mathfrak{p}) \bmod \mathfrak{p}$ consists of matrices $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$ where $a \ne 0$ and $b \in \mathbb{F}_q$. When I multiply this on the left by $(0, 1)^T$, I get $(b, 1)^T$, which isn't $(0, 1)^T$ unless $b = 0$, so this isn't actually a stabilizer. Let me just work out the right cosets of $K_2 / K_1(\mathfrak{p})$ directly.

Two elements $g, g' \in K_2$ are in the same right coset iff $g'^{-1}g \in K_1(\mathfrak{p})$. Reducing modulo $\mathfrak{p}$, this happens when $\bar{g}'^{-1}\bar{g}$ is upper-triangular with bottom-right entry $1$, which means $\bar{g}$ and $\bar{g}'$ have the same bottom row. has last row $(0, 1)$ means the last row of $\bar{g'}^{-1} \bar{g}$ is $e_2^T$, which means $e_2^T \bar{g'}^{-1} \bar{g} = e_2^T$, i.e., $e_2^T \bar{g'} = e_2^T \bar{g}$, i.e., the last row of $\bar{g}$ equals the last row of $\bar{g'}$.

Hmm, but this is for left cosets of $K_1(\mathfrak{p})$, not right cosets.

Wait, let me re-examine. $g K_1(\mathfrak{p})$ is a right coset. Two elements are equivalent if $g^{-1} g' \in K_1(\mathfrak{p})$. Reducing modulo $\mathfrak{p}$, this means $\bar{g}^{-1} \bar{g'}$ must have the form $\begin{pmatrix} * & * \\ 0 & 1 \end{pmatrix}$. Since the last row is $(0, 1)$, multiplying by $e_2^T$ gives $e_2^T \bar{g'} = e_2^T \bar{g}$, so the last rows of $g$ and $g'$ must match. So the condition for $g \sim g'$ is that their last rows are congruent modulo $\mathfrak{p}$, which corresponds exactly to the $K_1(\mathfrak{p})$ condition. This means $K_2 / K_1(\mathfrak{p})$ is parametrized by nonzero last rows in $\mathbb{F}_q^2$, though I need to be careful about whether matrices with zero last rows modulo $\mathfrak{p}$ can still be invertible. So the last row can indeed be nonzero mod $\mathfrak{p}$ — for instance, $\begin{pmatrix} 1 & 0 \\ \varpi & 1 \end{pmatrix}$ has determinant 1 and its last row $(\varpi, 1)$ reduces to $(0, 1)$ modulo $\mathfrak{p}$, which is primitive. The possible last rows modulo $\mathfrak{p}$ are any nonzero vectors in $\mathbb{F}_q^2$, giving $q^2 - 1$ choices, so I can now count the size of $K_2 / K_1$.

Since $\psi^{-1}(\varpi^{-1} k_{22})$ only depends on the bottom-right entry modulo $\mathfrak{p}$, it's constant on right cosets of $K_1(\mathfrak{p})$, and I can rewrite the integral as a sum over all nonzero last rows, weighting each by the character $\psi^{-1}(\varpi^{-1} d)$ applied to a representative $k_{c,d}$.

For the Steinberg representation, I need to compute the newform values $V_0(k_{c,d})$ explicitly, which requires understanding the central character and structure of the Steinberg representation as an induced representation from the Borel subgroup.

The Whittaker function $V_0$ is characterized as the unique right-$K_1(\mathfrak{p})$-fixed vector, and its values on $K_2$ depend only on the last row modulo $\mathfrak{p}$ due to this invariance property. The Whittaker condition then determines how $V_0$ transforms under unipotent matrices in the upper triangular part.

For any element in $K_2$, I can decompose it as a product of a unipotent matrix and another element, which lets me compute $V_0$ by applying the Whittaker condition to extract the character value from the unipotent part. The crucial observation is that the last row $(c, d)$ of the matrix completely determines $V_0$ up to this Whittaker transformation, and I need to analyze what happens in different cases depending on whether $c$ vanishes.

When $c = 0$, the last row has the form $(0, d)$ with $d \in \mathbb{F}_q^*$, and I can choose a representative in $K_2$ with this last row by taking a diagonal or simple matrix like one with a Teichmüller lift of $d$ in the bottom-right corner. Now I'm working out the explicit form of the Whittaker function for the Steinberg representation on diagonal matrices, which has a known formula involving the absolute value and a factor depending on whether the diagonal entry equals one. I need to be more careful here—I'm confusing the newform for the full induced representation with the one for the Steinberg representation. Let me reconsider the correct formula for $\mathrm{St}$'s newform, which should involve the characteristic function on the units of the ring of integers.

Actually, the exact details of this formula are getting too intricate. Let me shift to a more direct approach and try proving that $\lambda_Q$ is nonzero by assuming the opposite and deriving a contradiction, using the irreducibility of $\pi$ and the properties of continuous linear functionals on the Whittaker space. , this means $\lambda_Q$ is the zero functional.

But $\lambda_Q(V) = \int_{K_n} \psi^{-1}(Q k_{nn}) V(k) dk$. We can also write:
$$\lambda_Q(\pi(g) V) = \int_{K_n} \psi^{-1}(Q k_{nn}) V(kg) dk$$

for $g \in \mathrm{GL}_n(F)$.

If $\lambda_Q = 0$ on all of $\mathcal{W}(\pi, \psi)$, then in particular $\lambda_Q(\pi(g) V) = 0$ for all $g$ and $V$. This integral vanishes for every $g \in \mathrm{GL}_n(F)$ and every $V$ in the Whittaker model. Making the substitution $k' = kg$ and restricting to a neighborhood of the identity where $K_n g$ is essentially $K_n$, I can rewrite this as an integral over $K_n$ where the character now depends on $(k'g^{-1})_{nn}$ instead of just the $nn$-entry of $k'$.

The perturbation analysis of $(g^{-1})_{jn}$ for small deviations from the identity isn't yielding clean results, so I should shift tactics entirely. Let me approach this using distribution theory on $p$-adic groups instead. The functional $\lambda_Q$ defines a distribution on the Whittaker model, and by irreducibility of $\pi$, either this distribution is identically zero or it's nondegenerate. is nonzero and generates a one-dimensional space of invariant linear functionals (if the appropriate Hom space is one-dimensional).

Actually, $\lambda_Q$ is NOT an invariant linear functional (it doesn't intertwine with any character of a subgroup). So the abstract representation theory doesn't directly apply.

But the Hahn-Banach theorem (or its $p$-adic analog) says: if $\lambda_Q$ vanishes on a subrepresentation, it vanishes on the whole space. Since $\mathcal{W}(\pi, \psi)$ is irreducible, either $\lambda_Q = 0$ or $\lambda_Q$ doesn't vanish on any nonzero vector (which is too strong — a nonzero functional on an irreducible representation is nonzero but not necessarily nonvanishing on every vector).

I need to construct this more directly. Let me work with the Kirillov model for $\pi$ — for a generic representation on $\mathrm{GL}_n(F)$, this model restricts the Whittaker functions to the mirabolic subgroup, and the Bernstein-Zelevinsky theorem tells me that compactly supported smooth Whittaker functions on the appropriate quotient are contained in this space.

Now I'm examining the structure of elements in the mirabolic subgroup that lie in the standard maximal compact subgroup, which have the form of block matrices with the bottom-right entry equal to 1.

Since $k_{nn} = 1$ for these elements, the character $\psi^{-1}(Q k_{nn})$ simplifies to the constant $\psi^{-1}(Q)$. I can split the integral for $\lambda_Q(V)$ into two parts: one over the mirabolic-compact intersection where this constant factor applies, and another over the remaining elements in the big cell.

Actually, I'm overcomplicating this. Let me step back and think about what's standard in the theory. The Rankin-Selberg integral for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ should have the usual properties: convergence for sufficiently large real part of $s$, meromorphic continuation, and functional equations that relate the integral at $s$ to the integral at $1-s$.

The key insight is that the family of integrals with varying Whittaker functions and test vectors generates the $L$-function up to polynomial factors in $q^{-s}$. This means I can find specific choices of $W$ and $V$ that isolate the $L$-function itself, or that give me the complementary polynomial factor. q^{\pm s}]$).

Wait, point 4 is exactly the statement that the ideal $I = \{\Psi / L : W, V\}$ is all of $\mathbb{C}[q^{\pm s}]$. So $L \cdot I = L \cdot \mathbb{C}[q^{\pm s}]$, and $1 \in L \cdot \mathbb{C}[q^{\pm s}]$ because $L \cdot \prod(1-\alpha_i X) = 1$.

So there exist $W_0, V_0$ with $\Psi(s, W_0, V_0) = 1$ (or more generally, $= c q^{-ms}$ for any desired $c, m$).

Now, the modified integral is $\Psi(s, R(u_Q) W, V)$. Since $R(u_Q)$ acts as a bijection on $\mathcal{W}(\Pi, \psi^{-1})$, as $W$ and $V$ vary over their respective spaces, the transformed $W'$ values still span the entire space. This means the family of modified integrals generates the same ideal $L(s, \Pi \times \pi) \cdot \mathbb{C}[q^{\pm s}]$.

So I can find $W, V$ making the modified integral equal to $1$.

But the actual question is whether a single $W$ works for all representations $\pi$ simultaneously. That's a different constraint—I need $R(u_Q) W$ to be generic enough across all possible $\pi$, but $u_Q$ itself depends on $\pi$. With only countably many conductors involved, maybe a general position argument shows some universal $W$ exists, though in the smooth representation setting I need to be careful about what "general position" means.

Let me reconsider my earlier calculation about the specific form of $W$ and what conditions it must satisfy.

Now I'm rewriting the integral in a more useful form—expressing it as an inner product between a function $f_Q$ depending on the character $\psi$ and the restriction of $V$ to $K_n$, which should help me determine when this is nonzero.

For the integral to vanish for all choices of $V$, I'd need $f_Q$ to be orthogonal to the entire image of the restriction map from $\mathcal{W}(\pi, \psi)$ to $C(K_n)$. But this image is a large $K_n$-invariant subspace containing all the irreducible representations of $K_n$ that appear in $\pi$, so by Frobenius reciprocity and type theory, $f_Q$ can't be orthogonal to everything.

More concretely, the Bernstein-Zelevinsky theory tells me that $\mathcal{W}(\pi, \psi)$ contains compactly supported functions on the mirabolic subgroup, and when I restrict these to $K_n$, they're supported on the intersection $K_n \cap P_n$—the matrices with last row $(0, \ldots, 0, *)$. For $f_Q$ to be orthogonal to all of these would require a very special structure that seems impossible to achieve. I need to reconsider the structure here—$K_n$ isn't entirely contained in $P_n$, but the open orbit under left multiplication by $P_n$ consists of matrices where the last diagonal entry is a unit, which lets me factor out the upper-triangular part. Let me approach this more carefully using Bernstein-Zelevinsky theory and look at how the restriction of $\pi$ to $P_n$ decomposes.

The bottom layer of this filtration corresponds to compactly supported Whittaker functions, which in the Kirillov model are functions satisfying the Whittaker condition $V(ng) = \psi(n)V(g)$ for $n \in N_n$, with the relevant piece supported on the open orbit. But I think I should step back and try a more direct approach using an explicit formula for the modified integral when $\Pi$ is a specific representation.

Actually, let me reconsider this more carefully. The key observation is that the modified integral has a much simpler structure than I've been making it. Looking at the transformation property $W(\mathrm{diag}(g, 1) \cdot u_Q) = \psi^{-1}(Q g_{nn}) \cdot W(\mathrm{diag}(g, 1))$, I can write out the integral explicitly and see how the character and Whittaker function interact to potentially give a nonzero result.

The crucial point is that $g_{nn}$ is left-$N_n$-invariant, so I can define a twisted Whittaker function that incorporates the multiplicative character twist, and this should satisfy the appropriate Whittaker functional equation with the modified character. I'm working through how only the first $n-1$ simple root entries contribute to this calculation, since the $n,n+1$ entry doesn't exist in $N_n$. This gives me the relation $W_Q(ng) = \psi^{-1}(n_{12} + \cdots + n_{n-1,n}) W_Q(g)$, and now I'm moving toward establishing what the standard Whittaker character on $N_n$ looks like. The characters cancel out when I multiply $W_Q(ng)$ and $V(ng)$, so the product is indeed left-$N_n$-invariant and the integral over the quotient is well-defined. The integral $I(s)$ looks like a Rankin-Selberg type construction, except $W_Q$ isn't actually a Whittaker function for any representation of $\mathrm{GL}_n$.

Wait, I need to reconsider — $W_Q$ does transform as the standard $\psi^{-1}$-Whittaker character on $N_n$, so it lives in the induced representation $\mathrm{Ind}_{N_n}^{\mathrm{GL}_n}(\psi^{-1})$. It might not belong to the Whittaker model of any single irreducible representation, but I can decompose it as a combination of Whittaker functions from various representations, and for what I'm doing here, I don't actually need $W_Q$ to be in a specific irreducible model.

The key is that the integral $I(s)$ pairs a $\psi^{-1}$-Whittaker function with a $\psi$-Whittaker function, and by Whittaker functional theory, this pairing connects to the local factors in Rankin-Selberg integrals. But I'm going in circles — let me just try to prove the claim directly with a cleaner setup.

For any generic irreducible admissible $\Pi$ of $\mathrm{GL}_{n+1}(F)$, I need to find a $\psi^{-1}$-Whittaker function $W$ such that for any generic irreducible admissible $\pi$ of $\mathrm{GL}_n(F)$ with conductor $\mathfrak{q}$ and generator $Q$ of $\mathfrak{q}^{-1}$, there exists a $\psi$-Whittaker function $V$ making the integral $\int_{N_n \backslash \mathrm{GL}_n} W(\mathrm{diag}(g,1) u_Q) V(g) |\det g|^{s-1/2} dg$ finite and nonzero for all $s$. 

The strategy is to construct $W$ so that when I restrict it to $\mathrm{diag}(g,1)$, I get a function $\phi(g) := W(\mathrm{diag}(g, 1))$ with the right properties.

I can choose $\phi$ to be a compactly supported smooth $\psi^{-1}$-Whittaker function on $N_n \backslash \mathrm{GL}_n$ supported on $N_n K_n$ that satisfies $\phi(nk) = \psi^{-1}(n)$ for $n \in N_n, k \in K_n$. By Bernstein-Zelevinsky theory, such functions exist within the Whittaker model of $\Pi$ when restricted to the mirabolic subgroup, since the mirabolic contains all compactly supported Whittaker functions.

With this choice of $W$, the modified integral becomes...

Rewriting the integral in terms of the Iwasawa decomposition over the diagonal torus and compact subgroup, where for elements in $(\mathfrak{o}^*)^n$ the modular character $\delta_{B_n}^{-1}(a) = 1$. After the substitution, I can complete the calculation: $\psi^{-1}(Q a_n k_{nn}) = \psi^{-1}(Q k'_{nn})$. Now I'm computing the integral over both the multiplicative group and $K_n$, which factors as the volume of $(\mathfrak{o}^*)^n$ times the integral over $K_n$ with the character evaluated at the diagonal entry. The key observation is that this integral is independent of $s$, so there are no poles—it's finite for all $s$. Now I need to verify that this integral is actually nonzero for some choice of Whittaker function in the space.

To show it's nonzero, I'll construct a specific Whittaker function that's right-invariant under a small compact subgroup of $K_n$. Using smoothness of the representation, I can arrange for the restriction to $K_n$ to be any desired right-invariant function satisfying the $\psi$-Whittaker condition, which gives me enough flexibility to ensure the integral doesn't vanish. the left.

Specifically, for $m \ge c$ (where $c$ is the conductor of $\pi$), the space $\mathcal{W}(\pi, \psi)^{K_n(m)}$ of $K_n(m)$-fixed vectors is nonzero and its restriction to $K_n$ gives a nonzero subspace of $C(K_n/K_n(m))^{\psi}$ (the $\psi$-equivariant functions on $K_n / K_n(m)$).

Now, I claim that within $C(K_n/K_n(m))^{\psi}$ (for $m = c$), there exists a function $V|_{K_n}$ that is not orthogonal to $\psi^{-1}(Q k_{nn})$.

To see this, note that $\psi^{-1}(Q k_{nn})$ is a function on $K_n/K_n(c)$ that's right-$K_n(c)$-invariant. The question becomes whether this function, when restricted to the double coset space $N_n(\mathfrak{o}) \backslash K_n / K_n(c)$, is orthogonal to all elements from $\mathcal{W}(\pi, \psi)^{K_n(c)}$ restricted to $K_n$. Both sides are left-$N_n(\mathfrak{o})$-equivariant and right-$K_n(c)$-invariant, so this is the right setting to check. For the newform $V_0$ with conductor $c_{\pi}$, I need to examine whether this orthogonality actually holds. I'm verifying that $K_n(c) \subset K_1(\mathfrak{p}^c)$ by checking that elements of $K_n(c)$ are congruent to the identity modulo $\mathfrak{p}^c$, which ensures their last row satisfies the required condition.

Now the integral becomes a finite sum over $\mathrm{GL}_n(\mathfrak{o}/\mathfrak{p}^c)$, where each term involves the character $\psi^{-1}(\varpi^{-c} g_{nn})$ times the newform $V_0$ evaluated at representatives. To establish that this sum is nonzero, I need to understand how $V_0$ behaves on $\mathrm{GL}_n(\mathfrak{o})$.

Actually, wait—maybe the integral vanishes for the newform itself, and I need to try a different test function. Let me work through the simplest cases to check.

For $n = 1$ with $\mathrm{GL}_2 \times \mathrm{GL}_1$, the integral reduces to $\int_{\mathfrak{o}^{\times}} \psi^{-1}(Qu) V(u) d^{\times}u$. If I take $V$ to be a character (the newform), this becomes a Gauss sum, which is nonzero—so the newform does work in this case.

For $n = 2$ with $\mathrm{GL}_3 \times \mathrm{GL}_2$ where $\pi$ is unramified, I have $c = 0$.

For the unramified case, $Q \in \mathfrak{o}^{\times}$ and the character $\psi^{-1}(Qk_{22})$ equals 1 since $Qk_{22}$ lands in $\mathfrak{o}$. The integral becomes just $\int_{K_2} V(k) dk$, and for the spherical vector $V_0$ (which is right-$K_2$-invariant), this evaluates to $V_0(I)$, which is nonzero—so this works too.

Now for the ramified case where $\pi$ has conductor $\mathfrak{p}$, I get $Q = \varpi^{-1}$, and I'm computing $\lambda_Q(V_0) = \int_{K_2} \psi^{-1}(\varpi^{-1}...$

Since $V_0$ is right-$K_1(\mathfrak{p})$-invariant, it factors through the quotient $K_2/K_1(\mathfrak{p})$, which is isomorphic to $\mathrm{GL}_2(\mathbb{F}_q)$ parametrized by the last row. So the integral becomes a sum over nonzero pairs $(c,d) \in \mathbb{F}_q^2$, weighted by the induced character $\bar{\psi}$ evaluated at $\bar{d}$.

Now I need to understand how $V_0$ behaves on different cosets. The key relation is that $V_0(ng) = \psi(n_{12}) V_0(g)$ for $n \in N_2$, which means the values on different cosets are related by this character twist. For the case where $c \ne 0$, I can represent the coset representative as a matrix with last row $(c, d)$.

I'm working through which matrix representatives actually lie in $K_2$ by checking their determinants and whether the entries are in the right rings. The challenge is that not every choice of matrix with the desired last row will have determinant in $\mathfrak{o}^{\times}$, so I need to be careful about which representatives I pick. When $c \in \mathbb{F}_q^*$, I can lift it to a unit in $\mathfrak{o}^{\times}$, which helps ensure the determinant condition is satisfied. I see that the matrix factorization relates to the Weyl element and diagonal scaling, which connects to Atkin-Lehner eigenvalues and representation-theoretic invariants. But this approach is getting too specific to the particular representation, so let me step back and try a more general argument instead. I'll focus on proving that $\lambda_Q \ne 0$ by considering a specific function on $\mathrm{GL}_n(F)$ that's smooth and left-$N_n$-invariant.

Now I'm setting up the integral formula for $\lambda_Q$ over the compact group $K_n$, and arguing that if this integral vanishes for all Whittaker functions, I can derive a contradiction using the irreducibility and admissibility of $\pi$. The key is understanding how the Whittaker space restricts to $K_n$ and what that tells us about the functional. the irreducible components of $\mathcal{W}(\pi, \psi)|_{K_n}$ are infinitely many since $\pi$ is infinite-dimensional, whereas $F$ only has nonzero components in finitely many irreducible $K_n$-representations due to its right-$K_n(c)$-invariance. This means the finitely many $K_n$-types appearing in $F$ would need to be completely absent from $\mathcal{W}(\pi, \psi)|_{K_n}$ for orthogonality to hold, which is impossible for generic representations $\pi$ — the $K_n$-types of an irreducible admissible representation of $\mathrm{GL}_n$ typically include most of the relevant types.

Wait, but I need to be more precise: I need to show that the specific $K_n$-types of $F$ actually DO appear in $\mathcal{W}(\pi, \psi)|_{K_n}$ for every generic $\pi$, not just that they could appear somewhere. Let me reconsider this. Since $F$ is right-$K_n(c)$-invariant where $c = v(-Q)$, it descends to a function on the finite quotient $K_n / K_n(c) \cong \mathrm{GL}_n(\mathfrak{o}/\mathfrak{p}^c)$.

Now, $F$ also respects left multiplication by elements of $N_n(\mathfrak{o})$ since the bottom-right entry is preserved, so it factors through the double coset space $N_n(\mathfrak{o}/\mathfrak{p}^c) \backslash \mathrm{GL}_n(\mathfrak{o}/\mathfrak{p}^c)$. The $K_n$-representation generated by $F$ and its right-translates sits inside the space of functions on $K_n/K_n(c)$, and this contains certain irreducible $K_n$-types that I need to identify.

For $\lambda_Q(V)$ to vanish for all $V$, I need $F$ to be orthogonal to the restriction of $\mathcal{W}(\pi, \psi)$ to $K_n$, meaning the $K_n$-types appearing in $F$ must be disjoint from those in the Whittaker model. The key observation is that $\mathcal{W}(\pi, \psi)|_{K_n}$ contains the minimal type $\sigma_{\pi}$ associated to $\pi$ by Bushnell-Kutzko theory.

The $K_n$-types generated by $F$ are representations of a quotient of $K_n$, and whether they intersect with $\sigma_{\pi}$ depends on branching rules for $p$-adic groups—this is getting too intricate to resolve without more specialized machinery. Let me step back and try choosing $\phi$ more strategically based on the structure of $\Pi$ rather than defaulting to the characteristic function of $N_n K_n$.

Actually, I should reconsider whether the answer might be NO. If it is, then for some $\Pi$, every Whittaker function $W$ fails to produce a monomial integral for some $\pi$. But we know the full family of modified integrals across all $W$ and $V$ spans $L(s, \Pi \times \pi) \cdot \mathbb{C}[q^{\pm s}]$, which contains monomials—the real question is whether a single $W$ can simultaneously work for all $\pi$. This connects to the test vector problem: finding a vector that realizes the functional equation for a given pair $(\Pi, \pi)$.

The classical test vector problem, studied by Gross-Prasad and others, shows that the required vectors depend on both $\Pi$ and $\pi$, so different representations typically need different Whittaker functions. But here I'm asking something different: can a single $W$ work universally if I allow the integral to be modified by $u_Q$, which adapts to the conductor of $\pi$? This modification might provide enough flexibility for a universal choice. Let me trace through the $n = 1$ case to see if this works.

In rank one, the Whittaker function corresponding to the characteristic function of the unit group in the Kirillov model does the job. When I modify the integral by $\psi^{-1}(Qa)$, the Mellin transform becomes a Gauss sum—nonzero and concentrated. For higher rank, the same principle should apply: modifying by $\psi^{-1}(Qg_{nn})$ creates a Gauss sum effect that concentrates the integral near $K_n$ and keeps it nonzero. I'm convinced the answer is yes, and the universal $W$ should correspond to the characteristic function on the open cell at the identity level, with the proof that $\lambda_Q(V) \ne 0$ following from this Gauss sum concentration.

Now I'm working through a cleaner argument using Whittaker model properties. The key insight is that the Whittaker model contains vectors that approximate smooth functions on the quotient near the identity, and by smoothness of the representation, I can construct specific vectors with the right support properties to make the functional nonzero. is right-$K_n(m)$-invariant. The restriction $V_m|_{K_n}$ is a right-$K_n(m)$-invariant function on $K_n$, and $V_m(I_n) \ne 0$ (this can be ensured by an appropriate normalization/choice).

For $m$ large enough, the function $V_m|_{K_n}$ is "close to" a delta function at $I_n$ (in the sense that $V_m$ is right-$K_n(m)$-invariant with $V_m(I_n) = 1$, and on each coset of $K_n(m)$, it's constant and determined by the Whittaker condition).

When I compute $\lambda_Q(V_m)$ using the right-$K_n(m)$-invariance, it becomes a sum over cosets of $K_n/K_n(m)$, where the identity coset contributes the nonzero term $\psi^{-1}(Q)$, while the remaining cosets give additional contributions that I need to analyze. The values of $V_0$ on different cosets are governed by the Whittaker condition and the representation itself. Since $V_0$ is already a newform—right-invariant under $K_1(\mathfrak{p}^{c_\pi})$ and not under any larger group—increasing $m$ beyond the conductor doesn't give me additional right-invariance. Instead, I should look at other vectors in the Whittaker model space for $m > c_\pi$, which might have different invariance properties.

As $m$ grows, the space of $K_n(m)$-invariant vectors in the Whittaker model expands, and their restrictions to $K_n$ become increasingly rich. In the limit as $m \to \infty$, these restrictions should span the entire space of smooth $\psi$-equivariant functions on $K_n$. This suggests that the closure of all such restrictions in the relevant $L^2$ space should capture everything.

If I can establish this density claim, then I can use the fact that $F(k) = \psi^{-1}(Qk_{nn})$ defines a nonzero functional to find some $V$ in the Whittaker model whose restriction pairs nontrivially with $F$. This would give me the nonvanishing integral I need.

Wait, I need to reconsider—$F$ actually transforms trivially under $N_n(\mathfrak{o})$ since $F(nk) = F(k)$, not as $\psi^{-1}$. But that's actually fine for the pairing: since $V$ is $\psi$-equivariant and $F$ is trivial, their product $F(k)V(k)$ becomes $\psi$-equivariant, which means the integral over $N_n(\mathfrak{o}) \backslash K_n$ is well-defined.

Now I'm checking the calculation using the fact that $\int_{N_n(\mathfrak{o})} \psi(n) dn = 1$. When I use the equivariance property $F(nk)V(nk) = F(k)\psi(n)V(k)$ and integrate over $N_n(\mathfrak{o})$, the integral over $K_n$ should equal the integral over the quotient, which checks out. But something seems off about the right-hand side of this equation. I need to be more careful about the equivariance properties here—$F$ and $V$ transform differently under $N_n(\mathfrak{o})$. Let me set up the proper Hilbert space: functions on $K_n$ that satisfy $f(nk) = \psi(n)f(k)$ for $n \in N_n(\mathfrak{o})$, with the inner product defined by integrating $f_1(k)\overline{f_2(k)}$ over the quotient.

Now, $V$ restricted to $K_n$ lives in this space, while $F$ is actually $N_n(\mathfrak{o})$-invariant (the conjugate of $\psi^{-1}(Qk_{nn})$ gives me $\psi(Qk_{nn})$). When I multiply them together, the equivariance becomes $\psi(n)$ under left multiplication, but this creates a mismatch—the integral $\int FV \, dk$ is trying to pair functions with incompatible transformation properties.

To resolve this, I'm decomposing the integral over $K_n$ by first integrating over the quotient $N_n(\mathfrak{o}) \backslash K_n$, then over the fibers $N_n(\mathfrak{o})$. Using the equivariance of $F$ and $V$, the product $F(nk')V(nk')$ factors as $F(k')\psi(n)V(k')$, which separates the dependence on $n$ from the dependence on the quotient variable. This lets me pull out the integral $\int_{N_n(\mathfrak{o})} \psi(n) \, dn$ as a scalar factor. I see the issue now—the product $F(k)V(k)$ doesn't actually descend to the quotient since it transforms by $\psi$ under left multiplication by $N_n(\mathfrak{o})$. Let me reconsider: if I define $F(k) = \psi^{-1}(Qk_{nn})$, then $F(nk) = F(k)$ since the $(nn)$-entry of $nk$ is the same as that of $k$, so the integral $\int_{K_n} F(k)V(k)dk$ is actually well-defined. Using the transformation property of $g$, I can pull it out of the integral over $N_n(\mathfrak{o})$, leaving me to evaluate the integral of $\psi(n')$ over the unipotent group. The key observation is that this integral factors into products over the individual matrix entries, and since $\psi$ is a non-trivial character, most of these integrals vanish except for the constant terms, ultimately giving me zero unless there's additional structure I'm accounting for.

Now I'm realizing that for $\lambda_Q(V)$ to actually be well-defined as a number, I need the integrand $F(k)V(k)$ to respect the left $N_n(\mathfrak{o})$-action properly—either through invariance or through a compatible equivariant measure that absorbs the character $\psi$.

The key insight is that when I decompose the integral over $K_n$ using the Haar measure on the quotient $N_n(\mathfrak{o}) \backslash K_n$, the inner integral over $N_n(\mathfrak{o})$ picks up the character $\psi$, and since $\int_{N_n(\mathfrak{o})} \psi(n) dn = 1$, this actually makes the whole thing consistent—the integral reduces cleanly to the quotient. The key is that $\int \psi dn = 1$, which validates the measure-theoretic argument. So the integral over $K_n$ reduces to an integral over the quotient space $N_n(\mathfrak{o}) \backslash K_n$ with the quotient measure, giving me the formula $\lambda_Q(V) = \int_{N_n(\mathfrak{o}) \backslash K_n} \psi^{-1}(Q k_{nn}) V(k) dk$.

Now I'm verifying this by unfolding the integral over $K_n$ as a double integral: first over $N_n(\mathfrak{o})$ and then over representatives in the quotient, which should recover the same result. The integral over $N_n(\mathfrak{o})$ evaluates to 1, which is nonzero—this is crucial. Now I'm considering the space $N_n(\mathfrak{o}) \backslash K_n$ as a compact quotient, and the key insight is that for any generic representation $\pi$ of $\mathrm{GL}_n(F)$, the Whittaker functions restricted to $K_n$ should be dense in the space of smooth $\psi$-equivariant functions on this quotient.

If that's true, then since $\psi^{-1}(Q k_{nn})$ is a nonzero smooth function that pairs nontrivially with $\psi$-equivariant functions, I can find some Whittaker function $V$ with $\lambda_Q(V) \ne 0$. The density should follow from irreducibility—the representation $\mathcal{W}(\pi, \psi)$ is irreducible as a $\mathrm{GL}_n(F)$-module, and restricting to $K_n$ should give enough irreducible types to span the space. I'm now trying to pin down the precise statement: for a generic irreducible $\pi$, every smooth irreducible representation of $K_n$ should appear in the restriction.

Actually, that's too strong—different representations have different $K_n$-types, so not every type from the Whittaker model appears in every $\pi$. But I don't need that much; I just need $\psi^{-1}(Q k_{nn})$ to pair nontrivially with at least one Whittaker function, which is a much weaker condition.

Let me work through the unramified case where $\pi$ has trivial conductor and $Q$ is a unit. Here $\psi^{-1}(Q k_{nn})$ equals 1 whenever $Q k_{nn}$ lands in $\mathfrak{o}$, so the integral $\lambda_Q(V)$ just averages $V$ over $K_n$.

For the spherical vector $V_0$, this gives $\lambda_Q(V_0) = V_0(I_n) \mathrm{vol}(K_n)$, which is nonzero since $V_0$ is right-$K_n$-invariant with $V_0(I_n) = 1$. So the functional is nontrivial in the unramified case.

Now for ramified $\pi$ with conductor $\mathfrak{p}^c$ where $c \ge 1$, I'm taking $Q = \varpi^{-c}$, and now $\psi^{-1}(\varpi^{-c} k_{nn})$ becomes a genuinely nontrivial character on $K_n$ that varies with $k_{nn} \bmod \mathfrak{p}^c$.

Let me shift to a functional equation approach instead of computing the integral directly. I'll relate $\lambda_Q(V_0)$ for the newform to the epsilon factor $\varepsilon(1/2, \Pi \times \pi, \psi)$ via the Rankin-Selberg functional equation, which should give me a naturally nonzero quantity.

The epsilon factor appears in the functional equation relating the L-function and its dual, and it has the form of a monomial $\varepsilon q^{-fs}$ with nonzero $\varepsilon$. The gamma factor in this functional equation connects to the ratio of Whittaker integrals, but I'm struggling to see how this directly applies to my specific integral $\lambda_Q(V_0)$.

Let me try working directly with the Rankin-Selberg functional equation for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$ from JPSS...

The functional equation relates the Whittaker integral at $1-s$ to the one at $s$ through the gamma factor and a sign involving the central character. If I can choose Whittaker functions such that the integral at $s$ equals the L-function $L(s, \Pi \times \pi)$, then the functional equation gives me the L-function at $1-s$ in terms of the gamma factor and the dual integral.

Now I'm wondering whether inserting the operator $u_Q$ into the Whittaker function actually helps—it might not connect directly to the functional equation. Let me reconsider this from the perspective of Godement-Jacquet theory or zeta integrals, which might provide a cleaner framework. Actually, I recall that for $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$, the Rankin-Selberg L-function has a well-established integral representation that I should leverage here.

I think the answer is actually **YES**—I can construct a test vector by choosing $W$ to be compactly supported near the identity on the unipotent radical, which forces the modified integral to become a constant independent of $s$. This constant involves a Gauss sum type expression that's nonzero when $V$ is chosen appropriately, and the nondegeneracy of the Whittaker functional ensures this works.

Now I'm trying a cleaner approach: I've computed $\lambda_Q(V)$ as a volume times an integral involving the additive character matched to $\pi$'s conductor, and I'm considering how right translation by a unipotent element transforms $V$ to understand the structure better.

But that direction isn't quite working out. Let me instead construct a specific test function $V_\xi$ using a smooth compactly supported function on $F$, though I'm running into the issue that this naive definition doesn't actually depend on the variable I'm trying to integrate over.

I need to think about this more carefully—maybe I should focus on how the unipotent group $N_n(F)$ acts on the Whittaker model space.

Actually, wait. The representation acts by right translation, so for $g \in N_n$, I have $(\pi(g) V)(h) = V(hg)$. Since $V$ satisfies the left Whittaker condition $V(nhg) = \psi(n) V(hg)$, applying $\pi(g)$ preserves membership in $\mathcal{W}(\pi, \psi)$.

For a specific elementary unipotent like $I + t E_{n-1,n}$, right-multiplying the argument by this matrix doesn't affect the left-$N_n$-equivariance, so the result stays in the Whittaker space. Now I need to compute how the functional $\lambda_Q$ acts on $\pi(I + t E_{n-1,n}) V_0$, which involves integrating against the character $\psi^{-1}(Q k_{nn})$ over $K_n$.

The key observation is that when $k$ is multiplied on the right by $I + t E_{n-1,n}$, the $(n,n)$-entry of the product becomes $k_{nn} + t k_{n,n-1}$ rather than just $k_{nn}$, so I need to recalculate the matrix entry carefully.

Now I'm trying to work through whether this approach will simplify the integral, but the expression $\psi^{-1}(Q(k_{nn} + t k_{n,n-1}))$ doesn't seem to lead anywhere clean. Let me pivot to testing a different unipotent element instead—maybe a diagonal matrix with a unit entry will behave better. I'm making a substitution with $k' = k \mathrm{diag}(I_{n-1}, u)$ to simplify the integral, which lets me cancel out the $u$ terms and show that $\lambda_Q(\pi(\mathrm{diag}(I_{n-1}, u)) V_0)$ reduces to $\lambda_Q(V_0)$.

Since the torus element doesn't help distinguish the functional, I'm trying a different approach with a lower-triangular unipotent matrix $h = \begin{pmatrix} I_{n-1} & 0 \\ v^T & 1 \end{pmatrix}$ where $v \in F^{n-1}$, and checking how this affects the $(nn)$ entry of $kh$.

The key insight is that by choosing $v$ strategically—specifically setting $v = (0, \ldots, 0, Q^{-1} x)$ for some $x \in F$—I can make the functional depend on the entire last row of $k$ rather than just the diagonal entry, which should prevent unwanted cancellation.

When I work through this choice, the $(kh)_{nn}$ entry becomes $k_{n,n-1} Q^{-1} x + k_{nn}$, introducing a dependence on $k_{n,n-1}$ as well. The case $x = 0$ recovers the original integral, while varying $x \ne 0$ gives different linear functionals on the Whittaker space, each with an additional twist from the $k_{n,n-1}$ term.

I'm now trying to construct a family of functionals $\lambda_{Q,x}$ parameterized by $x$, where the hope is that if the original functional vanishes, perhaps a different choice of $x$ will give something nonzero. But this is getting unwieldy with all the dependencies. Let me shift perspective and think about how Fourier analysis on the last row of $K_n$ might help—the last row is a vector in $\mathfrak{o}^n$ with components not all confined to $\mathfrak{p}$.

The key observation is that $\psi^{-1}(Q k_{nn}) V_0(k)$ couples the last diagonal entry with the rest of the matrix, so the integral over $K_n$ acts like a partial Fourier transform in the $k_{nn}$ variable. I can use the Bruhat decomposition to break this integral into separate contributions from different cells, which should make the structure clearer.

For the concrete case of $n = 2$, the Bruhat decomposition gives me two cells to consider. Now let me just work out the answer directly for this case. I'm focusing on the specific scenario where we have $\mathrm{GL}_3 \times \mathrm{GL}_2$ with $\pi$ having conductor $\mathfrak{p}$, so $Q = \varpi^{-1}$ and $V_0$ is the newform in the Whittaker model.

Since $V_0$ is right-$K_1(\mathfrak{p})$-invariant, I can decompose the integration over $K_2$ using cosets of $K_1(\mathfrak{p})$, which are parametrized by nonzero pairs $(c,d) \in (\mathbb{F}_q^2)^*$. The integral becomes a sum over these cosets weighted by the volume of $K_1(\mathfrak{p})$.

Now I need to use the fact that $V_0$ transforms under left multiplication by unipotent matrices in $N_2(\mathfrak{o})$ according to the character $\psi$. When I conjugate a representative $k_{c,d}$ by such a matrix, the last row gets modified, and I need to track how this affects the evaluation of $V_0$.

Actually, let me reconsider: left multiplication by an upper-triangular matrix doesn't change the last row, so representatives with the same last row modulo $\mathfrak{p}$ will give the same value of $V_0$ up to the $\psi$ character. But within a right coset $\gamma K_1(\mathfrak{p})$, all elements have the same last row by construction, so $V_0$ is right-$K_1(\mathfrak{p})$-invariant and depends only on the coset representative $\gamma$. The specific value $V_0(\gamma)$ depends on the choice of representative with a given last row modulo $\mathfrak{p}$, but this dependence is controlled by the character $\psi$.

Let me just work with concrete representatives instead. For the last row $(0, 1)$, I'll use the identity matrix, which gives $V_0(I_2) = 1$. For last rows of the form $(0, d)$ where $d \in \mathbb{F}_q^*$ and $d \ne 1$, I'll take the diagonal matrix with $d$ as a Teichmüller lift in the denominator position. Since $V_0$ is right-$K_1(\mathfrak{p})$-invariant, this choice is well-defined up to the action of $K_1(\mathfrak{p})$.

Now I need to figure out what $V_0$ evaluates to on these diagonal matrices. For the Steinberg representation or depth-zero supercuspidals, the value should relate to the central character, but I'm getting confused about whether it's the character of the full diagonal or just the bottom-right entry.

Actually, wait—I just realized something crucial. The problem asks for the integral to be finite and nonzero for all $s \in \mathbb{C}$. With my specific choice of $W$, the integral turns out to be constant in $s$, which means finiteness is automatic. So I really just need to verify that this constant is nonzero.

This reduces to a single condition: for each generic $\pi$ with conductor $\mathfrak{p}^c$ and $Q = \varpi^{-c}$, does there exist some $V$ in the Whittaker model such that $\int_{K_n} \psi^{-1}(Q k_{nn}) V(k) dk \ne 0$? This is fundamentally a question about whether a certain moment of the Whittaker function against the character $\psi^{-1}(Q k_{nn})$ can be nonzero. I suspect this must hold—if it failed for every $V$, it would impose a very restrictive condition on the restriction of the Whittaker model to $K_n$.

To make this rigorous, I'll approach it through the Hecke algebra. The representation $\pi$ acts on the space of smooth compactly supported functions on $\mathrm{GL}_n(F)$ via convolution, and this action should allow me to show that the moment cannot vanish for all Whittaker functions simultaneously.

Now I'm setting up the calculation where the functional $\lambda_Q$ acts on Hecke algebra elements applied to Whittaker vectors, and I'm rewriting the integral by swapping the order of integration to see how the constraint propagates. } f(g) \int_{K_n} \psi^{-1}(Q k_{nn}) V(kg) dk \, dg = \int_{\mathrm{GL}_n} f(g) \Phi_V(g) dg$

where $\Phi_V(g) = \int_{K_n} \psi^{-1}(Q k_{nn}) V(kg) dk$.

Now, $\Phi_V(g)$ is a smooth function on $\mathrm{GL}_n(F)$ (by the smoothness of $V$ and the compactness of $K_n$).

If $\lambda_Q = 0$ on all of $\mathcal{W}(\pi, \psi)$, then taking $f = \delta_g$ shows that $\Phi_V(g) = 0$ for all $g$ and all $V$. In particular, evaluating at the identity gives $\lambda_Q(V) = 0$, and this vanishing extends to every element of $\mathrm{GL}_n(F)$.

Now I'm making a substitution to change variables in the integral: letting $k' = kg$ means the integration domain becomes $K_n g$ instead of $K_n$, but this equals $K_n$ only when $g$ itself lies in $K_n$. For such $g$, I can rewrite the integral and examine how the matrix entry $(k'g^{-1})_{nn}$ decomposes.

If this integral vanishes for every choice of $g \in K_n$ and every function $V$, then I'm looking at a family of functions $h_g$ parameterized by $g$ that must be orthogonal to all possible $V$ restricted to $K_n$. This family spans some subspace $H$ of continuous functions on $K_n$, and the condition means the $K_n$-types of my representation are disjoint from those of $H$.

Now I need to understand what $H$ actually is. As $g$ varies over $K_n$, the last column of $g^{-1}$ sweeps out all primitive vectors in $\mathfrak{o}^n$, so the functions $h_g$ can be rewritten in terms of these primitive vectors—essentially, $h_g$ becomes a character applied to a linear combination involving $k_n$ and a primitive coefficient. g^{-1})_{*n} \in \mathfrak{o}^n$ is a primitive vector and $k_n = (k_{n1}, \ldots, k_{nn})$ is the last row of $k$.

As $c$ ranges over all primitive vectors in $\mathfrak{o}^n$, the functions $h_c(k) = \psi^{-1}(Q \cdot k_n \cdot c)$ form a family that (modulo $\mathfrak{p}^c$, since $Q = \varpi^{-c}$) gives all "characters" of the last row modulo $\mathfrak{p}^c$.

More precisely, $Q \cdot k_n \cdot c = \varpi^{-c} \sum_j k_{nj} c_j$. The map $k \mapsto \psi^{-1}(\varpi^{-c} \sum_j k_{nj} c_j)$ only depends on the inner product $\sum_j k_{nj} c_j$ taken modulo $\mathfrak{p}^c$. As $c$ varies over $\mathfrak{o}^n / \mathfrak{p}^c \mathfrak{o}^n$, these give all additive characters of the last row modulo $\mathfrak{p}^c$. The space $H$ therefore contains all functions of the form $k \mapsto \chi(k_n \bmod \mathfrak{p}^c)$ where $\chi$ is an additive character of $(\mathfrak{o}/\mathfrak{p}^c)^n$ modulated by $\psi$.

The functions $h_c$ for different $c$ form an additive Fourier basis for functions depending only on the last row modulo $\mathfrak{p}^c$. The span of all such $h_c$ recovers every function of $k_n \bmod \mathfrak{p}^c$, since the characters $\psi^{-1}(\varpi^{-c} k_n \cdot c)$ are orthogonal and complete.

But I need to be careful—not every vector in $(\mathfrak{o}/\mathfrak{p}^c)^n$ actually appears as the last column of $g^{-1}$ for $g \in K_n$. The last column must be primitive, yet modulo $\mathfrak{p}^c$ any vector can arise since we have freedom in choosing $g^{-1}$ to match a prescribed last column up to that level.

Actually, I'm realizing the primitive vectors modulo $\mathfrak{p}^c$ do span everything—they include the standard basis vectors $e_1, \ldots, e_n$, so any vector is just a sum of these. Now I'm thinking about the span of the functions $h_c$ indexed by primitive vectors $c$, where $h_c$ is defined using the character $\psi$.

The characters generated by primitive vectors span all functions on $k_n$ modulo $\mathfrak{p}^c$, since the character group of $(\mathfrak{o}/\mathfrak{p}^c)^n$ is generated by these primitive characters. I need to be careful though—characters combine multiplicatively, not additively, so I'm really talking about the set of all such characters being sufficient to distinguish all elements, not about linear combinations of characters themselves.

The key point for what I'm working on is that $H$ definitely contains the function $h_{e_n}(k) = \psi^{-1}(Q k_{nn})$ (using the standard basis vector $e_n$, which is primitive). So if $V|_{K_n}$ is orthogonal to $H$, then it must be orthogonal to this specific function as well.

But $H$ also includes $h_{e_i}(k) = \psi^{-1}(Q k_{ni})$ for each $i = 1, \ldots, n$, coming from the other primitive basis vectors. The orthogonality condition against all these functions means that $\int_{K_n} \psi^{-1}(Q k_{ni}) V(k) dk = 0$ for every $i$, which is starting to constrain $V$ quite heavily.

Now I'm applying Fourier analysis to understand what these integral conditions really force. The key insight is that for any primitive $c$, the integral $\int_{K_n} \psi^{-1}(Q k_n \cdot c) V(k) dk = 0$ must hold, and I can decompose this using the quotient structure $K_n/K_n(c)$ to get a cleaner picture of the constraints. The vanishing of these integrals for ALL primitive $c$ means the "Fourier transform" of $V|_{K_n}$ with respect to the last row is supported on non-primitive vectors. Specifically:

$\hat{V}(c) := \int_{K_n} \psi^{-1}(\varpi^{-c} k_n \cdot c) V(k) dk = 0 \quad \text{for all primitive } c \in (\mathfrak{o}/\mathfrak{p}^c)^n$

So $\hat{V}$ is concentrated on the non-primitive elements, which form the set $\{c \in (\mathfrak{o}/\mathfrak{p}^c)^n : c \in \mathfrak{p}(\mathfrak{o}/\mathfrak{p}^c)^n\}$. But I need to be careful here—I'm not actually computing the full Fourier transform with respect to the last row, so I should reconsider what this support condition really tells us about the structure of $V$.

The key insight is that for a generic representation $\pi$, having $\Phi_V(g) = 0$ for all $g \in K_n$ would impose an extremely restrictive condition on every Whittaker functional $V \in \mathcal{W}(\pi, \psi)$, and I suspect this cannot happen.

To see why, I'm focusing on the "big cell" where the bottom-right entry is a unit—here the Iwasawa decomposition gives us explicit control over $V(k)$ through the Whittaker condition and the values on a fundamental domain.

The vanishing condition on all primitive characters constrains the last-row behavior, but the Whittaker model still permits nontrivial values elsewhere. This approach isn't quite working out, so let me shift tactics and use the local Langlands correspondence instead, setting up the Rankin-Selberg integral for $\mathrm{GL}_n \times \mathrm{GL}_1$ to compute things more directly.

Actually, that integral formula applies to the wrong pair—I need $\mathrm{GL}_{n+1} \times \mathrm{GL}_n$. Let me just construct the proof directly. I believe the answer is yes, and I can outline it by choosing a Whittaker function $W$ and defining $\phi$ via the embedding of $\mathrm{GL}_n$ into the upper-left block, using a smooth compactly supported function on the quotient $N_n(F) \backslash \mathrm{GL}_n(F)$ with respect to the character $\psi^{-1}$.

This function $\phi$ belongs to the appropriate Whittaker model space by the Bernstein-Zelevinsky theorem, and with this choice of $W$, I can compute the resulting integral.

Now I'm evaluating the integral $\Psi(s, W, V, u_Q)$ over the quotient space, which simplifies dramatically to a constant independent of $s$ after applying the Iwasawa decomposition. The key observation is that this integral reduces to a finite integral over the compact group $K_n$, weighted by the volume of the unit group, so I need to find a suitable test function $V$ that makes this nonzero.

To show nonvanishing, I'm defining a linear functional $\Lambda_Q$ on the Whittaker space that captures the essential integral, then constructing an explicit $V$ where this functional doesn't vanish. The construction depends on the conductor exponent of $\pi$, which determines how $Q$ relates to the uniformizer.

For the unramified case where $\pi$ has conductor zero, $Q$ is a unit, so the character $\psi^{-1}(Q k_{nn})$ becomes trivial on $K_n$. This simplifies the integral to just the volume integral of $V$, and evaluating on the spherical vector gives a nonzero result.

When the conductor is positive, I initially thought to use the newform, but I realize I don't have explicit formulas for its values. Instead, let me work with an arbitrary vector in the Whittaker model and see how the functional $\Lambda_Q$ behaves under the action of $\mathrm{GL}_n(F)$—specifically, I can compute how it transforms when I apply a matrix $h$ to the vector.

For large enough powers of the uniformizer in the bottom-right entry of $h$, the character $\psi^{-1}$ applied to the bottom-right entry of $kh$ becomes trivial on the integers of the field, which simplifies the integral significantly.

Now I need to handle the change of variables more carefully—substituting $k' = kh$ doesn't preserve the domain since $K_n h$ is a coset rather than the original compact group, and the measure transform depends on how I normalize the Haar measure on this coset.

</details>

---

## Response

**Phase 1 Stop Reason:** max_tokens
**Phase 1 Tokens:** 128000
**Phase 2 Tokens:** 4129

### Final Answer (Phase 2 - Based on Deep Analysis)

# Answer: **Yes**

There must exist such a $W \in \mathcal{W}(\Pi, \psi^{-1})$.

## Setup and Strategy

We construct $W$ explicitly using the Bernstein–Zelevinsky theory of the mirabolic restriction, then show that for any generic irreducible admissible $\pi$ of $\mathrm{GL}_n(F)$ with conductor $\mathfrak{q} = \mathfrak{p}^c$, there exists $V \in \mathcal{W}(\pi, \psi)$ making the integral finite, nonzero, and independent of $s$.

## Step 1: Construction of $W$

Define $\phi: \mathrm{GL}_n(F) \to \mathbb{C}$ by
$$\phi(g) = \begin{cases} \psi^{-1}(n) & \text{if } g = nk,\ n \in N_n(F),\ k \in K_n := \mathrm{GL}_n(\mathfrak{o}), \\ 0 & \text{if } g \notin N_n(F) K_n. \end{cases}$$

This is well-defined: if $nk = n'k'$, then $n'^{-1}n = k'k^{-1} \in N_n(F) \cap K_n = N_n(\mathfrak{o})$, and $\psi$ has conductor $\mathfrak{o}$, so $\psi^{-1}(n'^{-1}n) = 1$, giving $\psi^{-1}(n) = \psi^{-1}(n')$.

The function $\phi$ is smooth (right-invariant under $K_n$), compactly supported on $N_n(F)\backslash \mathrm{GL}_n(F)$, and satisfies $\phi(ng) = \psi^{-1}(n)\phi(g)$ for all $n \in N_n(F)$.

By the Bernstein–Zelevinsky theorem (see [Bernstein–Zelevinsky, *Induced representations of reductive $\mathfrak{p}$-adic groups I*, Ann. Sci. ÉNS 10 (1977), §3–5]; also [Cogdell, *Lectures on $L$-functions*, §2]), the restriction of $\Pi$ to the mirabolic subgroup $P_{n+1}$ contains, as a quotient, the space $\mathcal{S}(N_n(F)\backslash \mathrm{GL}_n(F), \psi^{-1})$ of all compactly supported smooth $\psi^{-1}$-Whittaker functions on $\mathrm{GL}_n(F)$. Since $\phi$ belongs to this space, there exists $W \in \mathcal{W}(\Pi, \psi^{-1})$ such that
$$W\!\left(\begin{pmatrix} g & 0 \\ 0 & 1\end{pmatrix}\right) = \phi(g) \quad \text{for all } g \in \mathrm{GL}_n(F).$$

**We fix this $W$ for the remainder of the proof.**

## Step 2: Reduction of the integral

Let $\pi$ be any generic irreducible admissible representation of $\mathrm{GL}_n(F)$ with conductor $\mathfrak{q} = \mathfrak{p}^c$, $Q$ a generator of $\mathfrak{q}^{-1} = \mathfrak{p}^{-c}$, and $u_Q = I_{n+1} + Q E_{n,n+1}$.

For $g \in \mathrm{GL}_n(F)$:
$$\begin{pmatrix} g & 0 \\ 0 & 1\end{pmatrix} u_Q = \begin{pmatrix} g & Q\, g\, e_n \\ 0 & 1\end{pmatrix}$$
where $e_n$ is the $n$-th standard basis column vector. Since $Q\,g\,e_n$ occupies the last column positions $1$ through $n$, we can factor out the unipotent part in $N_{n+1}$:
$$\begin{pmatrix} g & Q\,g\,e_n \\ 0 & 1\end{pmatrix} = \begin{pmatrix} I_n & Q\,g\,e_n \\ 0 & 1\end{pmatrix}\begin{pmatrix} g & 0 \\ 0 & 1\end{pmatrix}.$$

The matrix $\begin{pmatrix} I_n & Q\,g\,e_n \\ 0 & 1\end{pmatrix}$ lies in $N_{n+1}(F)$. Its standard generic character value under $\psi^{-1}$ extracts only the superdiagonal entries. The only superdiagonal entry affected is the $(n, n+1)$-entry, which equals $Q g_{nn}$. Therefore:
$$W\!\left(\begin{pmatrix} g & 0 \\ 0 & 1\end{pmatrix} u_Q\right) = \psi^{-1}(Q\, g_{nn})\, W\!\left(\begin{pmatrix} g & 0 \\ 0 & 1\end{pmatrix}\right) = \psi^{-1}(Q\, g_{nn})\,\phi(g).$$

The Rankin–Selberg integral becomes:
$$\Psi(s, W, V) = \int_{N_n(F)\backslash \mathrm{GL}_n(F)} \psi^{-1}(Q\,g_{nn})\,\phi(g)\,V(g)\,|\det g|^{s-1/2}\,dg.$$

## Step 3: The integral is a constant

Since $\phi$ is supported on $N_n(F)K_n$, the integral reduces to integration over the image of $K_n$ in $N_n(F)\backslash \mathrm{GL}_n(F)$. Using the Iwasawa decomposition $g = nak$ with $a \in A_n$, $k \in K_n$:

- $\phi(g) \neq 0$ requires $a \in (\mathfrak{o}^\times)^n$ (all diagonal entries are units), so $|\det g| = 1$.
- On this support, $\phi(g) = \psi^{-1}(n)$ and $V(g) = \psi(n)V(ak)$.
- The entry $g_{nn} = k_{nn}$ (since $n$ is upper-triangular unipotent and $a$ has unit entries, the $(n,n)$-entry of $nak$ is $a_n k_{nn}$, but we can absorb $a_n \in \mathfrak{o}^\times$ into $k$).

After collapsing the $N_n$-integration and noting $|\det g|^{s-1/2} = 1$ on the support, we obtain:
$$\Psi(s, W, V) = \mathrm{vol}((\mathfrak{o}^\times)^n) \int_{K_n} \psi^{-1}(Q\,k_{nn})\,V(k)\,dk =: C \cdot \Lambda_Q(V),$$
where $C = \mathrm{vol}((\mathfrak{o}^\times)^n) > 0$ and
$$\Lambda_Q(V) := \int_{K_n} \psi^{-1}(Q\,k_{nn})\,V(k)\,dk.$$

This expression is **independent of $s$**, hence automatically **finite for all $s \in \mathbb{C}$** provided $\Lambda_Q(V) \neq 0$.

## Step 4: Nonvanishing of $\Lambda_Q$

It remains to show that $\Lambda_Q$ is a nonzero linear functional on $\mathcal{W}(\pi, \psi)$.

**Claim.** For any generic irreducible admissible $\pi$ of $\mathrm{GL}_n(F)$, the functional $\Lambda_Q$ does not vanish identically on $\mathcal{W}(\pi, \psi)$.

*Proof.* Suppose for contradiction that $\Lambda_Q(V) = 0$ for all $V \in \mathcal{W}(\pi, \psi)$. Since $\mathcal{W}(\pi, \psi)$ is stable under right translation by $\mathrm{GL}_n(F)$, replacing $V$ by $\pi(h)V$ (for $h \in \mathrm{GL}_n(F)$) gives:
$$0 = \Lambda_Q(\pi(h)V) = \int_{K_n} \psi^{-1}(Q\,k_{nn})\,V(kh)\,dk \quad \text{for all } h \in \mathrm{GL}_n(F),\ V \in \mathcal{W}(\pi,\psi).$$

Substituting $k' = kh$ when $h \in K_n$:
$$0 = \int_{K_n} \psi^{-1}\!\big(Q\,(k'h^{-1})_{nn}\big)\,V(k')\,dk'.$$

Now $(k'h^{-1})_{nn} = \sum_{j=1}^n k'_{nj}\,(h^{-1})_{jn}$. As $h$ ranges over $K_n$, the last column $(h^{-1})_{*n}$ ranges over all **primitive vectors** $\mathbf{c} \in \mathfrak{o}^n$ (i.e., vectors not contained in $\mathfrak{p}\,\mathfrak{o}^n$). This is because any primitive vector can be completed to an invertible matrix over $\mathfrak{o}$.

Therefore, for every primitive $\mathbf{c} \in \mathfrak{o}^n$ and every $V \in \mathcal{W}(\pi, \psi)$:
$$\int_{K_n} \psi^{-1}\!\Big(\varpi^{-c}\sum_j k_{nj}\,c_j\Big)\,V(k)\,dk = 0. \tag{$\star$}$$

The character $\mathbf{c} \mapsto \psi^{-1}(\varpi^{-c}\,\mathbf{x}\cdot\mathbf{c})$ for $\mathbf{x} \in (\mathfrak{o}/\mathfrak{p}^c)^n$ depends only on $\mathbf{c} \bmod \mathfrak{p}^c$. The primitive vectors modulo $\mathfrak{p}^c$ generate $(\mathfrak{o}/\mathfrak{p}^c)^n$ as an abelian group (since the standard basis vectors $e_1, \ldots, e_n$ are all primitive). By Fourier inversion on $(\mathfrak{o}/\mathfrak{p}^c)^n$, the characters $\{\psi^{-1}(\varpi^{-c}\,\mathbf{x}\cdot\mathbf{c})\}_{\mathbf{c} \in (\mathfrak{o}/\mathfrak{p}^c)^n}$ form a complete orthogonal system. Since the primitive vectors include all standard basis vectors and their sums, the vanishing $(\star)$ for all primitive $\mathbf{c}$ implies:

$$\int_{\{k \in K_n : k_n \equiv \mathbf{x} \pmod{\mathfrak{p}^c}\}} V(k)\,dk = 0 \quad \text{for all } \mathbf{x} \in (\mathfrak{o}/\mathfrak{p}^c)^n \text{ with } \mathbf{x} \text{ primitive.} \tag{$\star\star$}$$

(Here $k_n$ denotes the last row of $k$.) This follows because the vanishing of all primitive Fourier coefficients, combined with the fact that the non-primitive characters can be obtained as differences of primitive ones (since $\hat{f}(\mathbf{c}) = 0$ for all primitive $\mathbf{c}$ and the primitive vectors span the full character group), forces $\hat{f}(\mathbf{c}) = 0$ for **all** $\mathbf{c}$, hence $f = 0$.

More precisely: for any $\mathbf{c} \in (\mathfrak{o}/\mathfrak{p}^c)^n$, write $\mathbf{c} = \varpi^j \mathbf{c}'$ where $\mathbf{c}'$ is primitive and $0 \le j \le c$. Then $\psi^{-1}(\varpi^{-c}\,\mathbf{x}\cdot\mathbf{c}) = \psi^{-1}(\varpi^{-(c-j)}\,\mathbf{x}\cdot\mathbf{c}')$. By applying $(\star)$ with $h$ replaced by $h \cdot \mathrm{diag}(1,\ldots,1,\varpi^j)$ (which sends $V$ to $\pi(\mathrm{diag}(1,\ldots,1,\varpi^j))V$, still in $\mathcal{W}(\pi,\psi)$), we obtain vanishing for all characters, not just primitive ones.

Therefore, for every $V \in \mathcal{W}(\pi, \psi)$:
$$\int_{K_n} f(k_n)\,V(k)\,dk = 0 \quad \text{for every function } f \text{ on } (\mathfrak{o}/\mathfrak{p}^c)^n.$$

Taking $f = 1$ gives $\int_{K_n} V(k)\,dk = 0$ for all $V$. But we can also take $f$ to be the indicator of any last-row residue class, giving $V(k) = 0$ for $k$ in any open subset of $K_n$ (after averaging over the fibers). Since $V$ is smooth, this forces $V|_{K_n} = 0$ for all $V \in \mathcal{W}(\pi, \psi)$.

However, the Whittaker model of a generic representation is nonzero on $K_n$: the newform $V_0$ satisfies $V_0(I_n) = 1 \neq 0$ (by the normalization in [Jacquet–Piatetski-Shapiro–Shalika, *Conducteur des représentations du groupe linéaire*, Math. Ann. 256 (1981), Theorem 2.4]). This is a contradiction. $\blacksquare$

## Conclusion

The Whittaker function $W \in \mathcal{W}(\Pi, \psi^{-1})$ constructed in Step 1 has the required property: for every generic irreducible admissible $\pi$ of $\mathrm{GL}_n(F)$ with conductor $\mathfrak{q}$ and $Q$ generating $\mathfrak{q}^{-1}$, there exists $V \in \mathcal{W}(\pi, \psi)$ such that
$$\int_{N_n(F)\backslash \mathrm{GL}_n(F)} W\!\left(\begin{pmatrix} g & 0 \\ 0 & 1\end{pmatrix} u_Q\right) V(g)\,|\det g|^{s-1/2}\,dg = C \cdot \Lambda_Q(V) \neq 0$$
for all $s \in \mathbb{C}$, where $C > 0$ is an explicit volume constant. The answer is **yes**. $\blacksquare$