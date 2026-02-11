#!/usr/bin/env python3
"""
Hash Verification Script
========================
Verifies the integrity of experiment responses using SHA-256 hashes.
"""

import json
import hashlib
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
RESPONSES_DIR = BASE_DIR / "responses"
AUDIT_LOG_FILE = BASE_DIR / "audit_logs" / "experiment_audit.json"


def sha256_hash(text: str) -> str:
    """Generate SHA-256 hash of text."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def verify_responses() -> None:
    """Verify all response hashes match."""
    print("=" * 60)
    print("1stProof Response Hash Verification")
    print("=" * 60)

    if not AUDIT_LOG_FILE.exists():
        print("ERROR: Audit log not found. Run experiment first.")
        return

    with open(AUDIT_LOG_FILE, 'r') as f:
        audit_data = json.load(f)

    all_valid = True

    for result in audit_data["results_summary"]:
        qid = result["question_id"]
        expected_hash = result["response_hash"]

        response_file = RESPONSES_DIR / f"{qid}_response.json"

        if not response_file.exists():
            print(f"[MISSING] {qid}: Response file not found")
            all_valid = False
            continue

        with open(response_file, 'r') as f:
            response_data = json.load(f)

        actual_hash = sha256_hash(response_data["response"])

        if actual_hash == expected_hash:
            print(f"[VALID]   {qid}: {expected_hash[:16]}...")
        else:
            print(f"[INVALID] {qid}: Hash mismatch!")
            print(f"          Expected: {expected_hash}")
            print(f"          Actual:   {actual_hash}")
            all_valid = False

    print("=" * 60)

    # Verify master hash
    response_hashes = [r["response_hash"] for r in audit_data["results_summary"]]
    expected_master = audit_data["master_hash"]
    actual_master = sha256_hash(json.dumps(response_hashes, sort_keys=True))

    if actual_master == expected_master:
        print(f"[VALID]   Master hash: {expected_master[:32]}...")
    else:
        print(f"[INVALID] Master hash mismatch!")
        all_valid = False

    print("=" * 60)
    if all_valid:
        print("All hashes verified successfully!")
    else:
        print("WARNING: Some hashes failed verification!")


if __name__ == "__main__":
    verify_responses()
