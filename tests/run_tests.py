"""
AgroLogic AI - Automated Test Runner
CCS2582 Knowledge Representation - Group 02

Executes every row in tests/test_cases.csv against backend.diagnosis_service.diagnose().
"""

from __future__ import annotations

import csv
from pathlib import Path

from backend.diagnosis_service import diagnose
from backend.prolog_bridge import PrologBridgeError

TESTS_CSV = Path(__file__).resolve().parent / "test_cases.csv"


def _split_list(value: str) -> list[str]:
    return [item.strip() for item in value.split(";") if item.strip()]


def main() -> None:
    passed = 0
    failed = 0

    with TESTS_CSV.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            case_id = row["case_id"]
            case_type = row["case_type"]
            crop_id = row["crop_id"]
            confirmed = _split_list(row["confirmed_symptoms"])
            absent = _split_list(row["absent_symptoms"])
            uncertain = _split_list(row["uncertain_symptoms"])
            expected_status = row["expected_status"]
            expected_disease = row["expected_disease"]

            try:
                result = diagnose(
                    crop_id=crop_id,
                    confirmed_symptoms=confirmed,
                    absent_symptoms=absent,
                    uncertain_symptoms=uncertain,
                )
                actual_status = result.get("status", "")
                matched_diseases = [d["disease"] for d in result.get("possible_diseases", [])]

                if expected_status == "error_400":
                    print(f"[FAIL] {case_id} ({case_type}): expected error_400, got {actual_status}")
                    failed += 1
                elif expected_status == "possible_diseases_found":
                    if actual_status == expected_status and expected_disease in matched_diseases:
                        print(f"[PASS] {case_id} ({case_type}): {crop_id} -> {expected_disease}")
                        passed += 1
                    else:
                        print(
                            f"[FAIL] {case_id} ({case_type}): expected {expected_disease}, "
                            f"got status={actual_status}, diseases={matched_diseases}"
                        )
                        failed += 1
                else:
                    if actual_status == expected_status:
                        print(f"[PASS] {case_id} ({case_type}): {crop_id} -> {actual_status}")
                        passed += 1
                    else:
                        print(
                            f"[FAIL] {case_id} ({case_type}): expected {expected_status}, "
                            f"got {actual_status} ({matched_diseases})"
                        )
                        failed += 1

            except PrologBridgeError as exc:
                if expected_status == "error_400":
                    print(f"[PASS] {case_id} ({case_type}): properly rejected ({exc})")
                    passed += 1
                else:
                    print(f"[FAIL] {case_id} ({case_type}): unexpected error ({exc})")
                    failed += 1

    total = passed + failed
    print(f"\nSummary: {passed}/{total} passed, {failed} failed.")


if __name__ == "__main__":
    main()
