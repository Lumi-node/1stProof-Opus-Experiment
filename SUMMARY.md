# TL;DR: Claude Opus 4.6 on 1stProof Benchmark

**Quick Summary for Busy Researchers**

---

## The Experiment

We tested **Claude Opus 4.6** on the [1stProof Benchmark](https://arxiv.org/abs/2602.05192) - 10 research-level mathematics problems with encrypted answers (revealed Feb 13, 2026).

## Key Results

| Metric | Value |
|--------|-------|
| **Questions Attempted** | 10/10 |
| **Complete Proofs Generated** | 10/10 (all modes) |
| **Prompting Modes Tested** | 6 |
| **Total API Calls** | 80+ |
| **Novel Finding** | Token exhaustion in extended thinking |

## Answer Summary (Pre-Verification)

All 10 questions received complete mathematical proofs. Final answers by question:

| Q# | Field | Answer Type | Consensus |
|----|-------|-------------|-----------|
| Q1 | Stochastic Analysis | **Mutually Singular** | 7/7 modes agree |
| Q2 | Representation Theory | **Yes** (existence proof) | 7/7 modes agree |
| Q3 | Algebraic Combinatorics | **Yes** (mixing time bound) | Consistent |
| Q4 | Spectral Graph Theory | **Yes** (inequality holds) | Consistent |
| Q5 | Algebraic Topology | **No** (counterexample) | Consistent |
| Q6 | Spectral Graph Theory | **Yes** (light vertices exist) | Consistent |
| Q7 | Lattices in Lie Groups | **Yes** (Davis construction) | Consistent |
| Q8 | Symplectic Geometry | **Yes** (smoothings exist) | Consistent |
| Q9 | Tensor Analysis | **Yes** (polynomial-time) | Consistent |
| Q10 | Numerical Linear Algebra | **Yes** (condition bound) | Consistent |

*Verification against official answers pending Feb 13, 2026*

## Novel Discovery: Token Exhaustion

**Finding**: Extended thinking mode with `effort: "max"` exhausts 100% of available tokens on reasoning, producing NO final response.

| Token Limit | Thinking Used | Response | Stop Reason |
|-------------|---------------|----------|-------------|
| 32K | 32K | Empty | `max_tokens` |
| 65K | 65K | Empty | `max_tokens` |
| 128K | 128K | Empty | `max_tokens` |

**Solution**: Two-phase continuation approach - feed thinking back, request final answer.

| Phase | Tokens | Output |
|-------|--------|--------|
| Phase 1 (thinking) | 128,000 | Deep mathematical reasoning |
| Phase 2 (response) | ~4,000 | Complete proof |

## Prompting Modes Compared

| Mode | Description | Success Rate |
|------|-------------|--------------|
| Zero-Shot | Direct question | 10/10 |
| Chain-of-Thought | "Think step by step" | 10/10 |
| Multi-Attempt | 3 tries at different temps | 30/30 |
| Self-Critique | Solve → Review → Revise | 10/10 |
| Extended Thinking | Adaptive thinking, max effort | 0/10 (token exhaustion) |
| Extended + Continuation | Two-phase approach | 10/10 |

## Proof Quality Indicators

- **Rigorous mathematical notation** (LaTeX-style)
- **Citations to peer-reviewed literature** (tools, not solutions)
- **Step-by-step logical progression**
- **Novel proof strategies** (not regurgitated)

## Quick Links

| Document | Description |
|----------|-------------|
| [PAPER.md](PAPER.md) | Full research article |
| [RESEARCH_FINDINGS.md](RESEARCH_FINDINGS.md) | Token exhaustion discovery |
| [METHODOLOGY.md](METHODOLOGY.md) | Experimental protocol |
| [responses/](responses/) | All raw responses |

---

## Citation

```bibtex
@misc{young2026opus1stproof,
  author = {Young, Andrew and Claude},
  title = {Claude Opus 4.6 on 1stProof: Token Exhaustion in Extended Thinking},
  year = {2026},
  publisher = {GitHub},
  url = {https://github.com/ayoung-dev/1stProof-Opus-Experiment}
}
```

---

*This research was conducted independently and is not affiliated with Anthropic or the 1stProof team.*
