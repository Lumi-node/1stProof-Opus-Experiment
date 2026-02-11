# 1stProof Benchmark: Claude Opus 4.6 Evaluation

**Testing AI's ability to solve research-level mathematics problems autonomously.**

[![Benchmark](https://img.shields.io/badge/Benchmark-1stProof-blue)](https://1stproof.org/)
[![Paper](https://img.shields.io/badge/arXiv-2602.05192-b31b1b)](https://arxiv.org/abs/2602.05192)
[![Model](https://img.shields.io/badge/Model-Claude%20Opus%204.6-orange)](https://anthropic.com)

## Overview

This repository contains an independent evaluation of **Claude Opus 4.6** (Anthropic's newest model as of February 2026) on the [1stProof Benchmark](https://1stproof.org/) - a set of 10 research-level mathematics problems created by mathematicians from Stanford, Harvard, Yale, EPFL, Columbia, and other leading institutions.

### Key Details

| | |
|---|---|
| **Model Tested** | Claude Opus 4.6 (`claude-opus-4-6-20250929`) |
| **Benchmark** | 1stProof (10 research-level math questions) |
| **Experiment Date** | February 11, 2026 |
| **Answers Release** | February 13, 2026 |
| **Methodology** | Single-attempt, autonomous, no human intervention |

## Why This Matters

The 1stProof benchmark is unique because:

1. **Real Research Problems** - Questions emerged from active mathematical research, not textbook exercises
2. **Unpublished Answers** - Solutions are encrypted until Feb 13, 2026, preventing data contamination
3. **Autonomous Evaluation** - Tests if AI can solve problems without human mathematical guidance
4. **Publication Standard** - Responses must meet peer-review quality standards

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

## Repository Structure

```
1stProof-Opus-Experiment/
├── README.md                 # This file
├── METHODOLOGY.md            # Detailed experimental methodology
├── requirements.txt          # Python dependencies
├── questions/
│   └── questions.json        # All 10 questions with metadata
├── responses/
│   ├── Q1_response.json      # Raw API response with hashes
│   ├── Q1_response.md        # Human-readable response
│   └── ...
├── audit_logs/
│   └── experiment_audit.json # Master audit log with all hashes
└── scripts/
    ├── run_experiment.py     # Main experiment runner
    └── verify_hashes.py      # Hash verification script
```

## Reproducibility & Verification

### Immutable Audit Trail

Every response includes:
- **SHA-256 hash** of the exact prompt sent
- **SHA-256 hash** of the complete response
- **ISO 8601 timestamp** (UTC)
- **Token counts** (input/output)
- **Model version** and parameters

### Verify Integrity

```bash
python scripts/verify_hashes.py
```

This verifies all response hashes match the audit log.

### Master Hash

A single master hash is computed from all response hashes, providing a cryptographic commitment to the entire experiment.

## Running the Experiment

### Prerequisites

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-api-key"
```

### Run All Questions

```bash
python scripts/run_experiment.py
```

### Run Single Question

```bash
python scripts/run_experiment.py Q1
```

## Results

*Results will be added after running the experiment and compared against official answers on February 13, 2026.*

| Question | Status | Correct? |
|----------|--------|----------|
| Q1 | Pending | TBD (Feb 13) |
| Q2 | Pending | TBD (Feb 13) |
| ... | ... | ... |

## Citation

If you use this work, please cite:

```bibtex
@misc{1stproof-opus-experiment,
  author = {Young, Andrew},
  title = {1stProof Benchmark: Claude Opus 4.6 Evaluation},
  year = {2026},
  publisher = {GitHub},
  url = {https://github.com/[username]/1stProof-Opus-Experiment}
}
```

### Original Benchmark

```bibtex
@article{1stproof2026,
  title = {First Proof},
  author = {[1stProof Team]},
  journal = {arXiv preprint arXiv:2602.05192},
  year = {2026}
}
```

## Contact

- **Author**: Andrew Young
- **Website**: [research.automate-capture.com](https://research.automate-capture.com)
- **LinkedIn**: [Your LinkedIn]

## License

MIT License - See [LICENSE](LICENSE) for details.

---

**Disclaimer**: This is an independent evaluation not affiliated with the 1stProof team or Anthropic. Results are provided for research purposes.
