# First Proof Opus Experiment

This repository records the answers Claude Opus 4.6 gave to the ten research-level mathematics questions of the First Proof challenge, in five prompting modes before the official solutions were released, and compares them with those solutions.

[![Challenge paper: arXiv 2602.05192](https://img.shields.io/badge/challenge_paper-arXiv_2602.05192-b31b1b)](https://arxiv.org/abs/2602.05192)
[![Challenge site: 1stproof.org](https://img.shields.io/badge/challenge_site-1stproof.org-blue)](https://1stproof.org/)
[![License](https://img.shields.io/github/license/Lumi-node/1stProof-Opus-Experiment)](LICENSE)

**Status:** finished. One model, one run per prompting mode. The ratings are the repository author's own reading, written with an AI assistant. Nobody from First Proof graded these answers, and five of the ten ratings rest on evidence about other models' answers (see [How the answers were judged](#how-the-answers-were-judged)).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/ratings-dark.svg">
    <img src="docs/assets/figures/ratings-light.svg" alt="The ten First Proof questions with the rating recorded for Claude Opus in the repository&#x27;s comparison files. Rated on Opus&#x27;s own answers: Q1 stochastic analysis full, Q2 representation theory full, Q3 algebraic combinatorics partial, Q4 spectral graph theory partial, Q7 lattices in Lie groups failed. Rated on the First Proof authors&#x27; comments about Gemini and ChatGPT answers instead: Q5 algebraic topology partial, Q6 spectral graph theory failed, Q8 symplectic geometry partial, Q9 tensor analysis full, Q10 numerical linear algebra exceeded." width="792">
  </picture>
</p>

First Proof ([arXiv 2602.05192](https://arxiv.org/abs/2602.05192)) is a set of ten research-level questions released on 5 February 2026 by eleven mathematicians, with the answers kept encrypted until the organisers published their solutions (the solutions document in this repository is dated 14 February 2026). On 11 and 12 February 2026 (UTC) this experiment sent each question to Claude Opus 4.6 (`claude-opus-4-6`) through the Anthropic API in five prompting modes, and stored every prompt and answer with its SHA-256 hash. The last answers were committed on 12 February ([commit 492b9ba](https://github.com/Lumi-node/1stProof-Opus-Experiment/commit/492b9ba)). After the release, the author read the answers against the official solutions and recorded one rating per question: full, partial, failed or exceeded. Nothing else was scored. There is no rating per prompting mode.

## Read the record

```bash
git clone https://github.com/Lumi-node/1stProof-Opus-Experiment
cd 1stProof-Opus-Experiment
```

- `answer-analysis/comparisons/Q<n>_comparison.md`: the comparison and rating for question *n*. `MASTER_COMPARISON.md` covers all ten.
- `responses/Q<n>/<mode>.md`: one answer as text. The `.json` file beside it holds the prompt, the settings, the token counts and the hashes.
- `FirstProofSolutionsComments.pdf`: the official solutions (appendix A) and the organisers' comments on the AI answers they tested themselves (section 4).

To check that no recorded prompt or answer was changed after its hash was taken, recompute the hashes from the response files:

```bash
python3 - <<'EOF'
import glob, hashlib, json

ok = bad = 0
for path in glob.glob("responses/**/*.json", recursive=True):
    with open(path) as f:
        record = json.load(f)
    for field, digest in record.items():
        if field.endswith("_hash"):
            text = record[field[: -len("_hash")]]
            same = hashlib.sha256(text.encode("utf-8")).hexdigest() == digest
            ok, bad = ok + same, bad + (not same)
print(f"{ok} hashes match, {bad} differ")
EOF
```

```
207 hashes match, 0 differ
```

`scripts/verify_hashes.py` is out of date: it looks for an older layout (`responses/Q1_response.json`), reports every response as missing and ends with a warning. Only its check of the master hash in `audit_logs/experiment_audit.json` still passes.

## How the experiment ran

Every question went through five modes. All calls used the model `claude-opus-4-6`, and every recorded response file names it.

| Mode | What was sent | Temperature | Output limit | Files in `responses/Q<n>/` |
|---|---|---|---|---|
| Zero-shot | The question | 0 | 32,768 tokens | `zero_shot` |
| Chain of thought | The question with a five-step outline to follow | 0 | 32,768 | `chain_of_thought` |
| Multi-attempt | The question, three times | 0.3, 0.5, 0.7 | 32,768 each | `multi_attempt_1` to `_3` |
| Self-critique | The question; then the first answer, sent back with a request to find its errors and correct it | 0 | 32,768 per call | `self_critique` |
| Extended thinking | The question with adaptive thinking at effort "max"; then, if no answer came back, the reasoning with a request for a final answer | 1, then 0 | 128,000, then 32,768 | `extended_thinking_continued` |

The prompts and settings are in `scripts/run_experiment.py`. The questions were sent as plain text from `questions/questions.json`, which notes that they were extracted from the arXiv paper and that some notation may be simplified. Five standard answers stopped at the 32,768-token limit: Q2 multi-attempt 2, Q5 zero-shot and multi-attempts 1 and 2, and Q6 multi-attempt 1. Self-critique records do not store a stop reason.

<details>
<summary>System prompt for the zero-shot, multi-attempt, extended-thinking and first self-critique calls</summary>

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

Chain of thought and the second self-critique call use their own system prompts (`SYSTEM_PROMPT_COT` and `SYSTEM_PROMPT_CRITIQUE` in the script).

</details>

### Extended thinking used up its output budget

In extended thinking, the model's reasoning and its answer share one output limit. With a limit of 32,768 tokens, all ten runs spent the whole budget on reasoning and returned an answer one character long (`responses/Q<n>/extended_thinking_v1/`). Q1 was also tried with 65,536 tokens (`extended_thinking_v2/`) and 128,000 tokens (`responses/Q1/extended_thinking.json`), with the same result.

The recorded extended-thinking answers therefore use two phases (`call_extended_thinking_continued` in the script):

1. The question, with thinking at effort "max" and a limit of 128,000 tokens. Q1 to Q8 reached the limit again. Q9 and Q10 finished with an answer, after 57,342 and 65,950 tokens.
2. For Q1 to Q8 only: the last 100,000 characters of the phase-1 reasoning, sent back without thinking at temperature 0 and a 32,768-token limit, with a request for the final answer.

`METHODOLOGY.md` does not describe the second phase. The code and the response files do (`phase1_stop_reason`, `phase1_tokens` and `phase2_tokens` in each `extended_thinking_continued.json`).

## How the answers were judged

- **Who rated:** the repository's author, with an AI assistant. The commit that added `answer-analysis/` is co-authored by Claude Opus 4.5. The rater knew which model wrote each answer.
- **Against what:** the official solutions and comments in `FirstProofSolutionsComments.pdf`, summarised per question in `answer-analysis/human-solutions/`. The First Proof organisers do not grade submitted solutions, and they note that non-experts find it hard to judge whether a solution is correct (section 1 of the PDF).
- **Scale:** one rating per question across all modes. `METHODOLOGY.md`, committed before the release, planned Correct, Partial, Incorrect or No Answer. The comparisons use Full, Partial and Failed, and add Exceeded.
- **Evidence:** section 4 of the PDF comments on the answers the organisers got from Gemini 3.0 Deep Think and ChatGPT 5.2 Pro on 4 and 5 February 2026. It says nothing about Opus. For five questions the comparison files describe Opus's answer with those comments, so the stated basis for those ratings is another model's answer. The table shows which.

## Results

What the official solution says, what Opus answered (read from `responses/Q<n>/`), and the rating recorded in `answer-analysis/comparisons/`.

| Q | Setter | Field | Official answer | Opus's answers | Rating | What the rating rests on |
|---|---|---|---|---|---|---|
| 1 | Hairer | Stochastic analysis | The two measures are mutually singular | Mutually singular, from the divergence of a variance | Full | Opus's answers. The comparison says the self-critique answer improves on the first |
| 2 | Nelson | Representation theory | Yes | Yes, using Miyauchi's test vectors and the Kirillov model | Full | Opus's answers. The self-critique answer corrects the first |
| 3 | Williams | Algebraic combinatorics | Yes: the interpolation t-Push TASEP | Yes, with a proposed chain; global balance is not established | Partial | Opus's answers |
| 4 | Srivastava | Spectral graph theory | True | True; the proof is not completed (its self-critique finds a flaw in a Cauchy-Schwarz step) | Partial | Opus's answers. The master table marks it a match; its verdict says partial |
| 5 | Blumberg | Algebraic topology | A characterisation (Theorem 2.7 of the solution) | Not described in the comparison; three of its seven answers stop at the output limit | Partial | The comparison says the answer "would need" examining, and lists errors from the organisers' comments on other models |
| 6 | Spielman | Spectral graph theory | Yes, with c = 1/42 | Yes in every mode; where a constant is named, c = 1/4, 1/2 or 1/8. Its self-critique says the first proof is not complete | Failed | The comparison's "unable to prove" and "upper bound of 1/2" describe ChatGPT 5.2 Pro's answer (PDF section 4.6), not these |
| 7 | Weinberger | Lattices in Lie groups | No | Yes, in all seven answers | Failed | Opus's answers give the wrong yes or no. The listed errors come from the organisers' comments on other models |
| 8 | Abouzaid | Symplectic geometry | Yes | Yes | Partial | The listed gaps come from the organisers' comments on other models' "internet" and "no-internet" answers |
| 9 | Kileel | Tensor analysis | Yes: the 5×5 minors of four flattenings | Yes, proposing relations of degree 2 (2×2 minors) | Full | The comparison's "novel proof" by a torus action on a Grassmannian is the setter's description of another model's answer (PDF section 4.9). No Opus answer mentions a torus; a few mention a Grassmannian in passing, none in a proof of that kind |
| 10 | Kolda | Numerical linear algebra | An algorithm: preconditioned conjugate gradient, with its cost | A preconditioned conjugate-gradient method with its own cost analysis | Exceeded | The quoted "obvious in hindsight but that I had not seen yet myself" is the setter's comment on the best of the organisers' Gemini and ChatGPT answers (PDF section 4.10). Nothing in the repository compares Opus's cost with the setter's |

Conditions: one model; ten questions; one run of each mode; all answers rated together, once, by the author with an AI assistant, after reading the official solutions. Not measured: a rating per prompting mode, agreement between two raters, and any assessment by the question setters. The ratings for Q5, Q6, Q8, Q9 and Q10 need to be redone against Opus's own answers before they are used.

### What the record shows across questions

- **Self-critique.** The comparisons for Q1 and Q2 say the self-critique answer improved on the first answer. That is two questions with one run each. With no rating per mode, whether one mode does better than another was not measured.
- **Different proofs from the official ones (Q9, Q10).** The record does not support this. Both claims come from the organisers' comments on other models.
- **A construction (Q6).** The official proof builds the set with a modified barrier-function argument. Opus's answers argue instead by random sampling or by partitioning the vertices, and its self-critique says the first proof is not complete. This is one question.
- **Topology (Q7).** Every mode answered yes. The official answer is no. This is one question.
- **Local to global (Q3, Q8).** The Q3 comparison describes Opus unable to pass from a pairwise balance condition to global balance. The gap listed for Q8 comes from other models' answers.

### Corrections to earlier versions

Earlier versions of this README, the repository description and the paper in `research-paper/` named the model as Claude Opus 4.5. The paper also gives the model ID `claude-opus-4-5-20251101` and says every mode ran at temperature 0. The response files, `scripts/run_experiment.py`, `audit_logs/experiment_audit.json` and `METHODOLOGY.md` all record `claude-opus-4-6` and the temperatures in the table above. The earlier README also attributed the Q10 quotation and the Q9 proof to Opus. The paper repeats those attributions.

## Reference

### Data

| Source | What it is |
|---|---|
| [`questions/questions.json`](questions/questions.json) | The ten questions as sent, with each one's field |
| [`responses/`](responses/) | Every answer from Claude Opus 4.6: 83 response files, including the empty extended-thinking runs and the setup check's test call |
| [`audit_logs/experiment_audit.json`](audit_logs/experiment_audit.json) | The run configuration, the response hash and time of 67 of the 70 first-round answers (the two-phase extended-thinking runs are not listed), and the master hash. All 67 hashes match a response file |
| [`answer-analysis/`](answer-analysis/) | Summaries of the official solutions and the per-question comparisons |
| [`FirstProofSolutionsComments.pdf`](FirstProofSolutionsComments.pdf) | The First Proof organisers' solutions and comments (68 pages, dated 14 February 2026) |
| [`FirstProof_AI_logs/`](FirstProof_AI_logs/) | The organisers' Gemini (19 `.tex` files) and ChatGPT 5.2 Pro (20 PDFs) answers. The Gemini answer to Q1 is missing, as section 4 of the PDF explains. `q2-Nelson.pdf` is Paul Nelson's own answer to Q2 |
| [`research-paper/`](research-paper/) | The author's paper, `main.tex` and `main.pdf`. Read it with the corrections above |
| [`METHODOLOGY.md`](METHODOLOGY.md) | The protocol, committed before the solutions were released |

### Running it again

`scripts/run_experiment.py` sends the questions and writes the answers. It reads an Anthropic API key from the `ANTHROPIC_API_KEY` environment variable and needs access to the model set in `MODEL_ID`. It writes into `responses/` and `audit_logs/` and replaces the recorded files, so run it in a copy. It was not run again for this README.

```bash
pip install -r requirements.txt
python scripts/validate_setup.py                 # checks the API, the question file and test calls
python scripts/run_experiment.py --help
python scripts/run_experiment.py Q1 zero_shot    # one question, one mode
python scripts/run_experiment.py --modes extended_thinking_continued   # the two-phase run, all questions
python scripts/run_experiment.py                 # all questions, the modes in MODES
```

The default `MODES` list includes `extended_thinking`, the one-phase version that returned empty answers. The two-phase version is the mode `extended_thinking_continued`.

### Repository layout

```
1stProof-Opus-Experiment/
├── questions/questions.json        # the ten questions as sent
├── scripts/
│   ├── run_experiment.py           # sends the questions; writes responses/ and audit_logs/
│   ├── validate_setup.py           # checks the setup with one test call
│   └── verify_hashes.py            # out of date (see "Read the record")
├── responses/
│   ├── Q1/ … Q10/                  # a .json and a .md file per answer
│   │   ├── zero_shot, chain_of_thought, multi_attempt_1 to _3, self_critique
│   │   ├── extended_thinking_continued   # the two-phase run
│   │   └── extended_thinking_v1/         # the empty 32,768-token runs (Q1 also has v2/)
│   └── validation_test/            # the setup check's test call
├── audit_logs/experiment_audit.json
├── answer-analysis/
│   ├── ANALYSIS_FRAMEWORK.md
│   ├── human-solutions/            # one summary of the official solution per question
│   └── comparisons/                # Q<n>_comparison.md and MASTER_COMPARISON.md
├── FirstProofSolutionsComments.pdf # official solutions and comments
├── FirstProof_AI_logs/             # the organisers' Gemini and ChatGPT answers
├── research-paper/                 # main.tex, main.pdf
├── METHODOLOGY.md
└── docs/                           # STRUCTURE.md, human_solutions.txt, archive/ (pre-analysis notes)
```

## Citation

```bibtex
@misc{young2026firstproofopus,
  title  = {First Proof Opus Experiment: Claude Opus 4.6 on the First Proof questions},
  author = {Young, Andrew},
  year   = {2026},
  month  = {February},
  url    = {https://github.com/Lumi-node/1stProof-Opus-Experiment}
}
```

## Contact

Andrew Young, independent researcher: andrew@automate-capture.com

## Licence

MIT. See [LICENSE](LICENSE).

This is an independent evaluation, not affiliated with the First Proof team or Anthropic.
