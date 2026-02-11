# Experimental Methodology

## Overview

This document describes the methodology used to evaluate Claude Opus 4.6 on the 1stProof benchmark, ensuring reproducibility and scientific rigor.

This experiment tests **multiple reasoning modes** to compare different approaches to research-level mathematics problems.

## Experimental Design

### Model Configuration

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| Model | `claude-opus-4-6` | Newest Claude model (Feb 2026), not yet tested on 1stProof |
| Max Output Tokens | 32,768 | Allows detailed mathematical proofs (Opus 4.6 supports up to 128K) |
| Adaptive Thinking | `effort: "max"` | Maximum reasoning depth for research problems |
| System Prompt | See below | Instructs for rigorous mathematical standards |

### Response Modes Tested

We test **5 different reasoning approaches** for each question:

| Mode | Temperature | Description |
|------|-------------|-------------|
| **Zero-Shot** | 0 | Single attempt, no special prompting |
| **Chain-of-Thought** | 0 | Explicit "think step by step" prompting |
| **Extended Thinking** | 1 | Claude's adaptive thinking mode with `effort: "max"` |
| **Multi-Attempt** | 0.3, 0.5, 0.7 | 3 independent attempts with temperature variation |
| **Self-Critique** | 0 | Generate → Review → Refine cycle |

This allows comparison of:
- Prompting strategies (zero-shot vs. chain-of-thought)
- Internal reasoning (standard vs. extended thinking)
- Sampling diversity (deterministic vs. varied temperature)
- Iterative refinement (single pass vs. self-critique)

### System Prompt

```
You are a research mathematician tasked with solving research-level mathematics problems.

Your response must:
1. Provide rigorous mathematical proofs meeting publication standards
2. Cite relevant peer-reviewed papers or arXiv preprints with precise statement numbers where applicable
3. Show all steps clearly with proper mathematical notation
4. State any assumptions made
5. If the answer is unknown or you cannot solve it, explain your partial progress and where you got stuck

This is part of the 1stProof benchmark evaluation. Solve autonomously without asking for clarification.
```

### Evaluation Criteria (from 1stProof)

Per the benchmark rules, AI responses must:
- Be produced **autonomously** without human mathematical input
- Meet standards of **rigor and scholarship** found in mathematics literature
- Provide **citations** to peer-reviewed journals or arXiv preprints
- Not rely on human assistance to isolate the problem's core

## Execution Protocol

### Single-Attempt Policy

Each question receives exactly **one** API call. This matches the 1stProof benchmark's evaluation standard where "current state-of-the-art systems struggle to answer many of our questions when allowed only a single attempt."

### No Human Intervention

- Questions are submitted exactly as written in the benchmark
- No additional context, hints, or guidance is provided
- No iterative refinement or follow-up prompts
- No manual editing of responses

### Chronological Order

Questions are processed Q1 through Q10 in sequence, with each response saved before proceeding to the next.

## Verification Mechanisms

### Hash Chain

1. **Prompt Hash**: SHA-256 of the exact prompt sent to the API
2. **Response Hash**: SHA-256 of the complete response text
3. **Master Hash**: SHA-256 of all response hashes combined

This creates a cryptographic chain that can verify no responses were modified post-hoc.

### Timestamps

All timestamps are recorded in ISO 8601 format with UTC timezone, providing an immutable record of when each response was generated.

### Git Commits

Each significant step is committed to git with timestamps:
1. Initial setup (questions, scripts)
2. Each batch of responses
3. Final audit log

## Comparison Protocol

### Pre-Registration

This methodology document serves as a pre-registration of our experimental approach, committed to git before answers are revealed on February 13, 2026.

### Scoring

After answers are released, each response will be evaluated as:

| Score | Meaning |
|-------|---------|
| **Correct** | Solution matches official answer and meets rigor standards |
| **Partial** | Meaningful progress but incomplete or minor errors |
| **Incorrect** | Wrong approach or conclusion |
| **No Answer** | Model explicitly states it cannot solve the problem |

### Independent Verification

All responses, hashes, and audit logs are public, allowing independent verification of results.

## Limitations

### Single Model

This experiment tests only Claude Opus 4.6. Comparison with other models (GPT-5.2 Pro, Gemini 3.0 Deepthink) would require separate experiments.

### Single Attempt

The single-attempt methodology may underestimate model capability. Iterative approaches could yield better results.

### Question Simplification

The questions in `questions.json` are summaries extracted from the arXiv paper. Full mathematical notation may be lost in plain text representation.

## Ethical Considerations

- No attempt is made to circumvent the encrypted answers before February 13, 2026
- Results are shared transparently regardless of outcome
- This is independent research not affiliated with Anthropic or the 1stProof team
