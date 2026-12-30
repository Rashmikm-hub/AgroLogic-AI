"""
AgroLogic AI - Diagnosis Service Layer
CCS2582 Knowledge Representation - Group 02

Wraps existing Prolog knowledge base / inference / explanation / recommendation /
follow-up / disease comparison engines via backend.prolog_bridge.
"""

from __future__ import annotations

from typing import Any

from backend.prolog_bridge import (
    PrologBridgeError,
    run_prolog_json,
    validate_identifier,
    validate_identifier_list,
)

KB_FILES = [
    "knowledge_base/crops.pl",
    "knowledge_base/diseases.pl",
    "knowledge_base/symptoms.pl",
    "knowledge_base/treatments.pl",
    "knowledge_base/prevention.pl",
    "rules/rice_rules.pl",
    "rules/tomato_rules.pl",
    "rules/chilli_rules.pl",
    "rules/potato_rules.pl",
    "engine/working_memory.pl",
    "engine/inference.pl",
    "engine/recommendation.pl",
    "engine/explanation.pl",
    "engine/follow_up.pl",
    "engine/disease_comparison.pl",
]


def _prolog_list(items: list[str]) -> str:
    return "[" + ",".join(items) + "]"


def _check_contradictions(
    confirmed: list[str], absent: list[str], uncertain: list[str]
) -> None:
    c_set, a_set, u_set = set(confirmed), set(absent), set(uncertain)
    overlap_ca = c_set & a_set
    overlap_cu = c_set & u_set
    overlap_au = a_set & u_set
    if overlap_ca:
        raise PrologBridgeError(
            f"Contradictory evidence (confirmed & absent): {sorted(overlap_ca)}"
        )
    if overlap_cu:
        raise PrologBridgeError(
            f"Contradictory evidence (confirmed & uncertain): {sorted(overlap_cu)}"
        )
    if overlap_au:
        raise PrologBridgeError(
            f"Contradictory evidence (absent & uncertain): {sorted(overlap_au)}"
        )


def get_crops() -> list[dict[str, str]]:
    """Retrieve all available crops from the Prolog knowledge base."""
    goal = (
        "use_module(library(http/json)), "
        "findall(_{id:C, name:C}, crop(C), Crops), "
        "json_write_dict(current_output, Crops)"
    )
    return run_prolog_json(goal, files=["knowledge_base/crops.pl"])


def get_crop_symptoms(crop_id: str) -> list[dict[str, str]]:
    """Retrieve all symptoms associated with a given crop."""
    crop = validate_identifier(crop_id, "crop_id")
    valid_crops = {c["id"] for c in get_crops()}
    if crop not in valid_crops:
        raise PrologBridgeError(f"Unknown crop_id: {crop}")

    goal = (
        "use_module(library(http/json)), "
        f"findall(S, (disease({crop}, D), diagnosis_rule({crop}, D, Req), member(S, Req)), Raw), "
        "sort(Raw, Unique), "
        "findall(_{id:S, name:S}, member(S, Unique), Out), "
        "json_write_dict(current_output, Out)"
    )
    return run_prolog_json(goal, files=KB_FILES)


def get_disease_profile(disease_id: str) -> dict[str, Any]:
    """Retrieve full disease profile (symptoms, treatments, prevention)."""
    disease = validate_identifier(disease_id, "disease_id")
    goal = (
        "use_module(library(http/json)), "
        f"(   disease(Crop, {disease}) "
        f"->  findall(S, (diagnosis_rule(Crop, {disease}, Req), member(S, Req)), Syms), "
        "    sort(Syms, UniqueSyms), "
        f"    findall(T, treatment({disease}, T), Treats), "
        f"    findall(P, prevention({disease}, P), Prevs), "
        f"    json_write_dict(current_output, _{{id:'{disease}', crop:Crop, name:'{disease}', "
        "        symptoms:UniqueSyms, treatments:Treats, prevention:Prevs}) "
        ";   json_write_dict(current_output, _{error:not_found}) "
        ")"
    )
    result = run_prolog_json(goal, files=KB_FILES)
    if result.get("error") == "not_found":
        raise PrologBridgeError(f"Unknown disease_id: {disease}")
    return result


def diagnose(
    crop_id: str,
    confirmed_symptoms: list[str] | None = None,
    absent_symptoms: list[str] | None = None,
    uncertain_symptoms: list[str] | None = None,
    language: str = "en",
) -> dict[str, Any]:
    """Run Prolog diagnosis for a crop and symptom evidence (exact + partial matches)."""
    crop = validate_identifier(crop_id, "crop_id")
    confirmed = validate_identifier_list(confirmed_symptoms, "confirmed_symptom")
    absent = validate_identifier_list(absent_symptoms, "absent_symptom")
    uncertain = validate_identifier_list(uncertain_symptoms, "uncertain_symptom")
    _check_contradictions(confirmed, absent, uncertain)

    if language not in ("en", "si"):
        raise PrologBridgeError(f"Invalid language: {language!r}. Use 'en' or 'si'.")

    valid_crops = {c["id"] for c in get_crops()}
    if crop not in valid_crops:
        raise PrologBridgeError(f"Unknown crop_id: {crop}")

    c_list = _prolog_list(confirmed)
    a_list = _prolog_list(absent)
    u_list = _prolog_list(uncertain)

    goal = (
        "use_module(library(http/json)), "
        # 1. Exact rule matches (all required symptoms confirmed)
        f"findall(_{{"
        "disease:D, "
        "name:D, "
        "required:Req, "
        "matched:Matched, "
        "missing:[], "
        "coverage:100"
        f"}}, ("
        f"  diagnosis_rule({crop}, D, Req), "
        f"  disease({crop}, D), "
        f"  subset(Req, {c_list}), "
        f"  findall(S, (member(S, Req), memberchk(S, {c_list})), Matched)"
        "), Matches), "
        # 2. Partial matches (at least 1 symptom matched, but not all)
        f"findall(_{{"
        "disease:D, "
        "name:D, "
        "required:Req, "
        "matched:Matched, "
        "missing:Missing, "
        "coverage:Cov"
        f"}}, ("
        f"  diagnosis_rule({crop}, D, Req), "
        f"  disease({crop}, D), "
        f"  findall(S, (member(S, Req), memberchk(S, {c_list})), Matched), "
        "  Matched \\= [], "
        f"  findall(M, (member(M, Req), \\+ memberchk(M, {c_list})), Missing), "
        "  Missing \\= [], "
        "  length(Req, TotalCount), "
        "  length(Matched, MatchedCount), "
        "  (TotalCount > 0 -> Cov is round((MatchedCount / TotalCount) * 100) ; Cov is 0)"
        "), Partials), "
        "(Matches = [] -> Status = insufficient_evidence ; Status = possible_diseases_found), "
        f"json_write_dict(current_output, _{{"
        f"crop:{crop}, "
        f"language:'{language}', "
        "status:Status, "
        f"confirmed_symptoms:{c_list}, "
        f"absent_symptoms:{a_list}, "
        f"uncertain_symptoms:{u_list}, "
        "possible_diseases:Matches, "
        "partial_matches:Partials"
        "})"
    )
    return run_prolog_json(goal, files=KB_FILES)
