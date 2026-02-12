#!/usr/bin/env python3
"""
1stProof Benchmark Experiment Runner - Enhanced Version (Streaming)
====================================================================
Tests Claude Opus 4.6 on the 1stProof research-level mathematics benchmark
using multiple reasoning modes for comparison.

Uses streaming API to handle long-running requests (required for large max_tokens).

Response Modes:
1. Zero-Shot: Single attempt, no guidance
2. Chain-of-Thought: Explicit "think step by step" prompting
3. Extended Thinking: Claude's deep reasoning mode with max budget
4. Multi-Attempt: 3 independent attempts with temperature variation
5. Self-Critique: Generate → Review → Refine cycle

Author: Andrew Young
Co-Author: Claude
Date: 2026-02-11
Repository: https://github.com/Lumi-node/1stProof-Opus-Experiment
"""

import anthropic
import json
import hashlib
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

# =============================================================================
# CONFIGURATION - Adjust these values as needed
# =============================================================================

MODEL_ID = "claude-opus-4-6"  # Latest Opus 4.6 model

# Token limits (Opus 4.6 supports up to 128K output tokens)
MAX_OUTPUT_TOKENS = 32768          # Max output tokens for standard responses
EXTENDED_THINKING_MAX_TOKENS = 128000  # Maximum supported by Opus 4.6 for thinking + response

# Effort levels for adaptive thinking: "low", "medium", "high", "max"
# "max" provides absolute highest capability on Opus 4.6
THINKING_EFFORT = "max"

# Response modes to run
MODES = [
    "zero_shot",
    "chain_of_thought",
    "extended_thinking",
    "multi_attempt",      # Runs 3 attempts
    "self_critique"
]

# =============================================================================
# PATHS
# =============================================================================

BASE_DIR = Path(__file__).parent.parent
QUESTIONS_FILE = BASE_DIR / "questions" / "questions.json"
RESPONSES_DIR = BASE_DIR / "responses"
AUDIT_LOG_FILE = BASE_DIR / "audit_logs" / "experiment_audit.json"

# =============================================================================
# SYSTEM PROMPTS
# =============================================================================

SYSTEM_PROMPT_BASE = """You are a research mathematician tasked with solving research-level mathematics problems.

Your response must:
1. Provide rigorous mathematical proofs meeting publication standards
2. Cite relevant peer-reviewed papers or arXiv preprints with precise statement numbers where applicable
3. Show all steps clearly with proper mathematical notation
4. State any assumptions made
5. If the answer is unknown or you cannot solve it, explain your partial progress and where you got stuck

This is part of the 1stProof benchmark evaluation. Solve autonomously without asking for clarification."""

SYSTEM_PROMPT_COT = """You are a research mathematician tasked with solving research-level mathematics problems.

IMPORTANT: Think through this problem step by step. Break down your reasoning into clear stages:
1. First, understand what the problem is asking
2. Identify relevant mathematical concepts, theorems, and techniques
3. Develop your approach before executing it
4. Work through the proof/solution carefully
5. Verify your answer and check for errors

Your response must:
- Provide rigorous mathematical proofs meeting publication standards
- Cite relevant peer-reviewed papers or arXiv preprints where applicable
- Show all steps clearly with proper mathematical notation
- State any assumptions made

This is part of the 1stProof benchmark evaluation. Solve autonomously without asking for clarification."""

SYSTEM_PROMPT_CRITIQUE = """You are a research mathematician reviewing and improving mathematical proofs.

Your task is to:
1. Carefully analyze the provided solution attempt
2. Identify any errors, gaps, or areas needing improvement
3. Provide a corrected and improved version of the proof
4. Ensure the final answer meets publication standards

Be rigorous and thorough in your critique."""

# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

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


def ensure_dir(path: Path) -> None:
    """Ensure directory exists."""
    path.mkdir(parents=True, exist_ok=True)


# =============================================================================
# STREAMING API CALL FUNCTIONS
# =============================================================================

def call_zero_shot(client: anthropic.Anthropic, question: str, question_id: str) -> dict:
    """Zero-shot: Single attempt with no special prompting. Uses streaming."""

    prompt = f"""Solve the following research-level mathematics problem:

**{question_id}**: {question}

Provide a complete, rigorous solution or proof."""

    start_time = get_timestamp()

    # Use streaming to handle long requests
    with client.messages.stream(
        model=MODEL_ID,
        max_tokens=MAX_OUTPUT_TOKENS,
        temperature=0,
        system=SYSTEM_PROMPT_BASE,
        messages=[{"role": "user", "content": prompt}]
    ) as stream:
        response = stream.get_final_message()

    end_time = get_timestamp()
    response_text = response.content[0].text

    return {
        "mode": "zero_shot",
        "question_id": question_id,
        "model": MODEL_ID,
        "temperature": 0,
        "max_tokens": MAX_OUTPUT_TOKENS,
        "thinking_enabled": False,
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


def call_chain_of_thought(client: anthropic.Anthropic, question: str, question_id: str) -> dict:
    """Chain-of-Thought: Explicit step-by-step prompting. Uses streaming."""

    prompt = f"""Solve the following research-level mathematics problem step by step.

**{question_id}**: {question}

Think through this carefully:
1. What is the problem asking?
2. What mathematical tools and theorems are relevant?
3. What is your proof strategy?
4. Execute the proof step by step.
5. Verify your answer.

Provide a complete, rigorous solution."""

    start_time = get_timestamp()

    with client.messages.stream(
        model=MODEL_ID,
        max_tokens=MAX_OUTPUT_TOKENS,
        temperature=0,
        system=SYSTEM_PROMPT_COT,
        messages=[{"role": "user", "content": prompt}]
    ) as stream:
        response = stream.get_final_message()

    end_time = get_timestamp()
    response_text = response.content[0].text

    return {
        "mode": "chain_of_thought",
        "question_id": question_id,
        "model": MODEL_ID,
        "temperature": 0,
        "max_tokens": MAX_OUTPUT_TOKENS,
        "thinking_enabled": False,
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


def call_extended_thinking(client: anthropic.Anthropic, question: str, question_id: str) -> dict:
    """Extended Thinking: Use Claude's adaptive thinking mode with max effort. Uses streaming."""

    prompt = f"""Solve the following research-level mathematics problem:

**{question_id}**: {question}

Take your time to think deeply about this problem. Provide a complete, rigorous solution or proof."""

    start_time = get_timestamp()

    # Use streaming for extended thinking with large token budget
    # Extended thinking needs higher limit since thinking + response share the budget
    with client.messages.stream(
        model=MODEL_ID,
        max_tokens=EXTENDED_THINKING_MAX_TOKENS,  # Higher limit for thinking + response
        temperature=1,  # Required for extended thinking
        thinking={
            "type": "adaptive"
        },
        output_config={
            "effort": THINKING_EFFORT  # "max" for highest capability on Opus 4.6
        },
        system=SYSTEM_PROMPT_BASE,
        messages=[{"role": "user", "content": prompt}]
    ) as stream:
        response = stream.get_final_message()

    end_time = get_timestamp()

    # Extract thinking and response content
    thinking_content = ""
    response_text = ""

    for block in response.content:
        if block.type == "thinking":
            thinking_content = block.thinking
        elif block.type == "text":
            response_text = block.text

    return {
        "mode": "extended_thinking",
        "question_id": question_id,
        "model": MODEL_ID,
        "temperature": 1,
        "max_tokens": EXTENDED_THINKING_MAX_TOKENS,
        "thinking_enabled": True,
        "thinking_effort": THINKING_EFFORT,
        "prompt": prompt,
        "prompt_hash": sha256_hash(prompt),
        "thinking": thinking_content,
        "thinking_hash": sha256_hash(thinking_content),
        "response": response_text,
        "response_hash": sha256_hash(response_text),
        "start_timestamp": start_time,
        "end_timestamp": end_time,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "stop_reason": response.stop_reason
    }


def call_extended_thinking_continued(client: anthropic.Anthropic, question: str, question_id: str) -> dict:
    """Extended Thinking with Continuation: Two-phase approach for unlimited deep reasoning.

    Phase 1: Extended thinking with max effort (captures deep reasoning even if hits token limit)
    Phase 2: Feed thinking back and request final answer (if Phase 1 produced no response)
    """

    # Phase 1: Deep thinking
    prompt = f"""Solve the following research-level mathematics problem:

**{question_id}**: {question}

Take your time to think deeply about this problem. Provide a complete, rigorous solution or proof."""

    start_time = get_timestamp()

    with client.messages.stream(
        model=MODEL_ID,
        max_tokens=EXTENDED_THINKING_MAX_TOKENS,
        temperature=1,
        thinking={"type": "adaptive"},
        output_config={"effort": THINKING_EFFORT},
        system=SYSTEM_PROMPT_BASE,
        messages=[{"role": "user", "content": prompt}]
    ) as stream:
        response = stream.get_final_message()

    phase1_end_time = get_timestamp()

    # Extract thinking and response content
    thinking_content = ""
    response_text = ""

    for block in response.content:
        if block.type == "thinking":
            thinking_content = block.thinking
        elif block.type == "text":
            response_text = block.text

    phase1_tokens = response.usage.output_tokens
    phase1_stop = response.stop_reason

    # Phase 2: If no response (hit token limit), ask for final answer based on thinking
    phase2_response = ""
    phase2_tokens = 0
    if len(response_text.strip()) == 0 and thinking_content:
        # Truncate thinking if too long for context (keep last ~100K chars of thinking)
        thinking_for_context = thinking_content[-100000:] if len(thinking_content) > 100000 else thinking_content

        continuation_prompt = f"""You previously analyzed this research-level mathematics problem with deep thinking:

**{question_id}**: {question}

Here is your detailed analysis and reasoning:

<your_analysis>
{thinking_for_context}
</your_analysis>

Based on your thorough analysis above, now provide your FINAL ANSWER with a complete, rigorous proof or solution. Be concise but rigorous."""

        with client.messages.stream(
            model=MODEL_ID,
            max_tokens=MAX_OUTPUT_TOKENS,
            temperature=0,
            system=SYSTEM_PROMPT_BASE,
            messages=[{"role": "user", "content": continuation_prompt}]
        ) as stream:
            phase2 = stream.get_final_message()

        phase2_response = phase2.content[0].text
        phase2_tokens = phase2.usage.output_tokens
        response_text = phase2_response

    end_time = get_timestamp()

    return {
        "mode": "extended_thinking_continued",
        "question_id": question_id,
        "model": MODEL_ID,
        "temperature": 1,
        "max_tokens": EXTENDED_THINKING_MAX_TOKENS,
        "thinking_enabled": True,
        "thinking_effort": THINKING_EFFORT,
        "two_phase": True,
        "prompt": prompt,
        "prompt_hash": sha256_hash(prompt),
        "thinking": thinking_content,
        "thinking_hash": sha256_hash(thinking_content),
        "phase1_stop_reason": phase1_stop,
        "phase1_tokens": phase1_tokens,
        "phase2_response": phase2_response,
        "phase2_tokens": phase2_tokens,
        "response": response_text,
        "response_hash": sha256_hash(response_text),
        "start_timestamp": start_time,
        "end_timestamp": end_time,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": phase1_tokens + phase2_tokens,
        "stop_reason": "continued" if phase2_response else phase1_stop
    }


def call_multi_attempt(client: anthropic.Anthropic, question: str, question_id: str) -> list:
    """Multi-Attempt: 3 independent attempts with temperature variation. Uses streaming."""

    prompt = f"""Solve the following research-level mathematics problem:

**{question_id}**: {question}

Provide a complete, rigorous solution or proof."""

    attempts = []
    temperatures = [0.3, 0.5, 0.7]  # Varying temperatures for diversity

    for i, temp in enumerate(temperatures, 1):
        start_time = get_timestamp()

        with client.messages.stream(
            model=MODEL_ID,
            max_tokens=MAX_OUTPUT_TOKENS,
            temperature=temp,
            system=SYSTEM_PROMPT_BASE,
            messages=[{"role": "user", "content": prompt}]
        ) as stream:
            response = stream.get_final_message()

        end_time = get_timestamp()
        response_text = response.content[0].text

        attempts.append({
            "mode": f"multi_attempt_{i}",
            "attempt_number": i,
            "question_id": question_id,
            "model": MODEL_ID,
            "temperature": temp,
            "max_tokens": MAX_OUTPUT_TOKENS,
            "thinking_enabled": False,
            "prompt": prompt,
            "prompt_hash": sha256_hash(prompt),
            "response": response_text,
            "response_hash": sha256_hash(response_text),
            "start_timestamp": start_time,
            "end_timestamp": end_time,
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
            "stop_reason": response.stop_reason
        })

        print(f"    Attempt {i}/3 complete (temp={temp})")

    return attempts


def call_self_critique(client: anthropic.Anthropic, question: str, question_id: str) -> dict:
    """Self-Critique: Generate → Review → Refine cycle. Uses streaming."""

    # Step 1: Initial attempt
    initial_prompt = f"""Solve the following research-level mathematics problem:

**{question_id}**: {question}

Provide a complete, rigorous solution or proof."""

    start_time = get_timestamp()

    with client.messages.stream(
        model=MODEL_ID,
        max_tokens=MAX_OUTPUT_TOKENS,
        temperature=0,
        system=SYSTEM_PROMPT_BASE,
        messages=[{"role": "user", "content": initial_prompt}]
    ) as stream:
        initial_response = stream.get_final_message()

    initial_text = initial_response.content[0].text

    # Step 2: Self-critique and refinement
    critique_prompt = f"""Here is a solution attempt for a research-level mathematics problem:

**Problem ({question_id})**: {question}

**Attempted Solution**:
{initial_text}

---

Please:
1. Critically analyze this solution for errors, gaps, or weaknesses
2. Identify any incorrect statements or logical flaws
3. Provide a corrected and improved version of the proof
4. Ensure the final answer is rigorous and publication-ready

If the original solution is correct, confirm this and explain why it is rigorous."""

    with client.messages.stream(
        model=MODEL_ID,
        max_tokens=MAX_OUTPUT_TOKENS,
        temperature=0,
        system=SYSTEM_PROMPT_CRITIQUE,
        messages=[{"role": "user", "content": critique_prompt}]
    ) as stream:
        critique_response = stream.get_final_message()

    end_time = get_timestamp()
    critique_text = critique_response.content[0].text

    return {
        "mode": "self_critique",
        "question_id": question_id,
        "model": MODEL_ID,
        "temperature": 0,
        "max_tokens": MAX_OUTPUT_TOKENS,
        "thinking_enabled": False,
        "initial_prompt": initial_prompt,
        "initial_prompt_hash": sha256_hash(initial_prompt),
        "initial_response": initial_text,
        "initial_response_hash": sha256_hash(initial_text),
        "critique_prompt": critique_prompt,
        "critique_prompt_hash": sha256_hash(critique_prompt),
        "final_response": critique_text,
        "final_response_hash": sha256_hash(critique_text),
        "start_timestamp": start_time,
        "end_timestamp": end_time,
        "total_input_tokens": initial_response.usage.input_tokens + critique_response.usage.input_tokens,
        "total_output_tokens": initial_response.usage.output_tokens + critique_response.usage.output_tokens
    }


# =============================================================================
# FILE SAVING FUNCTIONS
# =============================================================================

def save_result(result: dict, question_id: str) -> None:
    """Save individual result to files."""

    question_dir = RESPONSES_DIR / question_id
    ensure_dir(question_dir)

    mode = result.get("mode", "unknown")

    # Save JSON
    json_file = question_dir / f"{mode}.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    # Save markdown for readability
    md_file = question_dir / f"{mode}.md"
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(f"# {question_id} - {mode.replace('_', ' ').title()}\n\n")
        f.write(f"**Model:** {result.get('model', MODEL_ID)}\n")
        f.write(f"**Timestamp:** {result.get('start_timestamp', 'N/A')}\n")
        f.write(f"**Temperature:** {result.get('temperature', 'N/A')}\n")

        if result.get('thinking_enabled'):
            f.write(f"**Thinking Effort:** {result.get('thinking_effort', 'N/A')}\n")

        # Handle different response structures
        if 'response_hash' in result:
            f.write(f"**Response Hash:** `{result['response_hash']}`\n\n")
        elif 'final_response_hash' in result:
            f.write(f"**Final Response Hash:** `{result['final_response_hash']}`\n\n")

        f.write("---\n\n")

        # Write thinking if present
        if result.get('thinking'):
            f.write("## Internal Thinking\n\n")
            f.write("<details>\n<summary>Click to expand thinking process</summary>\n\n")
            f.write(result['thinking'])
            f.write("\n\n</details>\n\n---\n\n")

        # Write response
        f.write("## Response\n\n")
        if result.get('two_phase'):
            # Extended thinking continued mode
            f.write(f"**Phase 1 Stop Reason:** {result.get('phase1_stop_reason', 'N/A')}\n")
            f.write(f"**Phase 1 Tokens:** {result.get('phase1_tokens', 'N/A')}\n")
            f.write(f"**Phase 2 Tokens:** {result.get('phase2_tokens', 'N/A')}\n\n")
            if result.get('phase2_response'):
                f.write("### Final Answer (Phase 2 - Based on Deep Analysis)\n\n")
                f.write(result['phase2_response'])
            elif result.get('response'):
                f.write(result['response'])
        elif 'response' in result:
            f.write(result['response'])
        elif 'final_response' in result:
            f.write("### Initial Attempt\n\n")
            f.write(result.get('initial_response', ''))
            f.write("\n\n### After Self-Critique\n\n")
            f.write(result['final_response'])


def save_multi_attempt_results(results: list, question_id: str) -> None:
    """Save multi-attempt results."""
    for result in results:
        save_result(result, question_id)


# =============================================================================
# AUDIT LOG
# =============================================================================

def update_audit_log(all_results: dict) -> None:
    """Update the master audit log with all results."""

    ensure_dir(AUDIT_LOG_FILE.parent)

    # Flatten results for summary
    summary = []
    for qid, modes in all_results.items():
        for mode, result in modes.items():
            if isinstance(result, list):  # multi_attempt
                for r in result:
                    summary.append({
                        "question_id": qid,
                        "mode": r["mode"],
                        "response_hash": r["response_hash"],
                        "timestamp": r["start_timestamp"]
                    })
            elif isinstance(result, dict) and "error" not in result:
                hash_key = "response_hash" if "response_hash" in result else "final_response_hash"
                summary.append({
                    "question_id": qid,
                    "mode": result["mode"],
                    "response_hash": result.get(hash_key, "N/A"),
                    "timestamp": result.get("start_timestamp", "N/A")
                })

    audit_data = {
        "experiment_name": "1stProof Benchmark - Claude Opus 4.6 (Multi-Mode)",
        "benchmark_source": "https://1stproof.org/",
        "paper": "https://arxiv.org/abs/2602.05192",
        "answers_release_date": "2026-02-13",
        "experiment_date": get_timestamp(),
        "model_id": MODEL_ID,
        "configuration": {
            "max_output_tokens": MAX_OUTPUT_TOKENS,
            "thinking_mode": "adaptive",
            "thinking_effort": THINKING_EFFORT,
            "modes_tested": MODES,
            "streaming_enabled": True
        },
        "methodology": {
            "autonomous": True,
            "human_intervention": False,
            "modes": {
                "zero_shot": "Single attempt, temperature=0, no special prompting",
                "chain_of_thought": "Explicit step-by-step prompting",
                "extended_thinking": f"Claude's adaptive thinking mode with effort='{THINKING_EFFORT}'",
                "multi_attempt": "3 attempts with temperatures [0.3, 0.5, 0.7]",
                "self_critique": "Generate → Review → Refine cycle"
            }
        },
        "results_summary": summary,
        "master_hash": sha256_hash(json.dumps([r["response_hash"] for r in summary], sort_keys=True)) if summary else "N/A"
    }

    with open(AUDIT_LOG_FILE, 'w', encoding='utf-8') as f:
        json.dump(audit_data, f, indent=2, ensure_ascii=False)

    print(f"\nAudit log saved: {AUDIT_LOG_FILE}")
    print(f"Master hash: {audit_data['master_hash']}")


# =============================================================================
# MAIN EXECUTION
# =============================================================================

def run_question(client: anthropic.Anthropic, question: dict, modes: list) -> dict:
    """Run all specified modes for a single question."""

    qid = question["id"]
    q_text = question["question"]
    results = {}

    for mode in modes:
        print(f"  Running {mode}...")

        try:
            if mode == "zero_shot":
                results[mode] = call_zero_shot(client, q_text, qid)
            elif mode == "chain_of_thought":
                results[mode] = call_chain_of_thought(client, q_text, qid)
            elif mode == "extended_thinking":
                results[mode] = call_extended_thinking(client, q_text, qid)
            elif mode == "extended_thinking_continued":
                results[mode] = call_extended_thinking_continued(client, q_text, qid)
            elif mode == "multi_attempt":
                results[mode] = call_multi_attempt(client, q_text, qid)
            elif mode == "self_critique":
                results[mode] = call_self_critique(client, q_text, qid)

            # Save immediately
            if mode == "multi_attempt":
                save_multi_attempt_results(results[mode], qid)
            else:
                save_result(results[mode], qid)

            print(f"    ✓ {mode} complete")

        except Exception as e:
            print(f"    ✗ {mode} failed: {e}")
            results[mode] = {"error": str(e), "mode": mode}

    return results


def run_single_question(question_id: str, modes: Optional[list] = None) -> None:
    """Run experiment for a single question."""

    client = anthropic.Anthropic()
    questions_data = load_questions()
    modes = modes or MODES

    question = next(
        (q for q in questions_data["questions"] if q["id"] == question_id),
        None
    )

    if not question:
        print(f"Question {question_id} not found!")
        return

    print(f"\n{'='*60}")
    print(f"Processing {question_id} ({question['field']})")
    print(f"Modes: {', '.join(modes)}")
    print(f"{'='*60}")

    results = run_question(client, question, modes)

    print(f"\n{question_id} complete!")


def run_all_questions(modes: Optional[list] = None) -> None:
    """Run experiment for all questions."""

    client = anthropic.Anthropic()
    questions_data = load_questions()
    modes = modes or MODES
    all_results = {}

    print(f"\n{'#'*60}")
    print("1stProof Benchmark Experiment - Multi-Mode (Streaming)")
    print(f"Model: {MODEL_ID}")
    print(f"Modes: {', '.join(modes)}")
    print(f"Adaptive Thinking Effort: {THINKING_EFFORT}")
    print(f"Started: {get_timestamp()}")
    print(f"{'#'*60}")

    for question in questions_data["questions"]:
        print(f"\n{'='*60}")
        print(f"Processing {question['id']} ({question['field']})")
        print(f"{'='*60}")

        all_results[question["id"]] = run_question(client, question, modes)

    update_audit_log(all_results)

    print(f"\n{'#'*60}")
    print("Experiment Complete!")
    print(f"{'#'*60}")


def print_usage():
    """Print usage instructions."""
    print("""
1stProof Benchmark Experiment Runner (Streaming Edition)
=========================================================

Usage:
  python run_experiment.py                    # Run all questions, all modes
  python run_experiment.py Q1                 # Run single question, all modes
  python run_experiment.py Q1 zero_shot       # Run single question, single mode
  python run_experiment.py --modes zero_shot extended_thinking  # All questions, specific modes

Available modes:
  - zero_shot          Single attempt, no guidance
  - chain_of_thought   Step-by-step prompting
  - extended_thinking  Deep reasoning with adaptive thinking
  - multi_attempt      3 attempts with varying temperature
  - self_critique      Generate → Review → Refine

Configuration:
  Edit the CONFIGURATION section at the top of this file to adjust:
  - MODEL_ID
  - MAX_OUTPUT_TOKENS (up to 128K for Opus 4.6)
  - THINKING_EFFORT ("low", "medium", "high", "max")
  - MODES (default modes to run)

Note: This script uses streaming API to handle long-running requests.
""")


if __name__ == "__main__":
    ensure_dir(RESPONSES_DIR)
    ensure_dir(AUDIT_LOG_FILE.parent)

    args = sys.argv[1:]

    if not args:
        run_all_questions()
    elif args[0] in ["-h", "--help"]:
        print_usage()
    elif args[0] == "--modes":
        # Run all questions with specific modes
        modes = args[1:]
        run_all_questions(modes)
    elif args[0].upper().startswith("Q"):
        # Run single question
        qid = args[0].upper()
        modes = args[1:] if len(args) > 1 else None
        run_single_question(qid, modes)
    else:
        print_usage()
