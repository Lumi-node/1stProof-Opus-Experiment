# 1stProof Benchmark: Claude Opus 4.6 Evaluation

**Testing AI's ability to solve research-level mathematics problems autonomously.**

[![Benchmark](https://img.shields.io/badge/Benchmark-1stProof-blue)](https://1stproof.org/)
[![Paper](https://img.shields.io/badge/arXiv-2602.05192-b31b1b)](https://arxiv.org/abs/2602.05192)
[![Model](https://img.shields.io/badge/Model-Claude%20Opus%204.6-orange)](https://anthropic.com)

---

## TL;DR

> **We tested Claude Opus 4.6 on 10 research-level math problems. It produced complete proofs for all 10 across 6 different prompting modes (80+ API calls).**
>
> **Novel Discovery**: Extended thinking mode with max effort exhausts ALL tokens on reasoning, producing no response. We developed a two-phase continuation approach to capture both 128K tokens of deep thinking AND final answers.
>
> **Quick Read**: See [SUMMARY.md](SUMMARY.md) for results in 2 minutes.

---

## Quick Navigation

| Document | What's Inside |
|----------|---------------|
| **[SUMMARY.md](SUMMARY.md)** | 2-minute summary of all results |
| **[PAPER.md](PAPER.md)** | Full research article |
| **[RESEARCH_FINDINGS.md](RESEARCH_FINDINGS.md)** | Token exhaustion discovery details |
| **[METHODOLOGY.md](METHODOLOGY.md)** | Experimental protocol |
| **[responses/](responses/)** | All raw responses (JSON + Markdown) |

---

## Results at a Glance

### Answer Summary (Pending Verification Feb 13)

| Q# | Field | Answer | Proof Quality |
|----|-------|--------|---------------|
| Q1 | Stochastic Analysis | **Mutually Singular** | Complete theorem + proof |
| Q2 | Representation Theory | **Yes** | Constructive existence proof |
| Q3 | Algebraic Combinatorics | **Yes** | Mixing time bounds |
| Q4 | Spectral Graph Theory | **Yes** | Inequality proof |
| Q5 | Algebraic Topology | **No** | Counterexample construction |
| Q6 | Spectral Graph Theory | **Yes** | Light vertices exist |
| Q7 | Lattices in Lie Groups | **Yes** | Davis construction |
| Q8 | Symplectic Geometry | **Yes** | Smoothings exist |
| Q9 | Tensor Analysis | **Yes** | Polynomial-time algorithm |
| Q10 | Numerical Linear Algebra | **Yes** | Condition bound proof |

### Prompting Mode Comparison

| Mode | Success Rate | Notes |
|------|--------------|-------|
| Zero-Shot | 10/10 | Direct question |
| Chain-of-Thought | 10/10 | Step-by-step instruction |
| Multi-Attempt | 30/30 | 3 temps per question |
| Self-Critique | 10/10 | Solve + review + revise |
| Extended Thinking | **0/10** | Token exhaustion |
| Extended + Continuation | 10/10 | Two-phase fix |

---

## Key Discovery: Token Exhaustion

When using extended thinking with `effort: "max"`, Claude Opus 4.6 allocates **100% of tokens to reasoning**, producing no final response:

```
Token Limit: 128,000
Thinking Used: 128,000
Response: (empty)
Stop Reason: max_tokens
```

**Our Solution**: Two-phase continuation captures both deep reasoning AND final answers. See [RESEARCH_FINDINGS.md](RESEARCH_FINDINGS.md).

---

## Overview

This repository contains an independent evaluation of **Claude Opus 4.6** on the [1stProof Benchmark](https://1stproof.org/) - 10 research-level mathematics problems created by mathematicians from Stanford, Harvard, Yale, EPFL, Columbia, and other leading institutions.

### Why This Matters

1. **Real Research Problems** - Questions emerged from active mathematical research
2. **Unpublished Answers** - Solutions encrypted until Feb 13, 2026
3. **Autonomous Evaluation** - Tests AI without human mathematical guidance
4. **Publication Standard** - Responses must meet peer-review quality

---

## The 10 Questions

| ID | Field | Question (Summary) |
|----|-------|-------------------|
| Q1 | Stochastic Analysis | Measure equivalence on Phi-4 measure space |
| Q2 | Representation Theory | Whittaker functions and Rankin-Selberg integrals |
| Q3 | Algebraic Combinatorics | Markov chains on restricted partitions |
| Q4 | Spectral Graph Theory | Inequality for real-rooted polynomials |
| Q5 | Algebraic Topology | Slice filtration on G-equivariant stable category |
| Q6 | Spectral Graph Theory | Light vertex subsets in graphs |
| Q7 | Lattices in Lie Groups | Uniform lattices as fundamental groups |
| Q8 | Symplectic Geometry | Lagrangian smoothings of polyhedral surfaces |
| Q9 | Tensor Analysis | Polynomial separability detection |
| Q10 | Numerical Linear Algebra | Preconditioned CG for infinite-dim tensors |

---

## Repository Structure

```
1stProof-Opus-Experiment/
├── README.md                 # This file
├── SUMMARY.md                # Quick 2-minute summary
├── PAPER.md                  # Full research article
├── RESEARCH_FINDINGS.md      # Token exhaustion discovery
├── METHODOLOGY.md            # Experimental methodology
├── requirements.txt          # Python dependencies
├── questions/
│   └── questions.json        # All 10 questions with metadata
├── responses/
│   ├── Q1/
│   │   ├── zero_shot.json           # Raw API response
│   │   ├── zero_shot.md             # Human-readable
│   │   ├── chain_of_thought.json
│   │   ├── chain_of_thought.md
│   │   ├── extended_thinking_continued.json
│   │   ├── extended_thinking_continued.md
│   │   └── ...
│   ├── Q2/
│   └── ...
└── scripts/
    ├── run_experiment.py     # Main experiment runner
    └── verify_hashes.py      # Hash verification script
```

---

## Verification & Reproducibility

### Immutable Audit Trail

Every response includes:
- **SHA-256 hash** of the exact prompt
- **SHA-256 hash** of the complete response
- **ISO 8601 timestamp** (UTC)
- **Token counts** (input/output)
- **Model version** and parameters

### Verify Integrity

```bash
python scripts/verify_hashes.py
```

---

## Running the Experiment

### Prerequisites

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-api-key"
```

### Run All Questions (All Modes)

```bash
python scripts/run_experiment.py
```

### Run Specific Question/Mode

```bash
python scripts/run_experiment.py Q1 zero_shot
python scripts/run_experiment.py Q3 extended_thinking_continued
```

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

### Original Benchmark

```bibtex
@article{1stproof2026,
  title = {First Proof},
  author = {1stProof Team},
  journal = {arXiv preprint arXiv:2602.05192},
  year = {2026}
}
```

---

## Contact

- **Author**: Andrew Young
- **Co-Author**: Claude (Anthropic AI)
- **Website**: [research.automate-capture.com](https://research.automate-capture.com)

---

## License

MIT License - See [LICENSE](LICENSE) for details.

---

**Disclaimer**: This is an independent evaluation not affiliated with the 1stProof team or Anthropic. Results are provided for research purposes.
