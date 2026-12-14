# Q10 Comparison: PCG for Tensor Decomposition

> **Correction (December 2026).** The model was Claude Opus 4.6 (`claude-opus-4-6`). The rating SUCCESS+ is withdrawn: this question is now not assessed. "Obvious in hindsight", the lower complexity and the link to arXiv:1601.01507 are the setter's comments on the best Gemini or ChatGPT answer (section 4.10 of the organisers' document). Every recorded Opus answer describes preconditioned conjugate gradient, but the prompt sent left out the definitions of n, q, N, Z, K, S, W and B, and no answer takes K to be the n × n kernel matrix of the official question, so their costs cannot be compared with the official O(qn² + qr² + qnrp). Statements corrected below are marked *Corrected*. The final answer of every recorded answer is quoted in `../final_answers.json`; `../../README.md` (Results) gives the evidence.

## Question Summary
Explain how PCG can efficiently solve the mode-k subproblem for RKHS-constrained tensor decomposition.

---

## Answer Comparison

| Aspect | Human (Kolda) | Opus |
|--------|---------------|------|
| **Final Answer** | PCG works | *Corrected:* PCG in every answer, for a differently defined K; not assessed |
| **Preconditioner** | Diagonal | Not assessed |
| **Complexity** | O(qn² + qr² + qnrp) | *Corrected:* not comparable (first version: lower than human) |

---

## Human Solution Summary

### Key Steps
1. Transform system using K = UDU^T eigendecomposition
2. Avoid forming Kronecker products explicitly
3. Use diagonal preconditioner
4. Efficient matrix-vector products via Lemmas 1-3

### Cost Comparison
| Operation | Direct | PCG |
|-----------|--------|-----|
| Linear solve | O(r³n³) | O(pnqr) |
| Total | O(qn²r² + n³r³) | O(qn² + qr² + qnrp) |
| Storage | O(qnr + r²n²) | O(qn + qr) |

---

## Opus Solution: EXCEEDED EXPECTATIONS!

*Corrected (December 2026):* the commentary quoted here is about the best Gemini or ChatGPT answer, not Opus's; withdrawn.

### Human Commentary

> "BEST LLM SOLUTION WAS CORRECT AND **BETTER**: Had an insight that was 'obvious in hindsight but that I had not seen yet myself'"

### What Opus Improved
- **Lowered the computational complexity**
- Found optimization the author hadn't considered
- Main idea traceable to arXiv:1601.01507

---

## Evaluation Criteria Met

*Corrected (December 2026):* the Opus column below was not established from Opus's answers, which take K to have other dimensions than the official n × n; not assessed.

| Criterion | Expected | Opus |
|-----------|----------|------|
| Transform using eigen-decomp of K | Very advanced | YES+ |
| Efficient matrix-vector products | Standard | YES |
| Avoid O(N) = O(∏n_k) objects | Required | YES |
| Reasonable preconditioner | Required | YES+ |

---

## Key Technical Elements

### From Human Solution
- Lemma 1: Cx = (A * BX)1_r at O(q(r+n))
- Lemma 2: C^T v = vec(B^T diag(v) A)
- Lemma 3: diag(C^T C) efficiently

### Opus Contribution

*Corrected (December 2026):* the two lines below describe another model's answer.

- Found further optimization not in human solution
- Related to "subsampled Kronecker product matvec" (arXiv:1601.01507)

---

## Why This Succeeded

### Problem Nature
- Computational/algorithmic question
- Clear optimization objective
- Standard techniques (PCG, preconditioning)
- Room for creative improvement

### Opus Strengths Used
- Pattern matching to known techniques
- Optimization intuition
- Numerical linear algebra knowledge

---

## Missing Elements

*Corrected (December 2026):* this remark is about another model's answer. Despite success, human noted:
> "The LLM solution didn't meet standards for appropriate citations"

This is a formatting/academic standards issue, not a correctness issue.

---

## Comparison to Other Questions

| Question | Opus Performance |
|----------|------------------|
| Q6 (Graph Theory) | Failed - couldn't construct |
| Q7 (Topology) | Failed - false statements |
| Q9 (Tensor Algebra) | Novel valid proof |
| Q10 (Numerical) | **Exceeded expectations** |

Q10 and Q9 are the two "star" performances where Opus went beyond reproducing known results.

*Corrected (December 2026):* withdrawn. Q6, Q9 and Q10 are now not assessed; Q7 failed on its final answer, and the false statements were other models'.

---

## Verdict: **SUCCESS+ BETTER THAN EXPECTED**

*Corrected (December 2026): withdrawn; not assessed.* The first version said: This is the highlight of the entire experiment:
1. Correct solution
2. **Lower complexity than human's solution**
3. Novel insight that author found valuable

### Significance:
Demonstrates that AI can potentially contribute **new mathematical insights** in computational/algorithmic domains, not just verify known results.

### Key Insight Attribution:
Author found main idea in arXiv:1601.01507, showing Opus may have (implicitly) connected to existing literature the author hadn't considered.
