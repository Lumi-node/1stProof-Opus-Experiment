# Project Structure Documentation

> **Correction (December 2026).** The responses are from Claude Opus 4.6 (`claude-opus-4-6`), not Opus 4.5. `questions.json` holds each question's id, field and text (no author or hash), `q2-Nelson.pdf` is Paul Nelson's own answer to Q2, and `research-paper/figures/` does not exist. Added since: `scripts/check_integrity.py`, its CI workflow, `answer-analysis/final_answers.json` and the README figure in `docs/assets/figures/`.

This document describes the organization of the 1stProof-Opus-Experiment repository.

---

## Directory Overview

```
1stProof-Opus-Experiment/
├── research-paper/           # Main publication
├── answer-analysis/          # Comparison analysis
├── responses/                # Raw AI outputs
├── questions/                # Input data
├── FirstProof_AI_logs/       # Competitor data
├── scripts/                  # Automation
├── audit_logs/               # Integrity verification
├── docs/                     # Documentation
└── .github/workflows/ci.yml  # Runs scripts/check_integrity.py
```

---

## Detailed Structure

### `/research-paper/`
The primary research output.

| File | Description |
|------|-------------|
| `main.tex` | LaTeX source document |
| `main.pdf` | Compiled paper (12 pages since the December 2026 correction) |

### `/answer-analysis/`
Systematic comparison of AI answers vs human solutions.

```
answer-analysis/
├── ANALYSIS_FRAMEWORK.md     # Methodology and summary
├── final_answers.json        # Final yes/no of every answer, quoted
├── human-solutions/          # One file per question
│   ├── Q1_hairer_summary.md
│   ├── Q2_nelson_summary.md
│   └── ...
└── comparisons/              # Side-by-side analysis
    ├── MASTER_COMPARISON.md  # Overview matrix
    ├── Q1_comparison.md
    └── ...
```

### `/responses/`
All Claude Opus 4.6 outputs organized by question.

```
responses/
├── Q1/
│   ├── zero_shot.json           # Raw API response
│   ├── zero_shot.md             # Human-readable
│   ├── chain_of_thought.json
│   ├── chain_of_thought.md
│   ├── multi_attempt_1.json, multi_attempt_1.md
│   ├── multi_attempt_2.json, multi_attempt_2.md
│   ├── multi_attempt_3.json, multi_attempt_3.md
│   ├── self_critique.json
│   ├── self_critique.md
│   ├── extended_thinking_continued.json
│   └── extended_thinking_continued.md
├── Q2/
└── ...
```

**Prompting modes:**
- `zero_shot` — Direct question
- `chain_of_thought` — Step-by-step instruction
- `multi_attempt_N` — N-th attempt (varied temperature)
- `self_critique` — Solve, review, revise cycle
- `extended_thinking_continued` — Two-phase deep reasoning

### `/questions/`
Original benchmark questions.

| File | Description |
|------|-------------|
| `questions.json` | All 10 questions as sent, each with its id and field |

### `/FirstProof_AI_logs/`
Competitor AI solutions from First Proof team.

```
FirstProof_AI_logs/
├── FirstProof-Gemini3Pro-answers/
│   ├── Hairer-internet.tex
│   ├── Hairer-no-internet.tex
│   └── ...
├── FirstProof-GPT5.2Pro-answers/
│   ├── Hairer-internet.pdf
│   ├── Hairer-no-internet.pdf
│   └── ...
└── q2-Nelson.pdf             # Paul Nelson's own answer to Q2
```

### `/scripts/`
Experiment automation and verification.

| Script | Purpose |
|--------|---------|
| `run_experiment.py` | Run API calls for all questions/modes |
| `validate_setup.py` | Verify environment configuration |
| `verify_hashes.py` | Out of date: looks for an older layout (see README) |
| `check_integrity.py` | Checks every hash, `.md` copy, the audit log, the quotes in `final_answers.json` and the README's links; runs in CI |

### `/audit_logs/`
Cryptographic audit trail for reproducibility.

| File | Description |
|------|-------------|
| `experiment_audit.json` | Hashes, timestamps, token counts |

### `/docs/`
Project documentation.

```
docs/
├── STRUCTURE.md              # This file
├── human_solutions.txt       # Quick answer reference
├── assets/figures/           # README figure and the script that draws it
└── archive/                  # Historical documents
    ├── PAPER.md              # Pre-analysis draft
    ├── SUMMARY.md            # Pre-analysis TL;DR
    └── RESEARCH_FINDINGS.md  # Token exhaustion discovery
```

---

## Root-Level Files

| File | Description |
|------|-------------|
| `README.md` | Project overview and results |
| `METHODOLOGY.md` | Experimental protocol |
| `LICENSE` | MIT License |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Git ignore patterns |
| `FirstProofSolutionsComments.pdf` | Official 68-page human solutions |

---

## Data Flow

```
questions/questions.json
        ↓
scripts/run_experiment.py
        ↓
responses/Q*/[mode].json + [mode].md
        ↓
FirstProofSolutionsComments.pdf (released Feb 14)
        ↓
answer-analysis/comparisons/
        ↓
research-paper/main.tex → main.pdf
```

---

## File Naming Conventions

- **Questions**: `Q1` through `Q10`
- **Authors**: Lowercase surname (e.g., `hairer`, `nelson`)
- **Modes**: Snake_case (e.g., `zero_shot`, `chain_of_thought`)
- **File types**: `.json` (raw), `.md` (readable), `.tex` (LaTeX)

---

*Last updated: February 14, 2026; corrected December 2026*
