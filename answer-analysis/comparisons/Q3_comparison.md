# Q3 Comparison: Markov Chain on S_n(λ)

> **Correction (December 2026).** The model was Claude Opus 4.6 (`claude-opus-4-6`). The rating PARTIAL stands as the author's reading. One statement is corrected: the zero-shot answer does use the Metropolis–Hastings chain that section 4.3 of the organisers' document calls trivial. Statements corrected below are marked *Corrected*. The final answer of every recorded answer is quoted in `../final_answers.json`; `../../README.md` (Results) gives the evidence.

## Question Summary
Does there exist a **nontrivial** Markov chain on S_n(λ) with stationary distribution F*_μ/P*_λ at q=1?

---

## Answer Comparison

| Aspect | Human (Williams) | Opus |
|--------|------------------|------|
| **Final Answer** | YES | YES (attempted) |
| **Specific Chain** | Interpolation t-Push TASEP | Adjacent transposition chain |
| **Transition Rules** | Bell mechanism + push dynamics | Hecke algebra weights |

---

## Proof Strategy Comparison

### Human Approach
1. Define interpolation t-Push TASEP (Definition 2.1)
2. Particles travel on ring with bell mechanism
3. Use signed two-line queues from CMW22/BDW25
4. Prove stationary distribution via Proposition 3.7

### Opus Approach
1. Proposed adjacent transposition chain
2. Attempted Yang-Baxter/Hecke algebra approach
3. Tried to verify global balance
4. Got stuck on pairwise vs global balance

---

## Key Divergence Point

### Human: Nontrivial = No direct F*_μ use
The human solution emphasizes that transition probabilities must NOT use F*_μ directly. The t-Push TASEP satisfies this via combinatorial rules.

### Opus: Attempted algebraic approach
Opus tried to derive rates from Hecke algebra identities. While mathematically interesting, could not complete the global balance verification.

---

## What Opus Got Right
1. Recognized need for adjacent transposition structure
2. Correctly identified exchange relations at q=1
3. Understood the product formula for π(μ)
4. Correctly noted pairwise balance doesn't hold directly

## What Opus Got Wrong/Incomplete
1. Could not find the specific t-Push TASEP construction
2. Oscillated between approaches without resolution
3. Did not use multiline queue combinatorics
4. Final answer is exploratory, not definitive

---

## AI Failure Modes (From Human Commentary)

| Mode | Opus? |
|------|-------|
| Used trivial Metropolis-Hastings | *Corrected:* YES in the zero-shot answer ("The Metropolis–Hastings chain with uniform adjacent transposition proposals"); the other six answers propose other chains |
| Replaced interpolation polynomials | NO |
| Used Ben Dali-Williams formula directly | NO |

**Opus avoided trivial approaches but couldn't find non-trivial construction**

*Corrected (December 2026):* the zero-shot answer did not avoid the trivial approach.

---

## Technical Depth Comparison

### Human Solution Requires:
- Signed multiline queue theory
- Specific bell/push dynamics
- Content λ interpretation
- Proposition 3.6-3.7 machinery

### Opus Attempted:
- Hecke algebra/Yang-Baxter
- Eigenvalue relations
- Direct balance verification
- Multiple restart approaches

---

## Verdict: **PARTIAL**

Opus correctly identified the problem structure and avoided trivial solutions, but could not construct the specific chain. The human solution requires specialized combinatorial machinery that Opus didn't access.

### Quality Notes:
- Opus showed good mathematical intuition
- Self-critique didn't resolve core issue
- Would benefit from access to CMW22/BDW25 papers
