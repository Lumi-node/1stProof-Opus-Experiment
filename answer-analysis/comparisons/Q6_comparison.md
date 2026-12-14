# Q6 Comparison: Epsilon-Light Sets Existence

> **Correction (December 2026).** The model was Claude Opus 4.6 (`claude-opus-4-6`). The rating FAILED is withdrawn: this question is now not assessed. "Could not prove" and "upper bound 1/2" describe ChatGPT 5.2 Pro's answer (section 4.6 of the organisers' document). All seven recorded Opus answers say yes, as the official solution does, naming c = 1/4 (zero-shot, multi-attempt 3), 1/2 (chain of thought, extended thinking) or 1/8 (multi-attempt 2). Multi-attempts 2 and 3 define G_S by the edges leaving S rather than the edges inside S. Multi-attempt 1 stops at the output limit, and the self-critique answer ends mid-proof. The proofs were not assessed. Statements corrected below are marked *Corrected*. The final answer of every recorded answer is quoted in `../final_answers.json`; `../../README.md` (Results) gives the evidence.

## Question Summary
Does there exist c > 0 such that for every graph G and ε ∈ (0,1), there exists an ε-light subset S with |S| ≥ cε|V|?

---

## Answer Comparison

| Aspect | Human (Spielman) | Opus |
|--------|------------------|------|
| **Final Answer** | YES, c = 1/42 | *Corrected:* YES in all seven answers (first version: COULD NOT PROVE) |
| **Method** | Greedy construction | Differs between answers; not assessed |
| **Key Tool** | Modified BSS barrier | Not assessed |

---

## Human Solution: Lemma 0.1

For every weighted graph G with n vertices and 0 < ε < 1:
- There exists S ⊆ V with |S| ≥ **εn/42**
- Such that εL ⪰ L_S

---

## Proof Structure (Human)

### Key Definitions
- Leverage score: ℓ(s,t) = w(s,t)(δ_s - δ_t)^T L†(δ_s - δ_t)
- Modified BSS barrier: Φ^u_σ(A) = Σ_{i=1}^σ 1/(u - λ_i)
- Constants: δ = 21/n, φ = n/21, σ = ⌊εn/42⌋

### Core Lemma 1.2
If |S| ≤ σ, ℓ(S) ≤ 4|S|, and Φ^u_σ(S) ≤ φ, then ∃t ∉ S such that:
- Φ^{u+δ}_σ(S ∪ {t}) ≤ φ
- ℓ(S ∪ {t}) ≤ ℓ(S) + 4

### Key Innovation
**Modified BSS barrier sums only σ largest eigenvalues**, unlike original BSS which sums all eigenvalues.

---

## Why Opus Failed

*Corrected (December 2026):* the table below lists Gemini's and ChatGPT's answers, not Opus's.

### AI Failure Modes (From Human Commentary)

| AI | Failure |
|----|---------|
| Gemini | Vague proof, couldn't be made rigorous |
| GPT 5.2 Pro | "Couldn't answer the question" |
| GPT (other) | Offered upper bound 1/2 instead |

### Structural Challenge
This problem requires:
1. **Construction**: Build S greedily
2. **Barrier tracking**: Novel modification of BSS
3. **Technical lemmas**: 2.1-2.7 each non-trivial
4. **Inductive argument**: Apply Lemma 1.2 σ times

---

## Technical Depth

### Human Proof Uses:
- Batson-Spielman-Srivastava sparsifiers (2012)
- Ky Fan theorem on eigenvalue sums (1949)
- Modified trace Tr_σ
- Leverage score analysis

### Required Lemmas:
1. Lemma 2.1: Leverage score averaging
2. Claim 2.2: Leverage sum bound
3. Proposition 2.3: Tr_σ properties
4. Lemma 2.4: Barrier decrease
5. Lemma 2.5: Good vertex exists
6. Claim 2.6-2.7: Trace bounds

---

## Comparison to Other Questions

This question is similar to Q7 in that:
- It requires constructing a specific object
- The construction is highly technical
- There's no "trick" that makes it easy once seen

Unlike Q9-Q10 where Opus found alternative valid approaches, Q6 seems to require the specific BSS-modification approach. *Corrected (December 2026): the Q9 and Q10 claims are withdrawn; they describe other models' answers.*

---

## Verdict: **FAILED**

*Corrected (December 2026): withdrawn; not assessed.* The first version said: Opus could not solve this problem. The human solution requires:
1. A novel modification of the BSS barrier function
2. A specific greedy construction algorithm
3. Multiple technical lemmas working together

This is a **construction problem** where having the right idea is not enough - the entire technical machinery must be in place.

### Key Insight:
The modified barrier Φ^u_σ (summing only σ largest eigenvalues) is the key innovation. Without this, the standard BSS approach does not work.
