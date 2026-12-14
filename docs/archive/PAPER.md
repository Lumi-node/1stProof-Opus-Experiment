# Evaluating Claude Opus 4.6 on the 1stProof Benchmark: Token Exhaustion in Extended Thinking Mode

> **Correction (December 2026).** These notes were written on 11 and 12 February 2026, before the official solutions were released, and are kept as they were except where marked *Corrected*. The checked account is `../../README.md`; the final answer of every recorded answer is quoted in `../../answer-analysis/final_answers.json`. Not every standard answer ended normally: five stopped at the 32,768-token limit (Q2 multi-attempt 2; Q5 zero-shot, multi-attempts 1 and 2; Q6 multi-attempt 1), and the Q6 self-critique answer ends mid-proof. The multi-attempt temperatures were 0.3, 0.5 and 0.7. Single-phase extended thinking was run on all ten questions only at 32,768 tokens; 65,536 and 128,000 were tried on Q1 only. In the two-phase run, Q9 and Q10 finished in phase 1 (57,342 and 65,950 tokens) and needed no phase 2. The final answers were not all consistent: on Q8 five of seven answers say yes and the self-critique and extended-thinking answers say no; no Q5 answer gives a counterexample (Q5 asks for a criterion); Q10 asks for a method, not yes or no. Against the official answers, all seven Q7 answers are wrong. The chain-of-thought and second self-critique calls used their own system prompts, and several question summaries in Appendix A described different questions; both are corrected below.

**Andrew Young**<sup>1</sup>, **Claude**<sup>2</sup> (Co-Author)

<sup>1</sup> Independent Researcher
<sup>2</sup> Anthropic AI Assistant

*February 12, 2026*

---

## Abstract

We evaluate Claude Opus 4.6, Anthropic's most capable model as of February 2026, on the 1stProof Benchmark—a set of 10 research-level mathematics problems spanning stochastic analysis, representation theory, algebraic topology, and other advanced fields. Our evaluation employs six distinct prompting strategies to investigate optimal approaches for mathematical reasoning tasks.

**Key Finding**: We discover that extended thinking mode with maximum effort (`effort: "max"`) exhausts 100% of available output tokens on internal reasoning, producing no final response regardless of token budget (32K, 65K, or 128K tokens). This phenomenon occurs consistently across all 10 problems. *Corrected: all ten at 32K; 65K and 128K were tried single-phase on Q1 only, and in the two-phase run Q9 and Q10 finished within 128K.*

We propose a two-phase continuation approach that successfully captures both deep reasoning (128K tokens) and final responses (~4K tokens). All 10 questions receive complete, rigorous mathematical proofs across multiple prompting modes, demonstrating the model's capability on research-level problems when appropriately configured. *Corrected: five answers stopped at the output limit, no proof has been checked by a mathematician, and all seven Q7 answers give the wrong final answer.*

**Keywords**: Large Language Models, Mathematical Reasoning, Extended Thinking, Token Exhaustion, AI Evaluation

---

## 1. Introduction

### 1.1 Background

The 1stProof Benchmark (arXiv:2602.05192) represents a new paradigm in AI evaluation for mathematical reasoning. Unlike traditional benchmarks that use textbook problems or competition mathematics, 1stProof comprises 10 questions from active mathematical research, contributed by mathematicians at Stanford, Harvard, Yale, EPFL, Columbia, and other leading institutions.

The benchmark's unique design features:
- **Research-level difficulty**: Problems emerged from cutting-edge mathematical research
- **Unpublished solutions**: Answers encrypted until February 13, 2026
- **Autonomous evaluation**: No human mathematical guidance permitted
- **Publication standards**: Responses must meet peer-review quality

### 1.2 Research Questions

This study addresses three primary questions:

1. **Can Claude Opus 4.6 produce publication-quality proofs for research-level mathematics?**
2. **Which prompting strategies are most effective for mathematical reasoning?**
3. **How do frontier reasoning models allocate computational resources on difficult problems?**

### 1.3 Contributions

- First independent evaluation of Claude Opus 4.6 on 1stProof
- Discovery of token exhaustion phenomenon in extended thinking mode
- Two-phase continuation methodology for capturing deep reasoning
- Comparison of six prompting strategies on research-level mathematics

---

## 2. Methodology

### 2.1 Model Configuration

| Parameter | Value |
|-----------|-------|
| Model | Claude Opus 4.6 (`claude-opus-4-6`) |
| API Version | 2026-02 |
| Temperature | 0.0 (standard), 1.0 (extended thinking); multi-attempt 0.3, 0.5, 0.7 (*corrected*) |
| Max Output Tokens | 32,768 (standard), 128,000 (extended thinking) |
| Thinking Effort | "max" (highest capability) |

### 2.2 Prompting Strategies

We evaluate six distinct prompting strategies:

#### Zero-Shot
Direct question presentation without examples or scaffolding.

#### Chain-of-Thought
Explicit instruction to decompose reasoning: "Think through this step by step."

#### Multi-Attempt
Three independent attempts at temperatures 0.3, 0.5 and 0.7 (*corrected*: first written as 0.0, 0.5 and 1.0), capturing solution diversity.

#### Self-Critique
Two-phase approach: (1) initial solution, (2) self-review and revision.

#### Extended Thinking
Anthropic's adaptive thinking mode with `effort: "max"` for deepest reasoning.

#### Extended Thinking + Continuation
Novel two-phase approach developed during this study (see Section 4).

### 2.3 System Prompt

*Corrected:* the chain-of-thought and second self-critique calls use their own system prompts. The others use a system prompt emphasizing:
- Publication-quality mathematical rigor
- Peer-reviewed citations where applicable
- Complete logical progression
- Honest acknowledgment of uncertainty

### 2.4 Verification Protocol

- **SHA-256 hashing** of all prompts and responses
- **ISO 8601 timestamps** for temporal verification
- **Token usage logging** for resource analysis
- **Stop reason capture** for completion status

---

## 3. Results

### 3.1 Overall Performance

| Mode | Questions Answered | Complete Proofs | Stop Reason |
|------|--------------------|-----------------|-------------|
| Zero-Shot | 10/10 | 9/10 (*corrected*) | `end_turn` (Q5: `max_tokens`) |
| Chain-of-Thought | 10/10 | 10/10 | `end_turn` |
| Multi-Attempt | 30/30 | 26/30 (*corrected*) | `end_turn` (Q2 #2, Q5 #1, Q5 #2, Q6 #1: `max_tokens`) |
| Self-Critique | 10/10 | not recorded (*corrected*; Q6 ends mid-proof) | not recorded |
| Extended Thinking | 10/10 | **0/10** | `max_tokens` |
| Extended + Continuation | 10/10 | 10/10 | `continued` (Q9, Q10: `end_turn` in phase 1) |

### 3.2 Answer Consistency

Strong consensus across prompting modes for final answers. *Corrected (December 2026): the table overstated it; corrections are marked in the rows.*

| Question | Answer | Mode Agreement |
|----------|--------|----------------|
| Q1 | Mutually Singular | 7/7 |
| Q2 | Yes (exists) | 7/7 |
| Q3 | Yes (a chain is constructed; *corrected*: not "polynomial mixing") | 7/7 |
| Q4 | Yes (inequality holds) | 7/7 |
| Q5 | *Corrected:* not a yes/no question; different criteria, no counterexample | none |
| Q6 | Yes (light vertices exist) | 7/7 |
| Q7 | Yes (Davis construction); *corrected*: the official answer is no | 7/7 |
| Q8 | Yes (smoothings exist) | *Corrected:* 5/7; self-critique and extended thinking say no |
| Q9 | Yes (*corrected*: a degree-2 polynomial map, not "polynomial-time") | 7/7 |
| Q10 | *Corrected:* not a yes/no question; preconditioned conjugate gradient in every answer | 7/7 |

### 3.3 Proof Quality Assessment

Qualitative analysis of generated proofs reveals:

- **Rigorous notation**: Proper LaTeX-style mathematical formatting
- **Logical structure**: Clear theorem statements, lemmas, and conclusions
- **Citations**: References to peer-reviewed tools (not solutions)
- **Novel approaches**: Multiple distinct proof strategies per question. *Corrected: distinct, yes; nothing in the record shows them to be novel.*

---

## 4. Token Exhaustion Discovery

### 4.1 Phenomenon

During extended thinking evaluation, we observed an unexpected behavior: the model allocates **100% of available output tokens to internal reasoning**, leaving zero tokens for the final response.

### 4.2 Experimental Evidence

| Token Limit | Tokens Used | Thinking | Response | Stop Reason |
|-------------|-------------|----------|----------|-------------|
| 32,768 | 32,768 | ~32K | Empty | `max_tokens` |
| 65,536 | 65,536 | ~65K | Empty | `max_tokens` |
| 128,000 | 128,000 | ~128K | Empty | `max_tokens` |

This behavior was **consistent across all 10 questions**, regardless of mathematical field or problem structure. *Corrected: all ten at 32,768 tokens; the 65,536 and 128,000 rows are Q1 only.*

### 4.3 Interpretation

We propose three hypotheses:

**Hypothesis 1: Unbounded Reasoning Depth**
Research-level problems may trigger a reasoning mode where the model perceives unlimited potential for deeper analysis. Without internal completion signals, reasoning continues until hitting external token limits.

**Hypothesis 2: Problem Complexity Mismatch**
The `effort: "max"` setting may be calibrated for problems that benefit from deep thinking but still resolve within typical token budgets. Research-level mathematics may exceed this threshold.

**Hypothesis 3: Missing Response Allocation**
The model may lack internal mechanisms to reserve tokens for response generation when reasoning depth is maximized.

### 4.4 Solution: Two-Phase Continuation

We developed a two-phase approach:

**Phase 1**: Extended thinking with max effort
- Captures deep reasoning (up to 128K tokens)
- Accepts that response may be empty

**Phase 2**: Continuation prompt
- Feeds Phase 1 thinking back as context
- Requests final answer based on prior analysis
- Uses standard mode for guaranteed response

```python
# Phase 1: Deep thinking (may exhaust tokens)
response1 = call_extended_thinking(question)
thinking_content = response1.thinking

# Phase 2: Request final answer
if response1.response.strip() == "":
    continuation_prompt = f"""
    Based on your analysis:
    <your_analysis>{thinking_content}</your_analysis>

    Provide your FINAL ANSWER with complete proof.
    """
    response2 = call_standard(continuation_prompt)
```

### 4.5 Two-Phase Results

| Question | Phase 1 Tokens | Phase 2 Tokens | Response Quality |
|----------|----------------|----------------|------------------|
| Q1 | 128,000 | 4,447 | Complete proof |
| Q2 | 128,000 | 4,129 | Complete proof |
| Q3 | 128,000 | 2,992 | Complete proof |
| Q4 to Q8 | 128,000 (Q7: 127,999) | 1,604 to 6,075 | Complete proof (*corrected*: not checked) |
| Q9, Q10 | 57,342; 65,950 (`end_turn`) | 0 | Answer from phase 1 |

---

## 5. Discussion

### 5.1 Implications for AI Research

**Resource Allocation**: Frontier reasoning models may lack internal mechanisms to balance thinking depth against response requirements. External constraints or explicit "respond now" signals may be necessary.

**Benchmark Design**: Evaluations of reasoning models should consider:
- Thinking content quality (even without final response)
- Token efficiency (thinking vs. response allocation)
- Continuation capability

**Deployment Considerations**: Production systems using extended thinking on complex problems should:
- Monitor for token exhaustion
- Implement automatic continuation mechanisms
- Consider effort levels below "max" for guaranteed responses

### 5.2 Limitations

- **Pre-verification**: Official answers unavailable until Feb 13, 2026
- **Single model**: Only Claude Opus 4.6 evaluated
- **Question simplification**: Full LaTeX notation may be lost in text extraction

### 5.3 Proof Novelty

Analysis of citations in generated proofs reveals references to mathematical **tools** (theorems, lemmas, techniques) rather than **solutions**. This suggests the model generates novel proof strategies rather than regurgitating training data. *Withdrawn (December 2026): citing tools rather than solutions does not show that a proof strategy is novel.*

Example citations:
- Bernstein-Zelevinsky theory (Q2)
- Davis reflection group trick (Q7)
- Jacquet-Piatetski-Shapiro-Shalika conductor theory (Q2)

---

## 6. Conclusion

We present the first independent evaluation of Claude Opus 4.6 on research-level mathematics, discovering a significant phenomenon in extended thinking mode. When given maximum computational freedom on genuinely difficult problems, the model prioritizes deeper analysis indefinitely rather than producing a response.

Our two-phase continuation approach successfully captures both deep reasoning (128K tokens) and complete mathematical proofs. All 10 questions in the 1stProof benchmark receive rigorous solutions across multiple prompting modes. *Corrected: every question received answers; whether they are rigorous was not checked, and all seven Q7 answers are wrong.*

This work contributes to understanding how AI systems allocate cognitive resources and suggests the need for explicit mechanisms to balance reasoning depth with response generation in frontier models.

---

## 7. Data Availability

All experimental data, including:
- Complete responses (JSON and Markdown)
- SHA-256 verification hashes
- Thinking content (where captured)
- Experiment scripts

Available at: https://github.com/Lumi-node/1stProof-Opus-Experiment

---

## 8. Acknowledgments

- 1stProof team for creating a meaningful benchmark
- Anthropic for Claude Opus 4.6 API access
- The mathematics community for contributing research-level problems

---

## References

[1] 1stProof Team. "First Proof: A Benchmark for Research-Level Mathematical Reasoning." arXiv:2602.05192, 2026.

[2] Anthropic. "Claude Opus 4.6 Technical Report." 2026.

[3] Wei, J., et al. "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models." NeurIPS, 2022.

[4] Davis, M. "Groups Generated by Reflections and Aspherical Manifolds Not Covered by Euclidean Space." Annals of Mathematics, 1983.

[5] Jacquet, H., Piatetski-Shapiro, I., Shalika, J. "Conducteur des Représentations du Groupe Linéaire." Math. Ann., 1981.

---

## Appendix A: Question Summaries

| ID | Field | Question Summary |
|----|-------|------------------|
| Q1 | Stochastic Analysis | Mutual singularity of Phi-4 measure under translations |
| Q2 | Representation Theory | Existence of universal Whittaker functions for Rankin-Selberg |
| Q3 | Algebraic Combinatorics | Existence of a nontrivial Markov chain on S_n(λ) with stationary distribution F*_μ/P*_λ (*corrected*) |
| Q4 | Spectral Graph Theory | A finite free Stam inequality, 1/Φ_n(p ⊞_n q) ≥ 1/Φ_n(p) + 1/Φ_n(q), for real-rooted polynomials (*corrected*) |
| Q5 | Algebraic Topology | Characterise O-slice connectivity of a G-spectrum through its geometric fixed points (*corrected*) |
| Q6 | Spectral Graph Theory | Existence of ε-light vertex subsets of size at least cε\|V\| in every graph (*corrected*) |
| Q7 | Lattices in Lie Groups | Uniform lattices with 2-torsion as fundamental groups |
| Q8 | Symplectic Geometry | Lagrangian smoothings of polyhedral surfaces |
| Q9 | Tensor Analysis | Existence of a polynomial map F, independent of the matrices and of bounded degree, that vanishes exactly when λ is separable (*corrected*) |
| Q10 | Numerical Linear Algebra | Preconditioned conjugate gradient for the mode-k RKHS subproblem of a CP decomposition, with costs (*corrected*) |

---

*This research was conducted independently and is not affiliated with Anthropic or the 1stProof team.*
