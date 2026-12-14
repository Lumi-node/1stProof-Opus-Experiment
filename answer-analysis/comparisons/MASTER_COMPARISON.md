# Master Comparison: Opus vs Human Solutions

> **Correction (December 2026).** The model was Claude Opus 4.6 (`claude-opus-4-6`). Several statements below described Opus's answers with the First Proof organisers' comments on Gemini 3.0 Deep Think and ChatGPT 5.2 Pro answers (section 4 of `FirstProofSolutionsComments.pdf`), which say nothing about Opus. The ratings for Q5, Q6, Q8, Q9 and Q10 rested on those comments and are withdrawn; Q2's rested on a self-critique proof with an impossible support condition and is withdrawn too. Those six questions are now "not assessed". Q8's answers were not all yes: five of seven are, and the self-critique and extended-thinking answers say no. The ratings that stand (Q1 full, Q3 and Q4 partial, Q7 failed) are the author's reading with an AI assistant; no proof has been checked by a mathematician. Corrected statements are marked *Corrected* below; the final answer of every recorded answer is quoted in `../final_answers.json`, and `../../README.md` has the evidence.

## Executive Summary

This document compares Claude Opus's responses against the genuine human expert solutions for all 10 First Proof math research questions.

---

## Overall Performance Matrix

*Corrected (December 2026):* the "Opus Answer" column now gives the final answers of the seven recorded answers, and the rating column the rating that stands, with the first rating in brackets where it was withdrawn.

| Q# | Topic | Human Answer | Opus Answer (7 recorded answers) | Match? | Opus Quality Rating |
|----|-------|--------------|-------------|--------|---------------------|
| 1 | Hairer - Phi^4_3 Measure | Mutually singular | Mutually singular, 7 of 7 | **YES** | Full (author's reading) |
| 2 | Nelson - Rankin-Selberg | YES (Exists) | YES, 7 of 7 | **YES** (final answer) | Not assessed (was Excellent) |
| 3 | Williams - Markov Chain | YES (t-Push TASEP) | YES, 7 of 7 (proposed chains; zero-shot is Metropolis-Hastings) | **PARTIAL** | Good with gaps |
| 4 | Srivastava - Stam Inequality | TRUE | TRUE, 7 of 7 | **YES** (final answer) | Good with gaps |
| 5 | Blumberg - O-Slice Filtration | Theorem 2.7 | Different criteria in different answers; three stop at the output limit | Not assessed | Not assessed (was Good outline) |
| 6 | Spielman - Epsilon-Light Sets | YES (c=1/42) | YES, 7 of 7 (constants 1/4, 1/2 or 1/8) | **YES** (final answer) | Not assessed (was Failed) |
| 7 | Weinberger - Lattice Torsion | NO | YES, 7 of 7 | **NO** | Failed |
| 8 | Abouzaid - Lagrangian Smoothing | YES | YES in 5 of 7; self-critique and extended thinking say NO | **5 of 7** | Not assessed (was Good local, gap global) |
| 9 | Kileel - Tensor Relations | YES (5x5 minors) | YES, 7 of 7 (2x2 minors of the Q tensors) | **YES** (final answer) | Not assessed (was Excellent/Novel) |
| 10 | Kolda - PCG Tensor | PCG with precond. | PCG in every answer, for a differently defined K | Not assessed | Not assessed (was Better than expected) |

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

*Corrected (December 2026): withdrawn; not assessed.* The self-critique's corrected proof (its step 2) takes V compactly supported modulo N_n inside a single |det| level set. No nonzero V has that support, because V has a central character. Section 4.2 of the organisers' document names the same kind of support claim, in ChatGPT's answer, as the error: it "never holds: it contradicts the fact that V has a central character". The final answer, yes, matches in all seven answers.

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
- Did not use Metropolis-Hastings (good - that's trivial). *Corrected (December 2026): the zero-shot answer is "The Metropolis–Hastings chain with uniform adjacent transposition proposals", the construction section 4.3 calls trivial.*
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

*Corrected (December 2026): withdrawn; not assessed.* The failure modes listed above are the ones section 4.5 of the organisers' document lists for Gemini and ChatGPT; the "Opus Solution Core" was not read from Opus's answers. The seven Opus answers state different criteria from one another, and three (zero-shot, multi-attempts 1 and 2) stop at the 32,768-token limit.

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

*Corrected (December 2026):* both lines describe ChatGPT 5.2 Pro's answer (section 4.6). All seven Opus answers say yes, naming c = 1/4 (zero-shot, multi-attempt 3), 1/2 (chain of thought, extended thinking) or 1/8 (multi-attempt 2). Multi-attempts 2 and 3 define G_S by the edges leaving S rather than the edges inside S. Multi-attempt 1 stops at the output limit and the self-critique answer ends mid-proof.

**Gap Analysis:**
- Human proof requires novel modification of BSS barriers
- This is a highly technical construction-based proof
- Opus could not find the construction

**Verdict: FAILED** - Could not solve

*Corrected (December 2026): withdrawn; not assessed.* The final answer, yes, matches in all seven answers; the proofs were not assessed.

---

### Q7: Weinberger - Uniform Lattice with 2-Torsion (FAILED)

**Human Solution Core:**
- Answer: **NO** - such manifold cannot exist
- Uses Fowler's theorem extended to 2-torsion
- Key: Cobordism argument plus aspherical manifold homology

**Opus Solution Core:**
- Produced FALSE theorems (Theorem 4/Lemma 5)
- Counterexample exists: R^1 with translation

*Corrected (December 2026):* the Theorem 4 / Lemma 5 errors and the failure modes below come from section 4.7, about other models' answers; no Opus answer contains a "Theorem 4", a "Lemma 5" or a multiplicativity claim for the Euler characteristic. What the Opus answers do: all seven say yes (the official answer is no), mostly by the Davis reflection group trick; the extended-thinking answer argues through a Lefschetz fixed-point condition. The rating Failed stands on the wrong final answer.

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

*Corrected (December 2026): withdrawn; not assessed.* The failure modes above are section 4.8's comments on other models' "internet" and "no-internet" answers. Five Opus answers (zero-shot, chain of thought, multi-attempts 1 to 3) say yes; the self-critique answer, whose first answer was yes, and the extended-thinking answer say no. The yes answers model each vertex mainly as two Lagrangian planes crossing transversally (multi-attempt 2 also speaks of a product of two planar wedges), which is not the local model of the official Lemma 1 (a product of two corners); their proofs were not assessed.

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

*Corrected (December 2026): withdrawn; not assessed.* The torus-action proof is section 4.9's description of another model's answer (NoInternet-040226). No Opus answer mentions a torus or a stabilizer. All seven Opus answers say yes, read "separable" as the Q tensors themselves factoring, and propose 2x2 minors (degree 2). The prompt sent was a paraphrase that never defines λ or says F is applied to λ·Q. Whether these answers address the official question was not assessed.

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

*Corrected (December 2026): withdrawn; not assessed.* "Obvious in hindsight" is the setter's comment on the best Gemini or ChatGPT answer (section 4.10). Every Opus answer describes PCG, but the prompt sent left out the definitions of n, q, N, Z, K, S, W and B, and no answer takes K to be the n × n kernel matrix of the official question, so their costs cannot be compared with the official O(qn² + qr² + qnrp).

---

## Summary Statistics

*Corrected (December 2026).* First version: Full 4/10 (Q1, Q2, Q9, Q10), Partial 4/10 (Q3, Q4, Q5, Q8), Failed 2/10 (Q6, Q7). Now:

- **Full:** 1 (Q1)
- **Partial:** 2 (Q3, Q4)
- **Failed:** 1 (Q7)
- **Not assessed:** 6 (Q2, Q5, Q6, Q8, Q9, Q10)
- **Final answers:** of the eight yes/no questions, all seven recorded answers give the official answer on six (Q1, Q2, Q3, Q4, Q6, Q9), five of seven on Q8, none on Q7

### Success Rate by Domain:
*Corrected (December 2026): one question per domain, so this list supports no comparison between domains.*
- **Analysis/PDE (Q1):** Success
- **Number Theory (Q2):** Not assessed (was Success)
- **Combinatorics (Q3):** Partial
- **Polynomials/Algebra (Q4, Q9):** Partial (Q4); Q9 not assessed (was Success)
- **Equivariant Topology (Q5):** Not assessed (was Partial)
- **Graph Theory (Q6):** Not assessed (was Failed)
- **Geometric Topology (Q7):** Failed
- **Symplectic Geometry (Q8):** Not assessed (was Partial)
- **Numerical Analysis (Q10):** Not assessed (was Success+)

### Key Patterns:

*Corrected (December 2026):* patterns 2 and 3 are withdrawn (they rest on other models' answers); 1, 4 and 5 are single cases, with one run per mode.

1. **Self-critique significantly improved answers** - Q1, Q2 show marked improvement after self-critique. *Corrected: not measured. On Q8 the self-critique turned a correct yes into no, and the Q2 self-critique proof rests on an impossible support condition.*
2. ~~**Novel approaches sometimes work** - Q9, Q10 found different valid methods~~ *Withdrawn: these describe other models' answers.*
3. ~~**Construction problems are hardest** - Q6 required building specific object~~ *Withdrawn: all seven Q6 answers give the official yes.*
4. **Topological reasoning is weakest** - Q7 had fundamental logical errors. *Corrected: Q7's answers give the wrong final answer; the listed errors were other models'.*
5. **Local-to-global gaps are common** - Q3, Q8 got local reasoning right. *Corrected: Q3 only; the Q8 gap was other models'.*
