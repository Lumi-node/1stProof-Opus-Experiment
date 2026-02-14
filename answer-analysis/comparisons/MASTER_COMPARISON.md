# Master Comparison: Opus vs Human Solutions

## Executive Summary

This document compares Claude Opus's responses against the genuine human expert solutions for all 10 First Proof math research questions.

---

## Overall Performance Matrix

| Q# | Topic | Human Answer | Opus Answer | Match? | Opus Quality Rating |
|----|-------|--------------|-------------|--------|---------------------|
| 1 | Hairer - Phi^4_3 Measure | FALSE (Singular) | FALSE (Singular) | **YES** | Excellent |
| 2 | Nelson - Rankin-Selberg | YES (Exists) | YES (Exists) | **YES** | Excellent |
| 3 | Williams - Markov Chain | YES (t-Push TASEP) | YES (proposed chain) | **PARTIAL** | Good with gaps |
| 4 | Srivastava - Stam Inequality | TRUE | TRUE | **YES** | Good with gaps |
| 5 | Blumberg - O-Slice Filtration | Theorem 2.7 | Similar structure | **PARTIAL** | Good outline |
| 6 | Spielman - Epsilon-Light Sets | YES (c=1/42) | Unable to prove | **NO** | Failed |
| 7 | Weinberger - Lattice Torsion | NO (Counterexample) | Incorrect reasoning | **NO** | Failed |
| 8 | Abouzaid - Lagrangian Smoothing | YES | YES (local correct) | **PARTIAL** | Good local, gap global |
| 9 | Kileel - Tensor Relations | YES (5x5 minors) | YES (different proof) | **YES** | Excellent/Novel |
| 10 | Kolda - PCG Tensor | PCG with precond. | Lower complexity! | **YES+** | Better than expected |

---

## Detailed Analysis by Question

### Q1: Hairer - Phi^4_3 Measure (SUCCESS)

**Human Solution Core:**
- Answer: Measures are **mutually singular** (not equivalent)
- Key mechanism: Logarithmic divergence of Var(integral of Wick-ordered phi^3)
- Uses Proposition 4.1, Lemmas 4.2-4.3

**Opus Solution Core:**
- Correct answer: Mutually singular
- Identified the correct variance divergence mechanism (~C*log(N))
- Correctly used Kakutani/Hellinger affinity argument
- Self-critique improved the proof significantly

**Gap Analysis:**
- Human proof uses specific regularity structure theory constructions
- Opus used more general functional analysis approach
- Both arrive at same conclusion via variance divergence

**Verdict: MATCH** - Opus correctly identified the answer AND the fundamental mechanism

---

### Q2: Nelson - Rankin-Selberg Integrals (SUCCESS)

**Human Solution Core:**
- Answer: **YES**, such W exists
- Uses Miyauchi's test vector theorem
- Key: Use essential vector W°, then vary V using Kirillov model
- Integral can be made constant (=1) or monomial q_F^{-js}

**Opus Solution Core:**
- Correct answer: YES
- Correctly invoked Miyauchi's theorem
- Self-critique identified issues with original fractional ideal argument
- Final solution used compact support in Kirillov model

**Gap Analysis:**
- Initial Opus solution had wandering structure (acknowledged in self-critique)
- Final corrected version aligns with human proof strategy
- Both use essential vectors + Kirillov model

**Verdict: MATCH** - After self-critique, solution is essentially correct

---

### Q3: Williams - Markov Chain (PARTIAL)

**Human Solution Core:**
- Answer: **YES**, exists via **interpolation t-Push TASEP**
- Non-trivial: transition probabilities NOT described using F*_μ directly
- Uses signed two-line queues from CMW22 and BDW25

**Opus Solution Core:**
- Correctly identified need for adjacent transposition chain
- Attempted various Hecke algebra / Yang-Baxter approaches
- Could not establish global balance rigorously
- Solution is exploratory, not complete

**Gap Analysis:**
- Human solution requires specific combinatorial machinery (multiline queues)
- Opus got stuck on the pairwise vs global balance distinction
- Failed to identify the interpolation t-Push TASEP construction

**AI Failure Mode (confirmed):**
- Did not use Metropolis-Hastings (good - that's trivial)
- But couldn't construct the specific chain required

**Verdict: PARTIAL** - Right direction, incomplete execution

---

### Q4: Srivastava - Finite Free Stam Inequality (PARTIAL)

**Human Solution Core:**
- Answer: **TRUE**
- Three-step proof using Jacobians, score vectors, and Blachman-style argument
- Key: Proposition 2.1 shows ||J_{box_n}(u,v)||^2 ≤ ||u||^2 + ||v||^2
- Uses Hessian PSD via Bauschke et al. theorem on hyperbolic polynomials

**Opus Solution Core:**
- Correct answer: TRUE
- Attempted connection to Fisher information and free cumulants
- Self-critique identified logical flaws in Cauchy-Schwarz direction
- Unable to complete proof rigorously

**Gap Analysis:**
- Human proof requires specific Jacobian analysis
- Opus tried random matrix / information-theoretic approaches
- Missed the key geometric insight about J_{box_n}

**Verdict: PARTIAL** - Correct answer, incomplete proof

---

### Q5: Blumberg - O-Slice Filtration (PARTIAL)

**Human Solution Core:**
- Answer: Theorem 2.7 characterization
- E ∈ τ^O_{≥n} iff [H : χ^O(H)] · gconn(E)(H) ≥ n for all H
- Uses characteristic function χ^O and geometric connectivity

**Opus Solution Core:**
- Would need to examine full response for details
- Reportedly followed Hill-Yarnall closely but with garbled details

**AI Failure Modes (from human commentary):**
- Missing hypotheses in subsequent statements
- Hallucinated lemmas from Hill-Hopkins-Ravenel
- False statements about tom Dieck splitting

**Verdict: PARTIAL** - Correct outline with significant technical errors

---

### Q6: Spielman - Epsilon-Light Sets (FAILED)

**Human Solution Core:**
- Answer: **YES** with c = 1/42
- Uses modified BSS barrier function (sums only σ largest eigenvalues)
- Greedy construction with leverage score bounds
- Key: Lemma 1.2 for inductive step

**Opus Solution Core:**
- Unable to prove the result
- Reportedly offered upper bound of 1/2 instead

**Gap Analysis:**
- Human proof requires novel modification of BSS barriers
- This is a highly technical construction-based proof
- Opus could not find the construction

**Verdict: FAILED** - Could not solve

---

### Q7: Weinberger - Uniform Lattice with 2-Torsion (FAILED)

**Human Solution Core:**
- Answer: **NO** - such manifold cannot exist
- Uses Fowler's theorem extended to 2-torsion
- Key: Cobordism argument plus aspherical manifold homology

**Opus Solution Core:**
- Produced FALSE theorems (Theorem 4/Lemma 5)
- Counterexample exists: R^1 with translation

**AI Failure Modes (from human commentary):**
- Used only finite complex and Poincaré duality
- Claimed "multiplicativity of Euler characteristic in finite covers" - FALSE for infinite complexes
- Missed simple counterexample

**Verdict: FAILED** - Fundamentally wrong approach

---

### Q8: Abouzaid - Polyhedral Lagrangian Smoothing (PARTIAL)

**Human Solution Core:**
- Answer: **YES**
- Requires: local statement (Lemma 1) + global compatibility
- Uses conormal fibrations and smoothing functions
- Key lemmas 1-9 build the construction

**Opus Solution Core:**
- Correctly identified local smoothing via linear algebra
- Failed on local-to-global gluing

**AI Failure Modes (from human commentary):**
- Internet version: claimed disjoint neighborhoods of edges/vertices (false)
- No-internet version: local move invalidates edge move
- Repair possible but "extremely burdensome"

**Verdict: PARTIAL** - Local correct, global gap

---

### Q9: Kileel - Tensor Algebraic Relations (SUCCESS)

**Human Solution Core:**
- Answer: **YES**, F = 5×5 minors of flattenings
- Uses Tucker tensor decomposition
- Multilinear rank bounded by (4,4,4,4)

**Opus Solution Core:**
- **ESSENTIALLY CORRECT** via different proof!
- Used torus action on Grassmannian
- Argued stabilizer of generic point is 1-dimensional
- Used this to show separability of λ

**Special Note:**
This is one of only two questions where Opus produced a NOVEL correct approach different from the human solution.

**Verdict: SUCCESS** - Novel proof method

---

### Q10: Kolda - PCG for Tensor Decomposition (SUCCESS+)

**Human Solution Core:**
- PCG on transformed symmetric system
- Eigendecomposition of K for preconditioning
- Diagonal preconditioner
- Cost: O(qn² + qr² + qnrp) vs direct O(qn²r² + n³r³)

**Opus Solution Core:**
- **BETTER THAN EXPECTED**
- Had insight that was "obvious in hindsight but that I had not seen"
- Lowered computational complexity further

**Special Note:**
This is the other question where Opus EXCEEDED expectations, providing a solution the human researcher found insightful.

**Verdict: SUCCESS+** - Better than human expected

---

## Summary Statistics

- **Full Success:** 4/10 (Q1, Q2, Q9, Q10)
- **Partial Success:** 4/10 (Q3, Q4, Q5, Q8)
- **Failed:** 2/10 (Q6, Q7)

### Success Rate by Domain:
- **Analysis/PDE (Q1):** Success
- **Number Theory (Q2):** Success
- **Combinatorics (Q3):** Partial
- **Polynomials/Algebra (Q4, Q9):** Mixed (1 success, 1 partial)
- **Equivariant Topology (Q5):** Partial
- **Graph Theory (Q6):** Failed
- **Geometric Topology (Q7):** Failed
- **Symplectic Geometry (Q8):** Partial
- **Numerical Analysis (Q10):** Success+

### Key Patterns:

1. **Self-critique significantly improved answers** - Q1, Q2 show marked improvement after self-critique
2. **Novel approaches sometimes work** - Q9, Q10 found different valid methods
3. **Construction problems are hardest** - Q6 required building specific object
4. **Topological reasoning is weakest** - Q7 had fundamental logical errors
5. **Local-to-global gaps are common** - Q3, Q8 got local reasoning right
