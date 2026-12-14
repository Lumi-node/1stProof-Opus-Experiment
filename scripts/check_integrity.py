#!/usr/bin/env python3
"""Check the integrity claims the README makes about this repository.

1. Every hash stored in a response record (responses/**/*.json) is the SHA-256 of
   the text field it names: response_hash of response, prompt_hash of prompt, and so on.
2. Every readable copy (responses/**/<mode>.md) names the same answer hash as its
   .json record and contains the recorded answer text unchanged.
3. Every response hash in audit_logs/experiment_audit.json belongs to a response
   record, and master_hash is the SHA-256 of the list of those hashes, computed as
   scripts/run_experiment.py computes it.
4. Every local link and image in README.md points to a file or directory that
   exists, and every link to #anchor names a heading of the README.
5. Every quote in answer-analysis/final_answers.json (the sentence in which an
   answer states its final yes or no) appears in that answer's record, and the
   stop reason it lists is the recorded one.

Standard library only. Exits 0 when every check passes and 1 otherwise.

    python3 scripts/check_integrity.py            # check this repository
    python3 scripts/check_integrity.py --selftest # show that each check catches a planted fault
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD_HASH = re.compile(r"\*\*(?:Final )?Response Hash:\*\*\s*`([0-9a-f]{64})`")
LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_ATTR = re.compile(r"""\b(?:src|href|srcset)\s*=\s*["']([^"']+)["']""")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def answer_field(record: dict) -> str:
    """The field that holds the answer: final_response for self-critique, else response."""
    return "final_response" if "final_response" in record else "response"


def check_records(root: Path) -> tuple[list[str], int]:
    errors, checked = [], 0
    paths = sorted((root / "responses").rglob("*.json"))
    if not paths:
        errors.append("responses/: no response records found")
    for path in paths:
        rel = path.relative_to(root)
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{rel}: cannot read ({exc})")
            continue
        hash_fields = [k for k in record if k.endswith("_hash")]
        if not hash_fields:
            errors.append(f"{rel}: no *_hash field")
        for field in hash_fields:
            source = field[: -len("_hash")]
            if not isinstance(record.get(source), str):
                errors.append(f"{rel}: {field} has no text field {source!r}")
                continue
            checked += 1
            if sha256(record[source]) != record[field]:
                errors.append(f"{rel}: {field} is not the SHA-256 of {source}")
    return errors, checked


def check_readable_copies(root: Path) -> tuple[list[str], int]:
    errors, checked = [], 0
    for md in sorted((root / "responses").rglob("*.md")):
        rel = md.relative_to(root)
        js = md.with_suffix(".json")
        if not js.exists():
            errors.append(f"{rel}: no matching .json record")
            continue
        record = json.loads(js.read_text(encoding="utf-8"))
        text = md.read_text(encoding="utf-8")
        field = answer_field(record)
        checked += 1
        found = MD_HASH.search(text)
        if not found:
            errors.append(f"{rel}: no response hash line")
        elif found.group(1) != record.get(f"{field}_hash"):
            errors.append(f"{rel}: hash line differs from {js.name} {field}_hash")
        if record.get(field, "").strip() not in text:
            errors.append(f"{rel}: does not contain the recorded {field} of {js.name}")
    return errors, checked


def check_audit_log(root: Path) -> tuple[list[str], int]:
    path = root / "audit_logs" / "experiment_audit.json"
    if not path.exists():
        return [f"{path.relative_to(root)}: missing"], 0
    audit = json.loads(path.read_text(encoding="utf-8"))
    known = set()
    for rec_path in (root / "responses").rglob("*.json"):
        record = json.loads(rec_path.read_text(encoding="utf-8"))
        for field in ("response_hash", "final_response_hash"):
            if field in record:
                known.add(record[field])
    errors = []
    hashes = [r["response_hash"] for r in audit.get("results_summary", [])]
    for entry in audit.get("results_summary", []):
        if entry["response_hash"] not in known:
            errors.append(f"audit log: {entry['question_id']} {entry['mode']} hash matches no response record")
    master = sha256(json.dumps(hashes, sort_keys=True))
    if master != audit.get("master_hash"):
        errors.append("audit log: master_hash is not the SHA-256 of the listed response hashes")
    return errors, len(hashes)


def slug(heading: str, seen: dict[str, int]) -> str:
    """GitHub's anchor for a heading: lower case, punctuation dropped, spaces to hyphens."""
    text = re.sub(r"<[^>]+>", "", heading)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    base = re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")
    n = seen.get(base, 0)
    seen[base] = n + 1
    return base if n == 0 else f"{base}-{n}"


def strip_code(text: str) -> str:
    """Drop fenced code blocks and inline code, which can hold link-like text."""
    text = re.sub(r"^(```|~~~).*?^\1[^\n]*$", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def check_readme_links(root: Path, readme: str = "README.md") -> tuple[list[str], int]:
    path = root / readme
    if not path.exists():
        return [f"{readme}: missing"], 0
    text = strip_code(path.read_text(encoding="utf-8"))
    seen: dict[str, int] = {}
    anchors = {slug(m.group(2), seen) for line in text.splitlines() if (m := HEADING.match(line))}
    targets = LINK.findall(text) + [
        part.strip().split()[0]
        for value in HTML_ATTR.findall(text)
        for part in value.split(",")
        if part.strip()
    ]
    errors, checked = [], 0
    for target in targets:
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):  # http:, https:, mailto: ...
            continue
        checked += 1
        local, _, fragment = target.partition("#")
        if not local:
            if fragment not in anchors:
                errors.append(f"{readme}: link #{fragment} names no heading")
            continue
        if not (path.parent / local).resolve().exists():
            errors.append(f"{readme}: {target} does not exist")
    return errors, checked


def check_final_answers(root: Path) -> tuple[list[str], int]:
    rel = Path("answer-analysis") / "final_answers.json"
    if not (root / rel).exists():
        return [f"{rel}: missing"], 0
    data = json.loads((root / rel).read_text(encoding="utf-8"))
    errors, checked = [], 0
    for question in data.get("questions", []):
        qid = question["id"]
        answers = question.get("answers", {})
        for mode in data.get("modes", []):
            if mode not in answers:
                errors.append(f"{rel}: {qid} has no entry for {mode}")
                continue
            entry = answers[mode]
            path = root / "responses" / qid / f"{mode}.json"
            if not path.exists():
                errors.append(f"{rel}: {qid} {mode}: no record {path.relative_to(root)}")
                continue
            record = json.loads(path.read_text(encoding="utf-8"))
            checked += 1
            if entry.get("stop_reason") != record.get("stop_reason"):
                errors.append(f"{rel}: {qid} {mode}: stop_reason differs from the record")
            if question.get("official_answer") is None:
                continue
            if not entry.get("final_answer"):
                errors.append(f"{rel}: {qid} {mode}: no final_answer")
            quote = entry.get("quote") or ""
            if not quote or quote not in record.get(answer_field(record), ""):
                errors.append(f"{rel}: {qid} {mode}: quote is not in the recorded answer")
            said = {w.lower() for w in re.findall(r"\b(yes|no)\b", quote, re.I)}
            if entry.get("final_answer") in ("yes", "no") and said - {entry["final_answer"]}:
                errors.append(f"{rel}: {qid} {mode}: final_answer {entry['final_answer']!r} "
                              f"contradicts its quote")
    return errors, checked


CHECKS = (
    ("hashes in response records", check_records),
    ("readable copies (.md)", check_readable_copies),
    ("audit log and master hash", check_audit_log),
    ("README local links and images", check_readme_links),
    ("final answers quoted from the records", check_final_answers),
)


def run(root: Path, quiet: bool = False) -> list[str]:
    failures = []
    for name, check in CHECKS:
        errors, checked = check(root)
        failures += errors
        if not quiet:
            status = "ok" if not errors else f"{len(errors)} FAILED"
            print(f"{name}: {checked} checked, {status}")
            for err in errors:
                print(f"  {err}")
    return failures


def selftest() -> int:
    """Plant one fault per check in a copy of a small repository and require each to be caught."""
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "clean"
        rec_dir = base / "responses" / "Q1"
        rec_dir.mkdir(parents=True)
        answer = "Yes. The measures are mutually singular."
        record = {"prompt": "Q1?", "prompt_hash": sha256("Q1?"),
                  "response": answer, "response_hash": sha256(answer)}
        (rec_dir / "zero_shot.json").write_text(json.dumps(record), encoding="utf-8")
        (rec_dir / "zero_shot.md").write_text(
            f"# Q1\n\n**Response Hash:** `{sha256(answer)}`\n\n## Response\n\n{answer}\n", encoding="utf-8")
        (base / "audit_logs").mkdir()
        hashes = [sha256(answer)]
        (base / "audit_logs" / "experiment_audit.json").write_text(json.dumps({
            "results_summary": [{"question_id": "Q1", "mode": "zero_shot", "response_hash": hashes[0]}],
            "master_hash": sha256(json.dumps(hashes, sort_keys=True))}), encoding="utf-8")
        (base / "README.md").write_text(
            "# Title\n\n## Read the record\n\nSee [the answer](responses/Q1/zero_shot.md), "
            "[below](#read-the-record) and <img src=\"responses/Q1/zero_shot.md\">.\n"
            "```\n[not a link](missing.md)\n```\n", encoding="utf-8")
        (base / "answer-analysis").mkdir()
        (base / "answer-analysis" / "final_answers.json").write_text(json.dumps({
            "modes": ["zero_shot"],
            "questions": [{"id": "Q1", "official_answer": "yes", "answers": {"zero_shot": {
                "final_answer": "yes", "quote": "Yes. The measures are", "stop_reason": None}}}],
        }), encoding="utf-8")

        if run(base, quiet=True):
            print("selftest: the clean copy should pass and did not")
            return 1

        def edit(rel: str, old: str, new: str):
            def apply(root: Path):
                p = root / rel
                p.write_text(p.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
            return apply

        faults = {
            "an answer changed after hashing": edit("responses/Q1/zero_shot.json", "singular.", "equivalent."),
            "a readable copy changed": edit("responses/Q1/zero_shot.md", "mutually singular", "equivalent"),
            "an audit hash changed": edit("audit_logs/experiment_audit.json", hashes[0][:8], "00000000"),
            "a broken file link": edit("README.md", "responses/Q1/zero_shot.md)", "responses/Q1/gone.md)"),
            "a broken image": edit("README.md", 'src="responses/Q1/zero_shot.md"', 'src="figure.svg"'),
            "a broken anchor": edit("README.md", "(#read-the-record)", "(#read-the-results)"),
            "a quote not in the answer": edit("answer-analysis/final_answers.json",
                                              '"Yes. The measures are"', '"Yes. The answers are"'),
            "a final answer its quote contradicts": edit("answer-analysis/final_answers.json",
                                                         '"final_answer": "yes"', '"final_answer": "no"'),
            "a wrong stop reason": edit("answer-analysis/final_answers.json",
                                        '"stop_reason": null', '"stop_reason": "end_turn"'),
        }
        missed = []
        for name, plant in faults.items():
            copy = Path(tmp) / "fault"
            shutil.rmtree(copy, ignore_errors=True)
            shutil.copytree(base, copy)
            plant(copy)
            caught = run(copy, quiet=True)
            print(f"selftest: {name}: {'caught' if caught else 'MISSED'}")
            if not caught:
                missed.append(name)
        return 1 if missed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root (default: this repository)")
    parser.add_argument("--selftest", action="store_true", help="plant faults in a temporary copy and require each to be caught")
    args = parser.parse_args()
    if args.selftest:
        return selftest()
    failures = run(args.root.resolve())
    print("all checks passed" if not failures else f"{len(failures)} check(s) failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
