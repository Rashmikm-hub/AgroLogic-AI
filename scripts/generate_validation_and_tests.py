"""
AgroLogic AI - Task 05 & 06 Generator
CCS2582 Knowledge Representation - Group 02

Queries the live SWI-Prolog knowledge base to generate:
1. data/knowledge_validation.csv  (Task 05: KB completeness & consistency audit)
2. tests/test_cases.csv           (Task 06: Structured diagnostic test dataset)
"""

from __future__ import annotations

import csv
from pathlib import Path

from backend.diagnosis_service import KB_FILES
from backend.prolog_bridge import run_prolog_json

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
TESTS_DIR = PROJECT_ROOT / "tests"


def fetch_kb_rules() -> list[dict]:
    """Extract all (crop, disease, required_symptoms, treatment_count, prevention_count) from Prolog."""
    goal = (
        "use_module(library(http/json)), "
        "findall(_{crop:C, disease:D, required:Req, treatments:TCount, preventions:PCount}, ("
        "  diagnosis_rule(C, D, Req), "
        "  findall(T, treatment(D, T), Ts), length(Ts, TCount), "
        "  findall(P, prevention(D, P), Ps), length(Ps, PCount)"
        "), Rows), "
        "json_write_dict(current_output, Rows)"
    )
    return run_prolog_json(goal, files=KB_FILES)


def generate_knowledge_validation(rules: list[dict]) -> Path:
    """Write data/knowledge_validation.csv auditing every rule in the KB."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_path = DATA_DIR / "knowledge_validation.csv"

    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "crop_id",
            "disease_id",
            "required_symptoms_count",
            "required_symptoms",
            "has_treatments",
            "treatment_count",
            "has_prevention",
            "prevention_count",
            "status",
        ])
        for row in rules:
            req = row["required"]
            t_count = row["treatments"]
            p_count = row["preventions"]
            status = "PASS" if (len(req) > 0 and t_count > 0 and p_count > 0) else "WARN"
            writer.writerow([
                row["crop"],
                row["disease"],
                len(req),
                ";".join(req),
                "yes" if t_count > 0 else "no",
                t_count,
                "yes" if p_count > 0 else "no",
                p_count,
                status,
            ])

    return out_path


def generate_test_cases(rules: list[dict]) -> Path:
    """Write tests/test_cases.csv with positive, partial, and negative/contradiction cases."""
    TESTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = TESTS_DIR / "test_cases.csv"

    case_num = 1
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "case_id",
            "case_type",
            "crop_id",
            "confirmed_symptoms",
            "absent_symptoms",
            "uncertain_symptoms",
            "expected_status",
            "expected_disease",
        ])

        for row in rules:
            crop = row["crop"]
            disease = row["disease"]
            req = row["required"]

            # 1. Positive exact match
            writer.writerow([
                f"TC{case_num:03d}",
                "positive_exact",
                crop,
                ";".join(req),
                "",
                "",
                "possible_diseases_found",
                disease,
            ])
            case_num += 1

            # 2. Partial / insufficient evidence (only first symptom if >1)
            if len(req) > 1:
                writer.writerow([
                    f"TC{case_num:03d}",
                    "partial_insufficient",
                    crop,
                    req[0],
                    "",
                    "",
                    "insufficient_evidence",
                    "",
                ])
                case_num += 1

        # 3. Contradictory evidence test
        if rules:
            sample = rules[0]
            sym = sample["required"][0]
            writer.writerow([
                f"TC{case_num:03d}",
                "contradictory_evidence",
                sample["crop"],
                sym,
                sym,
                "",
                "error_400",
                "",
            ])
            case_num += 1

        # 4. Unknown crop test
        writer.writerow([
            f"TC{case_num:03d}",
            "unknown_crop",
            "banana",
            "yellow_leaves",
            "",
            "",
            "error_400",
            "",
        ])

    return out_path


def main() -> None:
    rules = fetch_kb_rules()
    val_path = generate_knowledge_validation(rules)
    tc_path = generate_test_cases(rules)
    print(f"Found {len(rules)} diagnosis rules in Prolog KB.")
    print(f"Generated Task 05: {val_path}")
    print(f"Generated Task 06: {tc_path}")


if __name__ == "__main__":
    main()
