#!/usr/bin/env python3
"""
1stProof Benchmark Experiment Runner
=====================================
Tests Claude Opus 4.6 on the 1stProof research-level mathematics benchmark.

This script:
1. Loads questions from questions.json
2. Sends each question to Claude Opus 4.6 via API
3. Records responses with timestamps and SHA-256 hashes
4. Creates an immutable audit log for verification

Author: Andrew Young
Date: 2026-02-11
Repository: https://github.com/[your-username]/1stProof-Opus-Experiment
"""

import anthropic
import json
import hashlib
import os
from datetime import datetime, timezone
from pathlib import Path

# Configuration
MODEL_ID = "claude-opus-4-6-20250929"
TEMPERATURE = 0  # Deterministic for reproducibility
MAX_TOKENS = 16000  # Allow detailed mathematical proofs

# Paths
BASE_DIR = Path(__file__).parent.parent
QUESTIONS_FILE = BASE_DIR / "questions" / "questions.json"
RESPONSES_DIR = BASE_DIR / "responses"
AUDIT_LOG_FILE = BASE_DIR / "audit_logs" / "experiment_audit.json"

# System prompt for mathematical rigor
SYSTEM_PROMPT = """You are a research mathematician tasked with solving research-level mathematics problems.

Your response must:
1. Provide rigorous mathematical proofs meeting publication standards
2. Cite relevant peer-reviewed papers or arXiv preprints with precise statement numbers where applicable
3. Show all steps clearly with proper mathematical notation
4. State any assumptions made
5. If the answer is unknown or you cannot solve it, explain your partial progress and where you got stuck

This is part of the 1stProof benchmark evaluation. Solve autonomously without asking for clarification."""


def sha256_hash(text: str) -> str:
    """Generate SHA-256 hash of text."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def load_questions() -> dict:
    """Load questions from JSON file."""
    with open(QUESTIONS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def get_timestamp() -> str:
    """Get ISO 8601 timestamp in UTC."""
    return datetime.now(timezone.utc).isoformat()


def call_claude(client: anthropic.Anthropic, question: str, question_id: str) -> dict:
    """Send question to Claude and record response with metadata."""

    prompt = f"""Solve the following research-level mathematics problem:

**{question_id}**: {question}

Provide a complete, rigorous solution or proof. If you cannot fully solve it, provide your best partial progress."""

    start_time = get_timestamp()

    response = client.messages.create(
        model=MODEL_ID,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    end_time = get_timestamp()
    response_text = response.content[0].text

    return {
        "question_id": question_id,
        "model": MODEL_ID,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "prompt": prompt,
        "prompt_hash": sha256_hash(prompt),
        "response": response_text,
        "response_hash": sha256_hash(response_text),
        "start_timestamp": start_time,
        "end_timestamp": end_time,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "stop_reason": response.stop_reason
    }


def save_response(result: dict) -> None:
    """Save individual response to file."""
    filename = RESPONSES_DIR / f"{result['question_id']}_response.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    # Also save markdown version for readability
    md_filename = RESPONSES_DIR / f"{result['question_id']}_response.md"
    with open(md_filename, 'w', encoding='utf-8') as f:
        f.write(f"# {result['question_id']} Response\n\n")
        f.write(f"**Model:** {result['model']}\n")
        f.write(f"**Timestamp:** {result['start_timestamp']}\n")
        f.write(f"**Response Hash (SHA-256):** `{result['response_hash']}`\n\n")
        f.write("---\n\n")
        f.write(result['response'])


def update_audit_log(results: list) -> None:
    """Update the master audit log."""
    audit_data = {
        "experiment_name": "1stProof Benchmark - Claude Opus 4.6",
        "benchmark_source": "https://1stproof.org/",
        "paper": "https://arxiv.org/abs/2602.05192",
        "answers_release_date": "2026-02-13",
        "experiment_date": get_timestamp(),
        "model_id": MODEL_ID,
        "methodology": {
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
            "single_attempt": True,
            "human_intervention": False,
            "autonomous": True
        },
        "results_summary": [
            {
                "question_id": r["question_id"],
                "prompt_hash": r["prompt_hash"],
                "response_hash": r["response_hash"],
                "timestamp": r["start_timestamp"],
                "tokens_used": r["input_tokens"] + r["output_tokens"]
            }
            for r in results
        ],
        "master_hash": sha256_hash(json.dumps([r["response_hash"] for r in results], sort_keys=True))
    }

    with open(AUDIT_LOG_FILE, 'w', encoding='utf-8') as f:
        json.dump(audit_data, f, indent=2, ensure_ascii=False)

    print(f"\nAudit log saved to: {AUDIT_LOG_FILE}")
    print(f"Master hash: {audit_data['master_hash']}")


def run_single_question(question_id: str) -> None:
    """Run experiment for a single question."""
    client = anthropic.Anthropic()
    questions_data = load_questions()

    question = next(
        (q for q in questions_data["questions"] if q["id"] == question_id),
        None
    )

    if not question:
        print(f"Question {question_id} not found!")
        return

    print(f"\n{'='*60}")
    print(f"Processing {question_id} ({question['field']})")
    print(f"{'='*60}")
    print(f"Question: {question['question'][:100]}...")

    result = call_claude(client, question["question"], question_id)
    save_response(result)

    print(f"Response saved!")
    print(f"Hash: {result['response_hash']}")
    print(f"Tokens: {result['input_tokens']} in / {result['output_tokens']} out")


def run_all_questions() -> None:
    """Run experiment for all questions."""
    client = anthropic.Anthropic()
    questions_data = load_questions()
    results = []

    print(f"\n{'#'*60}")
    print("1stProof Benchmark Experiment")
    print(f"Model: {MODEL_ID}")
    print(f"Started: {get_timestamp()}")
    print(f"{'#'*60}")

    for q in questions_data["questions"]:
        print(f"\n{'='*60}")
        print(f"Processing {q['id']} ({q['field']})")
        print(f"{'='*60}")
        print(f"Question: {q['question'][:80]}...")

        result = call_claude(client, q["question"], q["id"])
        results.append(result)
        save_response(result)

        print(f"Response saved!")
        print(f"Hash: {result['response_hash']}")
        print(f"Tokens: {result['input_tokens']} in / {result['output_tokens']} out")

    update_audit_log(results)
    print(f"\n{'#'*60}")
    print("Experiment Complete!")
    print(f"{'#'*60}")


if __name__ == "__main__":
    import sys

    # Ensure directories exist
    RESPONSES_DIR.mkdir(exist_ok=True)
    AUDIT_LOG_FILE.parent.mkdir(exist_ok=True)

    if len(sys.argv) > 1:
        # Run single question: python run_experiment.py Q1
        run_single_question(sys.argv[1].upper())
    else:
        # Run all questions
        run_all_questions()
