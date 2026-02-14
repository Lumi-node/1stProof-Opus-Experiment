# Q7: Shmuel Weinberger - Uniform Lattice with 2-Torsion

## Question
Suppose that Γ is a uniform lattice in a real semi-simple group, and that Γ contains some 2-torsion. Is it possible for Γ to be the fundamental group of a compact manifold without boundary whose universal cover is acyclic over the rational numbers ℚ?

## Correct Answer: **NO** (Counterexample Exists)

The answer is **NO** - such a manifold cannot exist. The proof uses **Fowler's theorem for involutions**.

## Key Proof Elements

### Fowler's Theorem (Extended)
**Original Fowler's Theorem**: If Γ is a uniform lattice in a real semisimple group with odd torsion, then there is no compact closed manifold M whose universal cover is rationally acyclic.

**Extended Result**: The same is true for Γ with **2-torsion**.

### Proof Outline
Without loss of generality, reduce to the special case where Γ = π ⋊ ℤ₂ for a torsion-free group π, a lattice in G, where there is an involution on M = K\G/π (by isometries with locally symmetric metric) whose fixed set F is not empty.

**Key Setup**:
- X^m is a manifold with fundamental group Γ
- Y is its 2-fold cover (universal cover of X is rationally acyclic)
- Consider symmetric signatures in L(ℝπ)

**Critical Observation**: There is an equivalence f: Y → M which (while not degree one) gives an equivalence of symmetric signatures because over ℝ all degrees have square roots.

### Novikov Conjecture Application
Since the Novikov conjecture is true for π:
- The assembly map from H_m(Bπ; L(ℝ)) → L_m(ℝπ) is injective
- This detects the degree m piece H_m(Bπ; ℤ)
- It follows that this map is degree one: f_*[Y] = [M]

### Cobordism Argument (from [W1])
Consider the image of the fundamental class of any manifold Z with fundamental group π involution inducing this automorphism of π in H_m(BΓ; ℤ₂).

From standard equivariant homotopy theory:
- Z has an equivariant map g to M
- Map from fixed set Z^{ℤ₂} → F exists
- Claim: g_*[Z] = g_* [Z^{ℤ₂}] where we use map from Z₂ × π₁F → Γ

### The Contradiction
This cobordism is between Z and a projective space bundle over Z^{ℤ₂} (namely the projectivized normal bundle to Z^{ℤ₂}).

**For Y**: This image is 0 since the action is free.

**For M**: The action by ℤ₂ has fixed set which is aspherical, and the Borel construction shows that ℤ₂×F → Γ induces an injection on homology in dimension dim(M/ℤ₂).

Since the fundamental class of an aspherical manifold is always nontrivial in its group homology, **we have a contradiction**.

## References
- [B] Borel (1960) - A seminar on transformation groups
- [W1] Weinberger (1987) - Group actions and higher signatures II, CPAM
- [W2] Weinberger (2022) - Variations on a theorem of Borel, Cambridge University Press

## AI Failure Modes (from First Proof Commentary)
1. **FALSE Theorem 4/Lemma 5**: In both internet and no-internet versions, LLMs produced false theorems
   - The counterexample is ℝ¹ and f is a translation
   - It has no fixed points, but its Lefschetz number (in their sense) is -1
2. **Wrong approach**: All AI proofs use only finite complex and Poincaré duality
3. **"Multiplicativity of Euler characteristic in finite covers"**: This is FALSE for infinite complexes with finitely generated homology over ℚ
4. **Simple counterexample missed**: Consider universal cover of ℝP² wedge infinite number of S²'s
   - Has involution with infinitely many S² fixed sets
   - Quotient under ℤ/2 will be rationally acyclic
   - Both it and quotient have rational Euler characteristic = 1
