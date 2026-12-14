# First Proof Opus Experiment

This repository records the answers Claude Opus 4.6 gave to the ten research-level mathematics questions of the First Proof challenge, in five prompting modes before the official solutions were released, and compares them with those solutions.

[![Challenge paper: arXiv 2602.05192](https://img.shields.io/badge/challenge_paper-arXiv_2602.05192-b31b1b)](https://arxiv.org/abs/2602.05192)
[![Challenge site: 1stproof.org](https://img.shields.io/badge/challenge_site-1stproof.org-blue)](https://1stproof.org/)
[![License](https://img.shields.io/github/license/Lumi-node/1stProof-Opus-Experiment)](LICENSE)
[![CI](https://github.com/Lumi-node/1stProof-Opus-Experiment/actions/workflows/ci.yml/badge.svg)](https://github.com/Lumi-node/1stProof-Opus-Experiment/actions/workflows/ci.yml)

**Status:** finished. One model, one run per prompting mode. The ratings are the repository author's own reading, written with an AI assistant. Nobody from First Proof graded these answers, and no mathematician has checked the proofs. Six of the ten ratings were withdrawn in December 2026 and are now "not assessed" (see [Results](#results)).

> **Correction (December 2026).** Earlier versions rated Q5, Q6, Q8, Q9 and Q10 on the organisers' comments about Gemini and ChatGPT answers, rated Q2 "full" on a proof step of the kind those comments show to be false, and said every Q8 answer was yes. Those ratings are withdrawn. The documents that stated them now open with a correction note. See [Corrections to earlier versions](#corrections-to-earlier-versions).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/answers-dark.svg">
    <img src="docs/assets/figures/answers-light.svg" alt="For each of the ten First Proof questions, the final answer stated by each of the seven recorded Claude Opus 4.6 answers, against the official answer: Q1 7 of 7 state the official answer, mutually singular; Q2 7 of 7 state the official answer, yes; Q3 7 of 7 state the official answer, yes; Q4 7 of 7 state the official answer, yes; Q5 is not a yes or no question; Q6 7 of 7 state the official answer, yes; Q7 0 of 7 state the official answer, no; Q8 5 of 7 state the official answer, yes; Q9 7 of 7 state the official answer, yes; Q10 is not a yes or no question. A matching final answer is not a checked proof." width="792">
  </picture>
</p>

First Proof ([arXiv 2602.05192](https://arxiv.org/abs/2602.05192)) is a set of ten research-level questions released on 5 February 2026 by eleven mathematicians, with the answers kept encrypted until the organisers published their solutions (the solutions document in this repository is dated 14 February 2026). On 11 and 12 February 2026 (UTC) this experiment sent each question to Claude Opus 4.6 (`claude-opus-4-6`) through the Anthropic API in five prompting modes, and stored every prompt and answer with its SHA-256 hash. The last answers were committed on 12 February ([commit 492b9ba](https://github.com/Lumi-node/1stProof-Opus-Experiment/commit/492b9ba)). After the release, the author read the answers against the official solutions and recorded one rating per question: full, partial, failed or exceeded. There is no rating per prompting mode. The figure shows a narrower fact read off the record: the final answer each of the seven recorded answers states, for the eight questions that ask yes or no ([`answer-analysis/final_answers.json`](answer-analysis/final_answers.json), with the sentence that states each one).

## Read the record

```bash
git clone https://github.com/Lumi-node/1stProof-Opus-Experiment
cd 1stProof-Opus-Experiment
```

- `answer-analysis/comparisons/Q<n>_comparison.md`: the comparison and rating for question *n*, each opening with its December 2026 correction. `MASTER_COMPARISON.md` covers all ten.
- `answer-analysis/final_answers.json`: the final answer of every recorded answer to a yes/no question, quoted from the answer, beside the official answer and its page.
- `responses/Q<n>/<mode>.md`: one answer as text. The `.json` file beside it holds the prompt, the settings, the token counts and the hashes.
- `FirstProofSolutionsComments.pdf`: the official solutions (appendix A) and the organisers' comments on the AI answers they tested themselves (section 4).

`scripts/check_integrity.py` (standard library only; it also runs in CI on every push) checks the record: every stored hash against its text, every `.md` copy against its `.json` record, the audit log and its master hash, every quote in `final_answers.json` against its answer, and the local links and images of this README. `--selftest` plants one fault of each kind in a temporary copy and shows each one caught.

```bash
python3 scripts/check_integrity.py
```

```
hashes in response records: 207 checked, ok
readable copies (.md): 82 checked, ok
audit log and master hash: 67 checked, ok
README local links and images: 17 checked, ok
final answers quoted from the records: 70 checked, ok
all checks passed
```

The same hash check, as a few lines to paste: it recomputes every hash from the response files to show that no recorded prompt or answer was changed after its hash was taken.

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

The prompts and settings are in `scripts/run_experiment.py`. The questions were sent as plain text from `questions/questions.json`, which notes that they were extracted from the arXiv paper and that some notation may be simplified. Q9 and Q10 were sent as shortened paraphrases. The Q9 prompt never defines λ and does not say that F is applied to the tensors λ<sub>αβγδ</sub>Q<sup>αβγδ</sup>, which is the condition the official question asks about. The Q10 prompt leaves out the definitions of n, q, N, Z, K, S, W and B. Five standard answers stopped at the 32,768-token limit: Q2 multi-attempt 2, Q5 zero-shot and multi-attempts 1 and 2, and Q6 multi-attempt 1. Self-critique records do not store a stop reason.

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
- **Evidence:** section 4 of the PDF comments on the answers the organisers got from Gemini 3.0 Deep Think and ChatGPT 5.2 Pro on 4 and 5 February 2026. It says nothing about Opus. For Q5, Q6, Q8, Q9 and Q10 the comparison files described Opus's answer with those comments, so the stated basis for those ratings was another model's answer. Those five ratings, and Q2's, are withdrawn. A question is marked "not assessed" where the organisers said nothing about these answers and reading the official solution against them does not settle whether they are right.

## Results

The official answer (page of `FirstProofSolutionsComments.pdf`), the final answer of the seven recorded answers (`answer-analysis/final_answers.json`), the rating first recorded in `answer-analysis/comparisons/`, and what can be said now. A final answer that matches the official one is not a checked proof.

| Q | Setter | Official answer | Opus's final answers | First rating | Now | Basis |
|---|---|---|---|---|---|---|
| 1 | Hairer | Mutually singular (p. 11) | Mutually singular in 7 of 7 | Full | Full | The author's reading of Opus's own answers |
| 2 | Nelson | Yes (p. 18) | Yes in 7 of 7 | Full | Not assessed | "Full" rested on the self-critique proof. Its step 2 takes a nonzero V supported in a single \|det\| level set, which no V can be: V has a central character, and the centre moves \|det\| between level sets. Section 4.2 names this kind of support claim, in ChatGPT's answer, as the error: it "never holds: it contradicts the fact that V has a central character". The extended-thinking answer reduces to the same integral as the official solution; that proof was not assessed |
| 3 | Williams | Yes (p. 25) | Yes in 7 of 7 | Partial | Partial | The author's reading of Opus's own answers. The zero-shot answer is the Metropolis–Hastings chain, which section 4.3 calls trivial; the comparison said Opus avoided it |
| 4 | Srivastava | Yes, the inequality holds (p. 31) | Yes in 7 of 7 | Partial | Partial | The author's reading of Opus's own answers. No answer completes a proof; the self-critique answer lists its own gaps |
| 5 | Blumberg | A criterion: Theorem 2.7 (p. 41) | Not a yes/no question. The seven answers state different criteria from one another; three stop at the output limit | Partial | Not assessed | The comparison listed errors from section 4.5, about other models. No answer gives a counterexample, which the archived notes claimed |
| 6 | Spielman | Yes, with c = 1/42 (p. 43) | Yes in 7 of 7; constants named: 1/4, 1/2 or 1/8 | Failed | Not assessed | "Unable to prove" and "upper bound of 1/2" describe ChatGPT 5.2 Pro (section 4.6). Multi-attempts 2 and 3 define G<sub>S</sub> by the edges leaving S, not the edges inside S as the question does. Multi-attempt 1 stops at the output limit and the self-critique answer ends mid-proof |
| 7 | Weinberger | No (p. 51) | Yes in 7 of 7 | Failed | Failed | Every answer gives the wrong yes or no. The errors the comparison listed (the Euler characteristic taken as multiplicative under finite covers, a missed example built on RP²) come from section 4.7 about other models; no Opus answer makes that claim or discusses that example |
| 8 | Abouzaid | Yes (p. 53) | Yes in 5 of 7. The self-critique and extended-thinking answers say no | Partial | Not assessed | The listed gaps come from section 4.8 about other models. The self-critique turned a first answer of yes into no |
| 9 | Kileel | Yes: 5×5 minors of four flattenings (p. 59) | Yes in 7 of 7 | Full | Not assessed | The "novel proof" by a torus action on a Grassmannian is section 4.9's description of another model's answer; no Opus answer mentions a torus. The prompt sent was a paraphrase without λ (see [How the experiment ran](#how-the-experiment-ran)), and every answer reads "separable" as the Q tensors themselves factoring and proposes 2×2 minors. Whether that answers the official question was not assessed |
| 10 | Kolda | A method: preconditioned conjugate gradient, with its cost (p. 62) | Not a yes/no question. Every answer describes preconditioned conjugate gradient | Exceeded | Not assessed | "Obvious in hindsight" is the setter's comment on the best Gemini or ChatGPT answer (section 4.10). The prompt sent left out the definitions of the symbols, and no answer takes K to be the n × n kernel matrix of the official question, so their costs are for a different setting |

Conditions: one model; ten questions; one run of each mode; all answers rated together, once, by the author with an AI assistant, after reading the official solutions. Not measured: a rating per prompting mode, agreement between two raters, and any assessment by the question setters or another mathematician. Of the eight yes/no questions, all seven answers give the official final answer on six (Q1, Q2, Q3, Q4, Q6, Q9), five of seven on Q8, and none on Q7.

### What the record shows across questions

- **Self-critique.** With one run per mode and no rating per mode, whether one mode does better than another was not measured. In single cases: on Q8 the self-critique turned a correct yes into a wrong no; the Q2 self-critique proof rests on the support claim described above; the Q6 self-critique answer stops mid-proof.
- **Different proofs from the official ones (Q9, Q10).** The record does not support this. Both claims come from the organisers' comments on other models.
- **Topology (Q7).** Every mode answered yes. The official answer is no. This is one question.
- **Paraphrased prompts (Q9, Q10).** The two questions sent as paraphrases are the two where the answers use the question's symbols differently from the official statement.

### Corrections to earlier versions

Earlier versions of this README, the repository description and the paper in `research-paper/` named the model as Claude Opus 4.5. The paper also gives the model ID `claude-opus-4-5-20251101` and says every mode ran at temperature 0. The response files, `scripts/run_experiment.py`, `audit_logs/experiment_audit.json` and `METHODOLOGY.md` all record `claude-opus-4-6` and the temperatures in the table above. The earlier README also attributed the Q10 quotation and the Q9 proof to Opus. The paper repeats those attributions.

December 2026: the ratings for Q2, Q5, Q6, Q8, Q9 and Q10 were withdrawn as set out in the Results table, the Q8 row's "Yes" for Opus's answers was corrected to five of seven, and the figure of ratings was replaced by the figure of final answers. The paper (`research-paper/main.tex`, rebuilt to `main.pdf`), the comparison files, `answer-analysis/ANALYSIS_FRAMEWORK.md`, `docs/STRUCTURE.md` and the three notes in `docs/archive/` each open with a dated correction note and were corrected in place.

## Reference

### Data

| Source | What it is |
|---|---|
| [`questions/questions.json`](questions/questions.json) | The ten questions as sent, with each one's field |
| [`responses/`](responses/) | Every answer from Claude Opus 4.6: 83 response files, including the empty extended-thinking runs and the setup check's test call |
| [`audit_logs/experiment_audit.json`](audit_logs/experiment_audit.json) | The run configuration, the response hash and time of 67 of the 70 first-round answers (the two-phase extended-thinking runs are not listed), and the master hash. All 67 hashes match a response file |
| [`answer-analysis/`](answer-analysis/) | Summaries of the official solutions and the per-question comparisons |
| [`answer-analysis/final_answers.json`](answer-analysis/final_answers.json) | The final answer of each recorded answer to a yes/no question, with the sentence that states it, the official answer and its page, and the first and current rating of each question |
| [`FirstProofSolutionsComments.pdf`](FirstProofSolutionsComments.pdf) | The First Proof organisers' solutions and comments (68 pages, dated 14 February 2026) |
| [`FirstProof_AI_logs/`](FirstProof_AI_logs/) | The organisers' Gemini (19 `.tex` files) and ChatGPT 5.2 Pro (20 PDFs) answers. The Gemini answer to Q1 is missing, as section 4 of the PDF explains. `q2-Nelson.pdf` is Paul Nelson's own answer to Q2 |
| [`research-paper/`](research-paper/) | The author's paper, `main.tex` and `main.pdf`, corrected in December 2026: a correction note opens it |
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
│   ├── check_integrity.py          # checks hashes, copies, audit log, quotes and README links (CI)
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
│   ├── final_answers.json          # each answer's final yes or no, quoted
│   ├── human-solutions/            # one summary of the official solution per question
│   └── comparisons/                # Q<n>_comparison.md and MASTER_COMPARISON.md
├── FirstProofSolutionsComments.pdf # official solutions and comments
├── FirstProof_AI_logs/             # the organisers' Gemini and ChatGPT answers
├── research-paper/                 # main.tex, main.pdf
├── METHODOLOGY.md
├── docs/                           # STRUCTURE.md, human_solutions.txt, archive/ (pre-analysis notes), assets/figures/
└── .github/workflows/ci.yml        # runs scripts/check_integrity.py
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
