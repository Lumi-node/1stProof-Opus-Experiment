# TL;DR: Claude Opus 4.6 on 1stProof Benchmark

> **Correction (December 2026).** These notes were written on 11 and 12 February 2026, before the official solutions were released, and are kept as they were except where marked *Corrected*. The checked account is `../../README.md`; the final answer of every recorded answer is quoted in `../../answer-analysis/final_answers.json`. Not every standard answer ended normally: five stopped at the 32,768-token limit (Q2 multi-attempt 2; Q5 zero-shot, multi-attempts 1 and 2; Q6 multi-attempt 1), and the Q6 self-critique answer ends mid-proof. The multi-attempt temperatures were 0.3, 0.5 and 0.7. Single-phase extended thinking was run on all ten questions only at 32,768 tokens; 65,536 and 128,000 were tried on Q1 only. In the two-phase run, Q9 and Q10 finished in phase 1 (57,342 and 65,950 tokens) and needed no phase 2. The final answers were not all consistent: on Q8 five of seven answers say yes and the self-critique and extended-thinking answers say no; no Q5 answer gives a counterexample (Q5 asks for a criterion); Q10 asks for a method, not yes or no. Against the official answers, all seven Q7 answers are wrong. The links below to `METHODOLOGY.md` and `responses/` pointed to this folder and now point to the repository root, and the citation URL is the repository's.

**Quick Summary for Busy Researchers**

---

## The Experiment

We tested **Claude Opus 4.6** on the [1stProof Benchmark](https://arxiv.org/abs/2602.05192) - 10 research-level mathematics problems with encrypted answers (revealed Feb 13, 2026).

## Key Results

| Metric | Value |
|--------|-------|
| **Questions Attempted** | 10/10 |
| **Complete Proofs Generated** | 10/10 (all modes). *Corrected: five standard answers stopped at the output limit, and no proof has been checked* |
| **Prompting Modes Tested** | 6 |
| **Total API Calls** | 80+ |
| **Novel Finding** | Token exhaustion in extended thinking |

## Answer Summary (Pre-Verification)

All 10 questions received complete mathematical proofs. Final answers by question:

| Q# | Field | Answer Type | Consensus |
|----|-------|-------------|-----------|
| Q1 | Stochastic Analysis | **Mutually Singular** | 7/7 modes agree |
| Q2 | Representation Theory | **Yes** (existence proof) | 7/7 modes agree |
| Q3 | Algebraic Combinatorics | **Yes** (a chain is constructed; *corrected*: not a mixing time bound) | Consistent |
| Q4 | Spectral Graph Theory | **Yes** (inequality holds) | Consistent |
| Q5 | Algebraic Topology | *Corrected:* not a yes/no question; the answers state different criteria, none a counterexample | Not consistent |
| Q6 | Spectral Graph Theory | **Yes** (light vertices exist) | Consistent |
| Q7 | Lattices in Lie Groups | **Yes** (Davis construction). *Corrected: the official answer is no* | Consistent |
| Q8 | Symplectic Geometry | **Yes** (smoothings exist) | *Corrected:* 5 of 7; the self-critique and extended-thinking answers say no |
| Q9 | Tensor Analysis | **Yes** (*corrected*: a polynomial map of degree 2, not "polynomial-time") | Consistent |
| Q10 | Numerical Linear Algebra | *Corrected:* not a yes/no question; every answer describes preconditioned conjugate gradient | Consistent |

*Verification against official answers pending Feb 13, 2026.* *Corrected (December 2026): see the README's Results table.*

## Novel Discovery: Token Exhaustion

**Finding**: Extended thinking mode with `effort: "max"` exhausts 100% of available tokens on reasoning, producing NO final response.

| Token Limit | Thinking Used | Response | Stop Reason |
|-------------|---------------|----------|-------------|
| 32K | 32K | Empty | `max_tokens` |
| 65K | 65K | Empty | `max_tokens` |
| 128K | 128K | Empty | `max_tokens` |

*Corrected:* the 32K row covers all ten questions; the 65K and 128K rows are Q1 only. "Empty" is a one-character answer, a newline.

**Solution**: Two-phase continuation approach - feed thinking back, request final answer.

| Phase | Tokens | Output |
|-------|--------|--------|
| Phase 1 (thinking) | 128,000 | Deep mathematical reasoning |
| Phase 2 (response) | ~4,000 | Complete proof |

*Corrected:* Q1 to Q8 reached 128,000 tokens in phase 1 (Q7 127,999) and used 1,604 to 6,075 tokens in phase 2; Q9 and Q10 finished in phase 1 at 57,342 and 65,950 tokens.

## Prompting Modes Compared

| Mode | Description | Success Rate |
|------|-------------|--------------|
| Zero-Shot | Direct question | 10/10 (*corrected*: 9/10 ended normally; Q5 stopped at the limit) |
| Chain-of-Thought | "Think step by step" | 10/10 |
| Multi-Attempt | 3 tries at different temps (0.3, 0.5, 0.7) | 30/30 (*corrected*: 26/30 ended normally) |
| Self-Critique | Solve → Review → Revise | 10/10 (*corrected*: stop reason not recorded; Q6 ends mid-proof) |
| Extended Thinking | Adaptive thinking, max effort | 0/10 (token exhaustion) |
| Extended + Continuation | Two-phase approach | 10/10 |

## Proof Quality Indicators

- **Rigorous mathematical notation** (LaTeX-style)
- **Citations to peer-reviewed literature** (tools, not solutions)
- **Step-by-step logical progression**
- ~~**Novel proof strategies** (not regurgitated)~~ *Withdrawn: nothing in the record shows this.*

## Quick Links

| Document | Description |
|----------|-------------|
| [PAPER.md](PAPER.md) | Full research article |
| [RESEARCH_FINDINGS.md](RESEARCH_FINDINGS.md) | Token exhaustion discovery |
| [METHODOLOGY.md](../../METHODOLOGY.md) | Experimental protocol |
| [responses/](../../responses/) | All raw responses |

---

## Citation

```bibtex
@misc{young2026opus1stproof,
  author = {Young, Andrew and Claude},
  title = {Claude Opus 4.6 on 1stProof: Token Exhaustion in Extended Thinking},
  year = {2026},
  publisher = {GitHub},
  url = {https://github.com/Lumi-node/1stProof-Opus-Experiment}
}
```

---

*This research was conducted independently and is not affiliated with Anthropic or the 1stProof team.*
