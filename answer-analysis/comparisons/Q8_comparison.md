# Q8 Comparison: Polyhedral Lagrangian Smoothing

> **Correction (December 2026).** The model was Claude Opus 4.6 (`claude-opus-4-6`). The rating PARTIAL is withdrawn: this question is now not assessed. The errors below are section 4.8 of the organisers' document, about other models' "internet" and "no-internet" answers. Five recorded Opus answers (zero-shot, chain of thought, multi-attempts 1 to 3) say yes; the self-critique answer, whose first answer was yes, and the extended-thinking answer say no. The yes answers model a vertex mainly as two Lagrangian planes crossing transversally, not as the product of two corners of the official Lemma 1; their proofs were not assessed. Statements corrected below are marked *Corrected*. The final answer of every recorded answer is quoted in `../final_answers.json`; `../../README.md` (Results) gives the evidence.

## Question Summary
Does a polyhedral Lagrangian surface K with exactly 4 faces at every vertex necessarily have a Lagrangian smoothing?

---

## Answer Comparison

| Aspect | Human (Abouzaid) | Opus |
|--------|------------------|------|
| **Final Answer** | YES | *Corrected:* YES in 5 of 7; NO in the self-critique and extended-thinking answers |
| **Local Analysis** | Lemma 1: Linear symplectic normal form | *Corrected:* a different local model; not assessed |
| **Global Gluing** | Conormal fibration construction | Not assessed |

---

## Human Solution: Proposition 1

### Two Key Steps
1. **Local statement**: Triviality near each vertex (Lemma 1)
2. **Global statement**: Compatibility of local trivializations

### Lemma 1 (Local)
For embedding R² → R⁴ linear on quadrants with Lagrangian image Σ not in a plane:
- There exists linear symplectic transformation mapping Σ to product of positive coordinate axes

### Global Construction
- Definition 3: Conormal fibration dual to Σ
- Lemma 5-9: Building smoothing functions
- Final: Hamiltonian isotopy via graph differentials

---

## Opus Solution Analysis

### What Opus Got Right
1. Identified local smoothing problem
2. Same linear algebra as Lemma 1
3. Recognized symplectic structure constraints

### What Opus Got Wrong (From Commentary)

| Version | Error |
|---------|-------|
| Internet | Claimed disjoint neighborhoods of edges/vertices |
| No-Internet | Local move invalidates edge move |

---

## The Local-to-Global Gap

### Human Solution Requirements
1. Smoothly varying conormal fibration L_z
2. Definition 3 conditions across vertices, edges, faces
3. Lemma 8: Existence of dual conormal fibration
4. Lemma 9: Smoothing functions of small C¹-norm

### What Makes Global Hard
- Cannot choose neighborhoods independently
- Vertex moves affect edge neighborhoods
- Need coherent family of Lagrangian planes

---

## Technical Depth

### Human Proof References
- Hirsch: Differential Topology (1976)
- McDuff-Salamon: Introduction to Symplectic Topology (2017)

### Machinery Required
- Kirillov model interpretation
- Graphical Lagrangians
- Smoothing function spaces S(Σ)
- Conormal fibrations

---

## Error Severity Analysis

*Corrected (December 2026):* both errors below are in other models' answers, not Opus's.

### Internet Version Error
"Claimed one can choose disjoint neighbourhoods of edges and vertices"
- This is FALSE
- Edges and vertices share neighborhoods
- The claim invalidates the subsequent argument

### No-Internet Version Error
"Local move near vertices changes local geometry near edges"
- Also invalidates the proof
- Shows misunderstanding of neighborhood structure

### Human Commentary
> "The errors can be fixed but at cost of significant coordinate computation that would be extremely burdensome in any generalisation"

---

## Comparison to Other Partial Solutions

| Question | Local OK? | Global OK? | Gap Type |
|----------|-----------|------------|----------|
| Q3 | Yes | No | Missing construction |
| Q8 | Yes | No | Compatibility error |
| Q4 | Answer OK | Proof No | Missing technique |

Q8 is interesting because Opus understood the local picture but made a specific topological error about neighborhood structure. *Corrected (December 2026): withdrawn; the error was another model's.*

---

## Verdict: **PARTIAL - LOCAL CORRECT, GLOBAL GAP**

*Corrected (December 2026): withdrawn; not assessed.* The first version said: Opus correctly identified the local smoothing argument (same linear algebra as Lemma 1) but failed on the global compatibility. The errors are specific and repairable in principle but would require significant additional work.

### Key Lesson:
Symplectic geometry problems often have local-global gaps where the local picture is clear but global consistency is subtle. Opus handled the local part well but stumbled on gluing.
