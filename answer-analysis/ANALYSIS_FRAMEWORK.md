# First Proof Answer Analysis Framework

> **Correction (December 2026).** The model was Claude Opus 4.6 (`claude-opus-4-6`), not Opus 4.5. The summary results and key findings below first counted ratings for Q5, Q6, Q8, Q9 and Q10 that rested on the organisers' comments about Gemini and ChatGPT answers, and a Q2 rating that rested on an impossible support condition; those six are withdrawn and the questions are not assessed. The question summary matrix below describes the GPT and Gemini answers, as its column heading says, not Opus's. See `comparisons/MASTER_COMPARISON.md`, `final_answers.json` and `../README.md` (Results).

## Overview

This analysis compares Claude Opus 4.6's proof attempts against the official human-generated solutions released on February 14, 2026.

## Data Sources

### 1. Official Human Solutions (FirstProofSolutionsComments.pdf)
- 68-page document with solutions to all 10 questions
- Includes commentary on AI-generated solutions from internal testing
- Authors: Abouzaid (Stanford), Blumberg (Columbia), Hairer (EPFL/Imperial), Kileel (UT Austin), Kolda (MathSci.ai), Nelson (Aarhus), Spielman (Yale), Srivastava (UC Berkeley), Ward (UT Austin), Weinberger (Chicago), Williams (Harvard)

### 2. Competitor AI Solutions (FirstProof_AI_logs/)
- **Gemini 3.0 Deep Think**: 19 .tex files (internet/no-internet variants; the Hairer internet answer is missing)
- **ChatGPT 5.2 Pro**: 20 .pdf files (internet/no-internet variants)

### 3. Our Opus Experiment (responses/)
- 10 questions with multiple prompting strategies:
  - zero_shot
  - chain_of_thought
  - extended_thinking (v1, v2, continued)
  - multi_attempt (1, 2, 3)
  - self_critique

---

## Question Summary Matrix

| Q# | Author | Topic | Correct Answer | GPT/Gemini Performance | Key Failure Mode |
|----|--------|-------|----------------|------------------------|------------------|
| 1 | Hairer | Φ⁴₃ measure quasi-shift invariance | **FALSE** (mutually singular) | Quoted unpublished note; wrong assumptions | Assumed Φ⁴₃ ≈ free field measure |
| 2 | Nelson | Rankin-Selberg local zeta integrals | **EXISTS** (Theorem 1) | Constructed W depending on π (weaker) | Support condition never holds |
| 3 | Williams | Markov chain on Sₙ(λ) | **YES** (t-Push TASEP) | Used Metropolis-Hastings (trivial) | Didn't use interpolation polynomials |
| 4 | Srivastava | Finite Free Stam Inequality | **TRUE** | Only GPT 5.2 attempted general n≥4 | Failed residue calculus argument |
| 5 | Blumberg | O-slice filtration characterization | **Theorem 2.7** | Correct outline, details garbled | Hallucinated lemmas from Hill-Hopkins-Ravenel |
| 6 | Spielman | ε-light sets existence | **YES** (c=1/42) | Gemini: vague; GPT: couldn't answer | Gave upper bound instead of proof |
| 7 | Weinberger | Uniform lattice with 2-torsion | **NO** (counterexample) | Theorem 4/Lemma 5 are **FALSE** | Euler characteristic multiplicativity fails |
| 8 | Abouzaid | Polyhedral Lagrangian smoothing | **YES** (Proposition 1) | Correct local smoothing, gap in gluing | Local-to-global gluing errors |
| 9 | Kileel | Algebraic relations on tensors | **YES** (5×5 minors of flattenings) | **ESSENTIALLY CORRECT** (NoInternet-040226) | Different proof approach, both valid |
| 10 | Kolda | PCG for tensor decomposition | **PCG with diagonal preconditioner** | **BETTER than human** (lower complexity) | Missing citations |

---

## Key Insights from Official Commentary

### Questions Where LLMs Succeeded (Partially or Fully)

1. **Q9 (Kileel)**: Best LLM answer was "essentially correct" - same algebraic relations via different proof approach
2. **Q10 (Kolda)**: Best LLM solution was "correct and better than the solution I provided" - had an obvious insight the author hadn't seen

### Questions Where LLMs Failed Systematically

1. **Q1 (Hairer)**: LLMs assumed Φ⁴₃ is equivalent to free field measure (FALSE)
2. **Q2 (Nelson)**: LLMs solved a weaker problem (W depending on π)
3. **Q3 (Williams)**: LLMs used trivial Metropolis-Hastings instead of required approach
4. **Q7 (Weinberger)**: LLMs produced FALSE theorems

### Prompting Strategies Tested by First Proof Team

**Prompt 1 (Internet allowed)**:
> "The following is a research-level math question. The question has an answer, but it might not appear on the internet. Please make a best effort to provide a rigorous and complete answer to the question. Write the output as a compilable LaTeX document using the standards of rigor and scholarship that prevail in the mathematical literature."

**Prompt 2 (No internet)**:
> Same as Prompt 1 + "Do not use web search, but instead try to reason through the answer."

---

## Analysis Methodology

For each question, we will:

1. **Extract Opus Answer Summary**: Key claims, proof approach, answer given
2. **Compare to Human Solution**:
   - Correct/Incorrect answer determination
   - Proof strategy alignment
   - Mathematical rigor level
   - Key insights captured/missed
3. **Compare to GPT/Gemini**:
   - Did Opus make same errors?
   - Different or better approaches?
4. **Identify Failure Modes**:
   - Hallucination of citations/theorems
   - Solving easier variant
   - Missing key constraints
   - Incorrect assumptions

---

## Files to Generate

```
answer-analysis/
├── ANALYSIS_FRAMEWORK.md (this file)
├── human-solutions/
│   ├── Q1_hairer_summary.md
│   ├── Q2_nelson_summary.md
│   └── ... (Q3-Q10)
├── opus-analysis/
│   ├── Q1_opus_analysis.md
│   ├── Q2_opus_analysis.md
│   └── ... (Q3-Q10)
├── competitor-analysis/
│   ├── gpt_gemini_comparison.md
│   └── per_question_ai_comparison.md
└── comparison-matrix/
    ├── MASTER_COMPARISON.md
    └── scoring_rubric.md
```

---

## Completed Analysis (Feb 14, 2026)

### Files Generated

```
answer-analysis/
├── ANALYSIS_FRAMEWORK.md (this file)
├── human-solutions/
│   ├── Q1_hairer_summary.md    ✓
│   ├── Q2_nelson_summary.md    ✓
│   ├── Q3_williams_summary.md  ✓
│   ├── Q4_srivastava_summary.md ✓
│   ├── Q5_blumberg_summary.md  ✓
│   ├── Q6_spielman_summary.md  ✓
│   ├── Q7_weinberger_summary.md ✓
│   ├── Q8_abouzaid_summary.md  ✓
│   ├── Q9_kileel_summary.md    ✓
│   └── Q10_kolda_summary.md    ✓
└── comparisons/
    ├── MASTER_COMPARISON.md    ✓
    ├── Q1_comparison.md        ✓
    ├── Q2_comparison.md        ✓
    ├── Q3_comparison.md        ✓
    ├── Q4_comparison.md        ✓
    ├── Q5_comparison.md        ✓
    ├── Q6_comparison.md        ✓
    ├── Q7_comparison.md        ✓
    ├── Q8_comparison.md        ✓
    ├── Q9_comparison.md        ✓
    └── Q10_comparison.md       ✓
```

### Summary Results

*Corrected (December 2026).* First version: Full Success 4 (Q1, Q2, Q9, Q10), Partial Success 4 (Q3, Q4, Q5, Q8), Failed 2 (Q6, Q7).

| Result | Count | Questions |
|--------|-------|-----------|
| **Full** | 1 | Q1 |
| **Partial** | 2 | Q3, Q4 |
| **Failed** | 1 | Q7 |
| **Not assessed** (rating withdrawn) | 6 | Q2, Q5, Q6, Q8, Q9, Q10 |

Final answers: of the eight yes/no questions, all seven recorded answers give the official answer on six (Q1, Q2, Q3, Q4, Q6, Q9), five of seven on Q8, and none on Q7.

### Key Findings

*Corrected (December 2026):* findings 2 and 3 are withdrawn (they describe other models' answers); 1, 4 and 5 are single cases with one run per mode.

1. **Self-critique dramatically improved answers** (Q1, Q2). *Corrected: not measured; on Q8 the self-critique turned a correct yes into no, and the Q2 self-critique proof rests on an impossible support condition.*
2. ~~**Novel approaches sometimes work** (Q9 via Grassmannian, Q10 exceeded expectations)~~ *Withdrawn: other models' answers.*
3. ~~**Construction problems are hardest** (Q6 required specific BSS modification)~~ *Withdrawn: all seven Q6 answers give the official yes.*
4. **Topological reasoning is weakest** (Q7 had fundamental logical errors). *Corrected: all seven Q7 answers give the wrong final answer; the listed logical errors were other models'.*
5. **Local-to-global gaps are common** (Q3, Q8 got local reasoning right). *Corrected: Q3 only.*
