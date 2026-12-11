#!/usr/bin/env python3
"""README figure for the First Proof experiment. Run: python3 figures.py (writes into ..).

Sources:
  - field of each question: "field" in questions/questions.json
  - rating of each question: the verdict in answer-analysis/comparisons/Q<n>_comparison.md
    and the summary in answer-analysis/comparisons/MASTER_COMPARISON.md
  - "evidence is about another model's answer": the comparison file describes Opus's
    answer with the First Proof authors' comments on the Gemini and ChatGPT runs
    (FirstProofSolutionsComments.pdf, section 4), and what it attributes to Opus is not
    in responses/Q<n>/ (Q9: no torus action or Grassmannian argument; Q10: no complexity
    comparison with the author's solution; Q5 says "reportedly"; Q6 and Q8 list the
    other models' errors). See the README section "How the answers were judged".
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from figkit import Fig  # noqa: E402

OUT = HERE.parent

# (question, author, field from questions.json, recorded rating, rating rests on Opus's own answer)
QUESTIONS = [
    ("Q1", "Hairer", "Stochastic analysis", "Full", True),
    ("Q2", "Nelson", "Representation theory", "Full", True),
    ("Q3", "Williams", "Algebraic combinatorics", "Partial", True),
    ("Q4", "Srivastava", "Spectral graph theory", "Partial", True),
    ("Q5", "Blumberg", "Algebraic topology", "Partial", False),
    ("Q6", "Spielman", "Spectral graph theory", "Failed", False),
    ("Q7", "Weinberger", "Lattices in Lie groups", "Failed", True),
    ("Q8", "Abouzaid", "Symplectic geometry", "Partial", False),
    ("Q9", "Kileel", "Tensor analysis", "Full", False),
    ("Q10", "Kolda", "Numerical linear algebra", "Exceeded", False),
]


def ratings() -> Fig:
    """The ten questions with the rating recorded for each, and whether it rests on Opus's answer."""
    f = Fig(
        760, 372,
        "The ten First Proof questions with the rating recorded for Claude Opus in the "
        "repository's comparison files. Rated on Opus's own answers: Q1 stochastic analysis "
        "full, Q2 representation theory full, Q3 algebraic combinatorics partial, Q4 spectral "
        "graph theory partial, Q7 lattices in Lie groups failed. Rated on the First Proof "
        "authors' comments about Gemini and ChatGPT answers instead: Q5 algebraic topology "
        "partial, Q6 spectral graph theory failed, Q8 symplectic geometry partial, Q9 tensor "
        "analysis full, Q10 numerical linear algebra exceeded.",
    )
    f.tag(24, 22, "Rating recorded for each question")
    w, h, gap = 134, 104, 10
    for i, (q, author, field, rating, own) in enumerate(QUESTIONS):
        x = 24 + (i % 5) * (w + gap)
        y = 36 + (i // 5) * (h + 14)
        bid = f.box(x, y, w, h, kind="plain" if own else "ghost", id=q)
        f.text(x + 12, y + 24, f"{q} · {author}", "name", owner=bid)
        f.text(x + 12, y + 44, field, "note", width=w - 24, owner=bid)
        f.text(x + 12, y + h - 14, rating.upper(), "value", owner=bid)

    ly = 290
    f.raw(f'<rect class="b-plain" x="24" y="{ly - 12}" width="22" height="16" rx="3"/>')
    f.text(56, ly, "Rated on Opus's own answers (Q1 to Q4, Q7)", "label")
    f.raw(f'<rect class="b-ghost" x="24" y="{ly + 12}" width="22" height="16" rx="3"/>')
    f.text(56, ly + 24, "The evidence given is the First Proof authors' comments on Gemini and "
           "ChatGPT answers", "label")
    f.text(24, 358, "Rated by the repository's author with an AI assistant, against the "
           "official solutions.", "say")
    return f


if __name__ == "__main__":
    print(ratings().save(OUT / "ratings"))
