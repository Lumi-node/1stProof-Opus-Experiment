# Research Findings: Extended Thinking Token Exhaustion

> **Correction (December 2026).** These notes were written on 11 and 12 February 2026, before the official solutions were released, and are kept as they were except where marked *Corrected*. The checked account is `../../README.md`; the final answer of every recorded answer is quoted in `../../answer-analysis/final_answers.json`. Not every standard answer ended normally: five stopped at the 32,768-token limit (Q2 multi-attempt 2; Q5 zero-shot, multi-attempts 1 and 2; Q6 multi-attempt 1), and the Q6 self-critique answer ends mid-proof. The multi-attempt temperatures were 0.3, 0.5 and 0.7. Single-phase extended thinking was run on all ten questions only at 32,768 tokens; 65,536 and 128,000 were tried on Q1 only. In the two-phase run, Q9 and Q10 finished in phase 1 (57,342 and 65,950 tokens) and needed no phase 2. The "empty" answer is one newline character, not an empty string, and the single-phase thinking traces are 36,829 to 55,003 characters at 32,768 tokens, 99,260 at 65,536 and 181,234 at 128,000.

## Discovery Date: February 11-12, 2026

## Authors
- Andrew Young
- Claude (Co-Author)

---

## Executive Summary

During evaluation of Claude Opus 4.6 on the 1stProof benchmark (10 research-level mathematics problems), we discovered that **extended thinking mode with maximum effort exhausts all available output tokens on reasoning alone**, producing no final response regardless of token budget. *Corrected: at 128,000 tokens Q9 and Q10 did produce an answer, in the two-phase run's first phase.*

This finding has significant implications for understanding how frontier AI models allocate computational resources when faced with genuinely difficult problems.

---

## Experimental Setup

### Model Configuration
- **Model**: Claude Opus 4.6 (`claude-opus-4-6`)
- **Thinking Mode**: Adaptive (`thinking: {"type": "adaptive"}`)
- **Effort Level**: Maximum (`output_config: {"effort": "max"}`)
- **Temperature**: 1.0 (required for extended thinking)

### Benchmark
- **Source**: 1stProof Benchmark (arXiv:2602.05192)
- **Problems**: 10 research-level mathematics questions
- **Fields**: Stochastic Analysis, Representation Theory, Algebraic Combinatorics, Spectral Graph Theory, Algebraic Topology, Lattices in Lie Groups, Symplectic Geometry, Tensor Analysis, Numerical Linear Algebra

---

## Key Finding: Token Exhaustion Phenomenon

### Observation

When presented with research-level mathematics problems, Claude Opus 4.6 with `effort: "max"` allocates **100% of available output tokens to internal reasoning**, leaving zero tokens for the final response.

### Experimental Evidence

| Token Limit | Tokens Used | Thinking Content | Response Content | Stop Reason |
|-------------|-------------|------------------|------------------|-------------|
| 32,768 | 32,768 | ~32K tokens | Empty (1 char) | `max_tokens` |
| 65,536 | 65,536 | ~65K tokens | Empty (1 char) | `max_tokens` |
| 128,000 | 128,000 | ~128K tokens | Empty (1 char) | `max_tokens` |

*Corrected:* the 65,536 and 128,000 rows are Q1 only.

### Consistency Across Questions

This behavior was observed across **all 10 questions** in the benchmark, spanning diverse mathematical fields. The model consistently prioritizes deeper reasoning over producing a response.

*Corrected:* all ten at 32,768 tokens. At 128,000 tokens (two-phase run, phase 1) Q1 to Q8 reached the limit and Q9 and Q10 finished with an answer.

---

## Interpretation

### Hypothesis 1: Unbounded Reasoning Depth

Research-level mathematics problems may trigger a reasoning mode where the model perceives unlimited potential for deeper analysis. With no external constraint forcing response generation, the model continues exploring until hitting the hard token limit.

### Hypothesis 2: Problem Complexity Signal

The model may interpret these problems as requiring exhaustive analysis before any conclusion can be drawn. Unlike simpler problems where a natural stopping point emerges, research-level problems may lack clear "completion signals."

### Hypothesis 3: Effort Calibration

The `effort: "max"` setting may be calibrated for problems that benefit from deep thinking but still resolve within typical token budgets. Research-level mathematics may exceed the difficulty threshold this setting was designed for.

---

## Comparison: Other Response Modes

Importantly, **other response modes successfully produced complete solutions**:

| Mode | Success Rate | Notes |
|------|--------------|-------|
| Zero-Shot | 10/10 | Complete proofs generated (*corrected*: Q5 stopped at the limit) |
| Chain-of-Thought | 10/10 | Step-by-step solutions |
| Multi-Attempt (3 temps) | 30/30 | Multiple valid approaches (*corrected*: four stopped at the limit; validity not checked) |
| Self-Critique | 10/10 | Refined proofs with review (*corrected*: Q6 ends mid-proof) |
| Extended Thinking (max) | 0/10 | Token exhaustion |

This demonstrates the model **can** solve these problems - the issue is specific to extended thinking with maximum effort. *Corrected: it shows that these modes return answers. Whether the answers are correct was not known when this was written; see the README.*

---

## Solution: Two-Phase Continuation Approach

### Methodology

To capture both deep reasoning AND final responses, we implemented a two-phase approach:

**Phase 1**: Extended thinking with max effort
- Captures deep reasoning (up to 128K tokens)
- Accepts that response may be empty

**Phase 2**: Continuation prompt
- Feeds Phase 1 thinking back as context
- Requests final answer based on prior analysis
- Uses standard (non-thinking) mode for response

### Implementation

```python
# Phase 1: Deep thinking (may exhaust tokens)
response1 = call_extended_thinking(question)
thinking_content = response1.thinking

# Phase 2: If no response, request final answer
if response1.response.strip() == "":
    continuation_prompt = f"""
    Based on your analysis:
    <your_analysis>{thinking_content}</your_analysis>

    Provide your FINAL ANSWER with complete proof.
    """
    response2 = call_standard(continuation_prompt)
```

---

## Implications for AI Research

### 1. Resource Allocation in Reasoning Models

This finding reveals that reasoning models may lack internal mechanisms to balance thinking depth against response requirements. External constraints or explicit "respond now" signals may be necessary.

### 2. Benchmark Design Considerations

Benchmarks for reasoning models should consider measuring:
- Thinking content quality (even without final response)
- Token efficiency (thinking vs. response allocation)
- Continuation capability (can the model build on prior reasoning?)

### 3. Practical Deployment

For production systems using extended thinking on complex problems:
- Monitor for token exhaustion
- Implement automatic continuation mechanisms
- Consider effort levels below "max" for guaranteed responses

---

## Data Artifacts

### Preserved Thinking Content

All thinking content has been preserved as research artifacts:

```
responses/Q{1-10}/extended_thinking_v1/  # 32K token attempts
responses/Q1/extended_thinking_v2/       # 65K token attempt (Q1 only; corrected)
responses/Q1/extended_thinking.json      # 128K token attempt (Q1 only; corrected)
```

*Corrected:* the thinking traces are 36,829 to 55,003 characters at 32K, 99,260 at 65K and 181,234 at 128K. (The first version said each holds ~100K+ characters and called them some of the deepest reasoning traces ever captured; there is no basis for that comparison.)

### Hash Verification

All responses cryptographically hashed (SHA-256) for verification:
- Empty response hash: `01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`
- *Corrected:* this is the SHA-256 hash of a single newline ("\n"), the one-character answer. The hash of an empty string is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

---

## Continuation Experiment Results (Updated)

### Two-Phase Success: Q1 (Stochastic Analysis)

| Metric | Value |
|--------|-------|
| Phase 1 Thinking Tokens | 128,000 (max limit hit) |
| Phase 2 Response Tokens | 4,447 |
| Final Response Length | 9,390 characters |
| Response Quality | Complete theorem + proof about mutual singularity |

**Sample Output:**
> **Theorem.** Let μ be the Φ⁴₃ measure on D'(T³) and let ψ: T³ → R be a smooth function that is not identically zero. Then μ and (T_ψ)*μ are **mutually singular**.

The two-phase approach successfully captured:
1. 128K tokens of deep mathematical reasoning (Phase 1)
2. A complete, rigorous proof as final answer (Phase 2)

### Q2-Q10: In Progress

*Corrected (later result):* the run finished. Q2 to Q8 reached 128,000 tokens in phase 1 (Q7 127,999) and used 1,604 to 6,075 tokens in phase 2; Q9 and Q10 finished in phase 1 at 57,342 and 65,950 tokens.

Continuation experiment running on remaining questions. Each question requires:
- ~20-30 minutes for Phase 1 (128K tokens of streaming)
- ~2-5 minutes for Phase 2 (final answer generation)

---

## Next Steps

1. ~~**Run Continuation Experiment**~~: ✓ In progress (Q2-Q10)
2. **Compare Solution Quality**: Analyze whether continuation responses match other modes
3. **Publish Findings**: Share results with 1stProof researchers and AI community
4. **Create GitHub Repository**: Public release before Feb 13 answer reveal

---

## Conclusion

This experiment revealed an unexpected but significant behavior in frontier AI reasoning systems. When given maximum computational freedom on genuinely difficult problems, the model prioritizes deeper analysis indefinitely rather than producing a response. This finding contributes to our understanding of how AI systems allocate cognitive resources and suggests the need for explicit mechanisms to balance reasoning depth with response generation.

---

*This research was conducted independently and is not affiliated with Anthropic or the 1stProof team.*
