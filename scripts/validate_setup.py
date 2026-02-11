#!/usr/bin/env python3
"""
Validation Script for 1stProof Experiment
==========================================
Runs a series of checks to ensure the experiment setup is valid
before committing to the full (expensive) run.

Tests:
1. API connection and authentication
2. Question file integrity
3. Single question test (Q1, zero_shot only - cheapest mode)
4. File saving and hash verification
5. Directory structure validation

Author: Andrew Young
Co-Author: Claude
"""

import anthropic
import json
import hashlib
import sys
from pathlib import Path
from datetime import datetime, timezone

# Import from main script
sys.path.insert(0, str(Path(__file__).parent))
from run_experiment import (
    MODEL_ID, MAX_OUTPUT_TOKENS, THINKING_EFFORT,
    QUESTIONS_FILE, RESPONSES_DIR, AUDIT_LOG_FILE,
    load_questions, sha256_hash, get_timestamp, ensure_dir
)

def test_api_connection():
    """Test 1: Verify API connection and model availability."""
    print("\n" + "="*60)
    print("TEST 1: API Connection")
    print("="*60)

    try:
        client = anthropic.Anthropic()

        # Simple test call with minimal tokens
        response = client.messages.create(
            model=MODEL_ID,
            max_tokens=50,
            temperature=0,
            messages=[{"role": "user", "content": "Reply with just 'OK' to confirm connection."}]
        )

        if response.content[0].text:
            print(f"  [PASS] Connected to {MODEL_ID}")
            print(f"  Response: {response.content[0].text[:50]}")
            print(f"  Tokens: {response.usage.input_tokens} in / {response.usage.output_tokens} out")
            return True, client
        else:
            print("  [FAIL] Empty response")
            return False, None

    except anthropic.AuthenticationError:
        print("  [FAIL] Authentication error - check ANTHROPIC_API_KEY")
        return False, None
    except anthropic.NotFoundError:
        print(f"  [FAIL] Model {MODEL_ID} not found - may not be available yet")
        return False, None
    except Exception as e:
        print(f"  [FAIL] {type(e).__name__}: {e}")
        return False, None


def test_questions_file():
    """Test 2: Verify questions file is valid."""
    print("\n" + "="*60)
    print("TEST 2: Questions File Integrity")
    print("="*60)

    try:
        questions = load_questions()

        # Check structure
        assert "questions" in questions, "Missing 'questions' key"
        assert len(questions["questions"]) == 10, f"Expected 10 questions, got {len(questions['questions'])}"

        # Check each question
        for q in questions["questions"]:
            assert "id" in q, f"Missing 'id' in question"
            assert "field" in q, f"Missing 'field' in {q.get('id', 'unknown')}"
            assert "question" in q, f"Missing 'question' in {q.get('id', 'unknown')}"
            assert len(q["question"]) > 50, f"Question too short: {q['id']}"

        print(f"  [PASS] All 10 questions validated")
        print(f"  Fields: {', '.join(q['field'] for q in questions['questions'][:3])}...")
        return True

    except Exception as e:
        print(f"  [FAIL] {e}")
        return False


def test_directory_structure():
    """Test 3: Verify directory structure."""
    print("\n" + "="*60)
    print("TEST 3: Directory Structure")
    print("="*60)

    try:
        base_dir = Path(__file__).parent.parent

        required_dirs = [
            base_dir / "questions",
            base_dir / "responses",
            base_dir / "audit_logs",
            base_dir / "scripts",
        ]

        for d in required_dirs:
            ensure_dir(d)
            assert d.exists(), f"Directory missing: {d}"
            print(f"  [PASS] {d.name}/")

        # Check questions file exists
        assert QUESTIONS_FILE.exists(), "questions.json missing"
        print(f"  [PASS] questions.json")

        return True

    except Exception as e:
        print(f"  [FAIL] {e}")
        return False


def test_single_question(client):
    """Test 4: Run Q1 with zero_shot mode (cheapest test)."""
    print("\n" + "="*60)
    print("TEST 4: Single Question Test (Q1, zero_shot)")
    print("="*60)

    try:
        questions = load_questions()
        q1 = questions["questions"][0]

        print(f"  Question: {q1['id']} ({q1['field']})")
        print(f"  Text: {q1['question'][:80]}...")
        print(f"  Sending to {MODEL_ID}...")

        prompt = f"""Solve the following research-level mathematics problem:

**{q1['id']}**: {q1['question']}

Provide a complete, rigorous solution or proof."""

        start_time = get_timestamp()

        response = client.messages.create(
            model=MODEL_ID,
            max_tokens=4096,  # Lower for test
            temperature=0,
            messages=[{"role": "user", "content": prompt}]
        )

        end_time = get_timestamp()
        response_text = response.content[0].text

        print(f"  [PASS] Response received")
        print(f"  Length: {len(response_text)} chars")
        print(f"  Tokens: {response.usage.input_tokens} in / {response.usage.output_tokens} out")
        print(f"  Stop reason: {response.stop_reason}")
        print(f"  Preview: {response_text[:200]}...")

        # Test hash
        response_hash = sha256_hash(response_text)
        print(f"  Hash: {response_hash[:32]}...")

        # Save test result
        test_dir = RESPONSES_DIR / "validation_test"
        ensure_dir(test_dir)

        test_result = {
            "mode": "validation_test",
            "question_id": q1["id"],
            "model": MODEL_ID,
            "response": response_text,
            "response_hash": response_hash,
            "timestamp": start_time,
            "tokens": {
                "input": response.usage.input_tokens,
                "output": response.usage.output_tokens
            }
        }

        with open(test_dir / "q1_validation.json", "w") as f:
            json.dump(test_result, f, indent=2)

        print(f"  [PASS] Test result saved to responses/validation_test/")

        return True, response_text

    except Exception as e:
        print(f"  [FAIL] {type(e).__name__}: {e}")
        return False, None


def test_extended_thinking(client):
    """Test 5: Verify extended thinking API works."""
    print("\n" + "="*60)
    print("TEST 5: Extended Thinking API (minimal test)")
    print("="*60)

    try:
        print(f"  Testing adaptive thinking with effort='{THINKING_EFFORT}'...")

        response = client.messages.create(
            model=MODEL_ID,
            max_tokens=1024,  # Small for test
            temperature=1,
            thinking={
                "type": "adaptive"
            },
            output_config={
                "effort": "low"  # Use low effort for validation test
            },
            messages=[{"role": "user", "content": "What is 2+2? Think step by step."}]
        )

        # Check for thinking block
        has_thinking = any(block.type == "thinking" for block in response.content)
        has_text = any(block.type == "text" for block in response.content)

        if has_thinking:
            thinking_block = next(b for b in response.content if b.type == "thinking")
            print(f"  [PASS] Thinking block received")
            print(f"  Thinking preview: {thinking_block.thinking[:100]}...")
        else:
            print(f"  [WARN] No thinking block (may be normal for simple questions)")

        if has_text:
            text_block = next(b for b in response.content if b.type == "text")
            print(f"  [PASS] Text response received: {text_block.text[:50]}...")

        print(f"  Tokens: {response.usage.input_tokens} in / {response.usage.output_tokens} out")

        return True

    except Exception as e:
        print(f"  [FAIL] {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_hash_verification():
    """Test 6: Verify hash system works correctly."""
    print("\n" + "="*60)
    print("TEST 6: Hash Verification System")
    print("="*60)

    try:
        test_text = "This is a test response for hash verification."
        hash1 = sha256_hash(test_text)
        hash2 = sha256_hash(test_text)
        hash3 = sha256_hash(test_text + " modified")

        assert hash1 == hash2, "Same text should produce same hash"
        assert hash1 != hash3, "Different text should produce different hash"

        print(f"  [PASS] Hash consistency verified")
        print(f"  Original: {hash1[:32]}...")
        print(f"  Same:     {hash2[:32]}...")
        print(f"  Modified: {hash3[:32]}...")

        return True

    except Exception as e:
        print(f"  [FAIL] {e}")
        return False


def run_all_validations():
    """Run all validation tests."""
    print("\n" + "#"*60)
    print("1stProof Experiment Validation Suite")
    print(f"Model: {MODEL_ID}")
    print(f"Time: {get_timestamp()}")
    print("#"*60)

    results = {}

    # Test 1: API
    results["api"], client = test_api_connection()

    if not results["api"]:
        print("\n[ABORT] Cannot continue without API connection")
        return results

    # Test 2: Questions
    results["questions"] = test_questions_file()

    # Test 3: Directories
    results["directories"] = test_directory_structure()

    # Test 4: Single question
    results["single_question"], _ = test_single_question(client)

    # Test 5: Extended thinking
    results["extended_thinking"] = test_extended_thinking(client)

    # Test 6: Hash verification
    results["hash_verification"] = test_hash_verification()

    # Summary
    print("\n" + "#"*60)
    print("VALIDATION SUMMARY")
    print("#"*60)

    all_passed = True
    for test, passed in results.items():
        status = "[PASS]" if passed else "[FAIL]"
        print(f"  {status} {test}")
        if not passed:
            all_passed = False

    print()
    if all_passed:
        print("All validations PASSED! Ready to run full experiment.")
    else:
        print("Some validations FAILED. Review and fix before running full experiment.")

    return results


if __name__ == "__main__":
    run_all_validations()
