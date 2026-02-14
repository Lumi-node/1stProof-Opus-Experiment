# Novel Proofs and False Theorems: AI Mathematical Reasoning at the Research Frontier

**An independent evaluation of Claude Opus 4.5 on the First Proof Challenge**

[![Paper](https://img.shields.io/badge/Paper-PDF-red)](research-paper/main.pdf)
[![Benchmark](https://img.shields.io/badge/Benchmark-1stProof-blue)](https://1stproof.org/)
[![arXiv](https://img.shields.io/badge/arXiv-2602.05192-b31b1b)](https://arxiv.org/abs/2602.05192)

---

## Overview

This repository contains a comprehensive evaluation of **Claude Opus 4.5** on the [First Proof Challenge](https://1stproof.org/) — 10 research-level mathematics problems from leading mathematicians at Stanford, Harvard, Yale, EPFL, Columbia, and other institutions.

**Key Finding**: Claude Opus 4.5 achieved **4 full successes** (including one solution that *exceeded* the human reference), **4 partial successes**, and **2 failures** across diverse mathematical domains.

---

## Results Summary

| Rating | Questions | Performance |
|--------|-----------|-------------|
| **Exceeded** | Q10 (Numerical LA) | Lower complexity than human solution |
| **Full Success** | Q1, Q2, Q9 | Correct answer with valid proof |
| **Partial Success** | Q3, Q4, Q5, Q8 | Correct approach, incomplete proof |
| **Failed** | Q6, Q7 | Incorrect answer or false theorems |

### Highlights

- **Q10 (Kolda)**: AI solution had *lower computational complexity* than the human reference — "an obvious insight I hadn't seen" (problem author)
- **Q9 (Kileel)**: Novel proof via Grassmannian geometry, different from human's Tucker decomposition
- **Q1 (Hairer)**: Self-critique mechanism caught and corrected initial errors
- **Q7 (Weinberger)**: Generated mathematically false theorems about Euler characteristics

---

## Repository Structure

```
1stProof-Opus-Experiment/
├── research-paper/
│   ├── main.pdf              # Full research paper
│   └── main.tex              # LaTeX source
├── answer-analysis/
│   ├── ANALYSIS_FRAMEWORK.md # Analysis methodology
│   ├── human-solutions/      # Summaries of official solutions
│   │   └── Q1-Q10_*_summary.md
│   └── comparisons/          # Side-by-side comparisons
│       ├── MASTER_COMPARISON.md
│       └── Q1-Q10_comparison.md
├── responses/                # All Opus responses (JSON + Markdown)
│   ├── Q1/ ... Q10/
│   │   ├── zero_shot.md
│   │   ├── chain_of_thought.md
│   │   ├── self_critique.md
│   │   ├── multi_attempt_*.md
│   │   └── extended_thinking_continued.md
├── questions/
│   └── questions.json        # Original questions with metadata
├── FirstProof_AI_logs/       # Competitor AI solutions (Gemini, GPT)
├── FirstProofSolutionsComments.pdf  # Official human solutions
├── METHODOLOGY.md            # Experimental protocol
├── scripts/                  # Experiment automation
└── docs/
    ├── human_solutions.txt   # Quick reference
    └── archive/              # Pre-analysis documentation
```

---

## Key Findings

### 1. Self-Critique Dramatically Improves Proofs
Questions Q1 and Q2 showed marked improvement when using the self-critique prompting mode, where the model reviews and revises its own work.

### 2. Novel Approaches Sometimes Work
Q9 and Q10 demonstrate that AI can find *valid alternative proofs* not present in human solutions — and occasionally surpass them.

### 3. Construction Problems Are Hardest
Q6 required a specific BSS graph modification that AI couldn't construct from first principles.

### 4. Topological Reasoning Is Weakest
Q7 produced false mathematical statements about Euler characteristic multiplicativity.

### 5. Local-to-Global Gaps Are Common
Q3 and Q8 showed correct local reasoning but failed on global compatibility arguments.

---

## Prompting Modes Tested

| Mode | Description | Best For |
|------|-------------|----------|
| `zero_shot` | Direct question | Baseline |
| `chain_of_thought` | Step-by-step instruction | Clear structure |
| `multi_attempt` | Three attempts, varying temperature | Sampling diversity |
| `self_critique` | Solve → Review → Revise | Error correction |
| `extended_thinking` | 128K token deep reasoning | Complex proofs |

---

## Technical Discovery: Token Exhaustion

Extended thinking mode with `effort: "max"` exhausts 100% of tokens on reasoning, producing no final response. We developed a **two-phase continuation approach** to capture both deep reasoning and final answers.

See [METHODOLOGY.md](METHODOLOGY.md) for details.

---

## Data Sources

| Source | Description |
|--------|-------------|
| [FirstProofSolutionsComments.pdf](FirstProofSolutionsComments.pdf) | Official 68-page human solutions (released Feb 14, 2026) |
| [responses/](responses/) | All Claude Opus 4.5 responses |
| [FirstProof_AI_logs/](FirstProof_AI_logs/) | Competitor solutions (Gemini 3.0, GPT 5.2) |

---

## Quick Start

### Read the Paper
```bash
open research-paper/main.pdf
```

### Browse Comparisons
```bash
cat answer-analysis/comparisons/MASTER_COMPARISON.md
```

### Run Verification
```bash
python scripts/verify_hashes.py
```

---

## Citation

```bibtex
@article{young2026novelproofs,
  title   = {Novel Proofs and False Theorems: Evaluating AI Mathematical
             Reasoning at the Research Frontier},
  author  = {Young, Andrew},
  year    = {2026},
  month   = {February},
  note    = {Independent evaluation of Claude Opus 4.5 on First Proof Challenge}
}
```

---

## Contact

- **Author**: Andrew Young
- **Email**: andrew@automate-capture.com
- **Affiliation**: Independent Researcher

---

## License

MIT License — See [LICENSE](LICENSE) for details.

---

*This is an independent evaluation not affiliated with the First Proof team or Anthropic.*
