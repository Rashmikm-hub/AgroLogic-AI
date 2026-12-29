# AgroLogic AI - Multiple Disease Comparison Engine

## 1. Overview

The Multiple Disease Comparison Engine enables
structured comparison of possible crop diseases
using the existing Prolog knowledge base.

Disease profiles and comparison matrices are
generated dynamically from stored knowledge.

## 2. Core Capabilities

- Disease profile generation.
- Comparison of multiple diseases within a crop.
- Dynamic symptom association matrices.
- Common symptom discovery.
- Distinguishing symptom discovery.
- Evidence-based rule status.
- Treatment and prevention comparison.
- Symptom coverage calculation.

## 3. Evidence Representation

The comparison engine distinguishes between:

- Confirmed symptoms.
- Explicitly absent symptoms.
- Uncertain symptoms.
- Unreported symptoms.

Uncertain and unreported symptoms are not
automatically treated as absent.

## 4. Rule Status

Each disease profile contains one of the
following rule statuses:

- rule_supported
- rule_excluded
- more_evidence_required

These statuses describe the behavior of the
implemented diagnosis rules, not definitive
agricultural diagnoses.

## 5. Symptom Comparison

Common symptoms are calculated from the
intersection of disease symptom sets.

Distinguishing symptoms are calculated by
subtracting common symptoms from the union
of all selected disease symptom sets.

A symptom not listed for a disease is not
necessarily biologically absent.

## 6. Demonstration

Selected crop: Tomato

Compared diseases:

- Tomato Early Blight
- Tomato Late Blight

Confirmed symptoms:

- concentric_ring_spots
- dark_leaf_spots

Results:

Early Blight:
- Symptom coverage: 50 percent
- Rule status: rule_supported

Late Blight:
- Symptom coverage: 0 percent
- Rule status: more_evidence_required

Common symptom identifiers: 0
Distinguishing symptom identifiers: 8

Symptom coverage is not disease probability.

## 7. Knowledge Integration

The engine reuses existing modules:

- Crop knowledge base
- Disease knowledge base
- Symptom knowledge base
- Prolog inference engine
- Recommendation engine
- Intelligent follow-up engine

No separate hardcoded disease comparison
dataset is required.

## 8. Input Validation

The engine rejects:

- Unknown crops.
- Unknown diseases.
- Comparisons with fewer than two unique diseases.
- Cross-crop disease profile comparisons.
- Contradictory observations.

Duplicate disease identifiers are normalized.

The separate symptom association predicate
supports cross-crop symptom comparisons.

## 9. Automated Validation

- Disease profile tests: 6
- Rule status tests: 3
- Multiple disease comparison tests: 7
- Evidence handling tests: 3
- Invalid input protection tests: 5

Total: 24/24 tests passed.

## 10. Implementation Files

- engine/disease_comparison.pl
- tests/test_disease_comparison.pl
- tests/run_tests.pl

## 11. Academic Significance

The comparison engine demonstrates symbolic
knowledge retrieval, set-based reasoning,
rule evaluation and structured evidence
representation.

It extends the existing expert system with
transparent disease comparison functionality.

## 12. Limitations

The comparison depends on the completeness
and accuracy of the existing knowledge base.

Distinguishing symptoms are based on stored
associations, not clinically validated
diagnostic specificity.

Symptom coverage does not represent statistical
confidence or disease probability.

Agricultural expert validation and graphical
user interface integration remain pending.
