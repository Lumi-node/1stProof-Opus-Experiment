#!/usr/bin/env python3
"""README figure for the First Proof experiment. Run: python3 figures.py (writes into ..).

Source: answer-analysis/final_answers.json, which lists for each question the official
answer (FirstProofSolutionsComments.pdf, page given there) and the final answer stated by
each of the seven recorded answers, with the sentence that states it.
scripts/check_integrity.py checks that every quoted sentence is in the recorded answer.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from figkit import Fig  # noqa: E402

OUT = HERE.parent
DATA = HERE.parents[3] / "answer-analysis" / "final_answers.json"
MODE_TAGS = {
    "zero_shot": "ZS", "chain_of_thought": "CoT", "multi_attempt_1": "MA1",
    "multi_attempt_2": "MA2", "multi_attempt_3": "MA3", "self_critique": "SC",
    "extended_thinking_continued": "ET",
}


def answers() -> Fig:
    """Each recorded answer's final answer against the official answer, question by question."""
    data = json.loads(DATA.read_text(encoding="utf-8"))
    modes, questions = data["modes"], data["questions"]

    rows = []
    for q in questions:
        off = q["official_answer"]
        got = [q["answers"][m].get("final_answer") for m in modes]
        rows.append((q, off, got, sum(a == off for a in got) if off else None))

    parts = []
    for q, off, got, n in rows:
        if off is None:
            parts.append(f"{q['id']} is not a yes or no question")
        else:
            parts.append(f"{q['id']} {n} of {len(got)} state the official answer, {off}")
    f = Fig(
        760, 452,
        "For each of the ten First Proof questions, the final answer stated by each of the "
        "seven recorded Claude Opus 4.6 answers, against the official answer: "
        + "; ".join(parts) + ". A matching final answer is not a checked proof.",
    )

    x_q, x_field, x_off, x_cells, w_cells, x_n = 24, 150, 304, 428, 210, 656
    top, rh = 64, 30
    f.tag(24, 22, "Final answer of each recorded answer, against the official answer")
    f.tag(x_q, 50, "Question")
    f.tag(x_off, 50, "Official")
    f.tag(x_n, 50, "Match")
    cw = (w_cells - 6 * 4) / 7
    for i, m in enumerate(modes):
        f.tag(x_cells + i * (cw + 4) + cw / 2, 50, MODE_TAGS[m], anchor="middle")
    f.rule(24, top - 6, 736, top - 6)

    for r, (q, off, got, n) in enumerate(rows):
        y = top + r * rh
        f.text(x_q, y + 15, f"{q['id']} · {q['author']}", "name")
        f.text(x_field, y + 15, q["field"], "note")
        if off is None:
            f.text(x_off, y + 15, "not yes or no", "note")
            f.cells(x_cells, y + 3, w_cells, 16, len(got), on={i: "ghost" for i in range(len(got))})
            f.text(x_n, y + 15, "not assessed", "note")
        else:
            f.text(x_off, y + 15, off, "value")
            f.cells(x_cells, y + 3, w_cells, 16, len(got),
                    on={i: "accent" for i, a in enumerate(got) if a == off})
            f.text(x_n, y + 15, f"{n} of {len(got)}", "value")
        f.rule(24, y + rh - 6, 736, y + rh - 6)

    ly = top + len(rows) * rh + 20
    f.raw(f'<rect class="c-accent" x="24" y="{ly - 11}" width="22" height="14" rx="2"/>')
    f.text(56, ly, "states the official answer", "label")
    f.raw(f'<rect class="c-plain" x="250" y="{ly - 11}" width="22" height="14" rx="2"/>')
    f.text(282, ly, "states the other answer", "label")
    f.raw(f'<rect class="c-ghost" x="476" y="{ly - 11}" width="22" height="14" rx="2"/>')
    f.text(508, ly, "not a yes or no question", "label")
    f.text(24, ly + 26, "ZS zero-shot · CoT chain of thought · MA1 to MA3 three multi-attempt runs · "
           "SC self-critique, final answer · ET extended thinking", "note")
    f.text(24, ly + 56, "A matching final answer is not a checked proof. No proof here has been "
           "checked by a mathematician.", "say")
    return f


if __name__ == "__main__":
    print(answers().save(OUT / "answers"))
