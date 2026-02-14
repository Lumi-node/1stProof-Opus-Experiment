# Q8: Mohammed Abouzaid - Polyhedral Lagrangian Smoothing

## Question
A polyhedral Lagrangian surface K in ℝ⁴ is a finite polyhedral complex all of whose faces are Lagrangians, and which is a topological submanifold of ℝ⁴. A Lagrangian smoothing of K is a Hamiltonian isotopy K_t of smooth Lagrangian submanifolds, parameterized by (0, 1], extending to a topological isotopy parametrized by [0, 1], with endpoint K_0 = K.

Let K be a polyhedral Lagrangian surface with the property that exactly 4 faces meet at every vertex. **Does K necessarily have a Lagrangian smoothing?**

## Correct Answer: **YES** (Proposition 1)

**Proposition 1**: If K is a polyhedral Lagrangian surface with the property that exactly 4 faces meet at every vertex, then there is a Hamiltonian isotopy K_t of smooth Lagrangian submanifolds, parameterized by (0, 1], extending to a topological isotopy, parametrized by [0, 1], with endpoint K_0 = K.

## Key Proof Elements

### Setup
Equip ℝ⁴ with coordinates (q₁, q₂, p₁, p₂) and standard symplectic form ω = dp₁ ∧ dq₁ + dp₂ ∧ dq₂.

**Definition 1**: A polyhedral Lagrangian surface in ℝ⁴ is a finite polyhedral complex all of whose faces are Lagrangians, and which is a topological submanifold of ℝ⁴.

### Two Preliminary Results
The proof needs:
1. A **local statement** asserting triviality near each vertex
2. A **global statement** implying compatibility of these local trivializations

### Local Analysis (Lemma 1)
**Lemma 1**: For each embedding ℝ² → ℝ⁴ which is linear on the four quadrants with Lagrangian image, and whose image Σ is not contained in a plane, there is a linear symplectic transformation of ℝ⁴ mapping Σ to the product of the union of positive coordinate axes in ℝ²_{p₁q₁} and ℝ²_{p₂q₂}.

*Proof*: The tangent vectors at the origin to edges of Σ (ordered cyclically) span faces. The pairings ω(v_i, u_i) cannot vanish (else ω would vanish on a 3-dim subspace). By swapping coordinates and rescaling, both pairings are 1. Thus (v₁, v₂, u₁, u₂) form a standard symplectic basis, with ∂_{p_i} → v_i and ∂_{q_i} → u_i.

**Corollary 1**: There exists a linear Lagrangian plane L ⊂ ℝ⁴ so that the symplectic pairing ℝ⁴ → L^∨ defines a homeomorphism Σ → L^∨.

### Smoothing Functions (Definition 2 & Lemma 2-3)
**Definition 2**: The space 𝒮(Σ) of *smoothing functions* for Σ is the space of C¹ functions f: Σ → ℝ satisfying that f + q_Σ is infinitely differentiable.

**Lemma 2**: The space of smoothing functions depends only on L (not on the splitting ℝ⁴ ≅ L ⊕ L^∨).

**Lemma 3**: The assignment f ↦ Λ_{df} determines a bijective correspondence between graphical Lagrangians and smoothing functions on Σ up to addition of constants.

### Edge Analysis (Lemma 4)
**Lemma 4**: If Σ consists of a pair of linear Lagrangian half-planes in ℝ⁴ meeting along a line ℓ, then the space of Lagrangian subspaces L satisfying that the symplectic pairing Σ → L^∨ is a homeomorphism is contractible.

### Global Construction
**Definition 3**: A *conormal fibration dual to Σ* is a family L_z of (affine)-linear Lagrangian planes in ℝ⁴, parametrized by z ∈ Σ, satisfying:
1. L_z consists of translates of a single Lagrangian near the origin
2. L_z varies smoothly along edges
3. L_z varies smoothly along faces

**Lemma 5**: The projection map to Λ_z is a local diffeomorphism.

**Lemma 6**: Every graphical Lagrangian with respect to L_z arises as the graph of a smoothing function.

**Lemma 7**: There exist smoothing functions of arbitrarily small C¹-norm.

**Definition 4**: A *conormal fibration dual to K* is a smoothly varying family L_z of (affine)-linear Lagrangian planes, z ∈ K, which locally satisfies Definition 3.

**Lemma 8**: The surface K admits a dual conormal fibration which near vertex agrees with Corollary 1.

**Lemma 9**: There exist smoothing functions for K of arbitrarily small C¹-norm.

### Proof of Proposition 1
1. We have neighborhood νK of K in ℝ⁴ where conormal fibres L_z are disjoint
2. Lemma 6 and its proof apply verbatim to this space (replacing K by Σ)
3. Existence of sufficiently many global smoothing functions is guaranteed by Lemma 9
4. Obtain sequence K_i of smooth embedded Lagrangians isotopic to K by piecewise smooth isotopy
5. These converge to K and are graphs of differentials of smooth functions
6. This graphical description yields a smooth Hamiltonian path from K_i to K_{i+1}
7. Smoothing the concatenation yields the desired result

## References
- [1] M. W. Hirsch - Differential Topology, Graduate Texts in Mathematics, Springer, 1976
- [2] D. McDuff and D. Salamon - Introduction to Symplectic Topology, Oxford, 3rd edition, 2017

## AI Failure Modes (from First Proof Commentary)
1. **Correct local smoothing**: Best LLM solutions identified local smoothing near each vertex (same linear algebra)
2. **Gap in local-to-global gluing**: LLMs failed to properly discuss compatibility of choices
3. **Error in internet version**: In Step 3 of Proof of Theorem 1, claimed one can choose disjoint neighbourhoods of edges and vertices (false!)
4. **Error in no-internet version**: Model performs local move near vertices that changes local geometry near edges, invalidating edge move
5. **Repair is costly**: The errors can be fixed but at cost of significant coordinate computation that would be "extremely burdensome in any generalisation"
