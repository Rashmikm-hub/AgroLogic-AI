# AgroLogic AI - Intelligent Follow-up Engine

## 1. Overview

The Intelligent Follow-up Engine extends the
Prolog expert system with dynamic evidence-based
question generation.

It selects relevant questions using existing
diagnosis rules and user-provided observations.

## 2. Evidence Representation

Three evidence states are supported:

- Yes: Confirmed symptom.
- No: Explicitly absent symptom.
- Unsure: Uncertain symptom.

Uncertain evidence is not treated as negative
evidence.

## 3. Reasoning Process

1. Validate the selected crop and observations.
2. Identify candidate diseases using diagnosis rules.
3. Exclude rules contradicted by negative evidence.
4. Identify missing required symptoms.
5. Generate relevant follow-up questions.
6. Prioritize questions using confirmed rule evidence.
7. Update the assessment when new evidence is supplied.

## 4. Question Prioritization

Questions are ranked according to:

- Maximum confirmed evidence in relevant rules.
- Number of candidate diseases affected.
- Deterministic symptom identifier ordering.

This is a rule-based heuristic rather than
a machine learning or probability-based model.

## 5. Assessment States

- possible_disease
- more_evidence_required
- insufficient_evidence
- no_supported_rule

A satisfied diagnosis rule indicates a possible
disease rather than a confirmed agricultural diagnosis.

## 6. Example

Selected crop: Rice

Confirmed symptom:

    spindle_shaped_lesions

Generated follow-up question:

    Do you observe the following symptom:
    grey lesion centres?

If both required symptoms are confirmed,
the Rice Blast diagnosis rule is satisfied.

If grey lesion centres are explicitly absent,
that rule is excluded.

If the farmer is unsure, the disease remains
a candidate unless other evidence excludes it.

## 7. Input Validation

The engine rejects:

- Unknown crops.
- Unknown symptoms.
- Symptoms unrelated to the selected crop.
- Contradictory evidence.
- Non-ground observations.

## 8. Automated Validation

- Candidate disease tests: 4
- Question generation tests: 6
- Evidence assessment tests: 5
- Invalid input protection tests: 5

Total: 20/20 tests passed.

## 9. Implementation Files

- engine/follow_up.pl
- tests/test_follow_up.pl
- tests/run_tests.pl

## 10. Academic Significance

The engine demonstrates symbolic reasoning,
explicit evidence representation, rule-based
candidate selection and interactive knowledge
acquisition.

It extends the existing expert system without
replacing the core Prolog inference engine.

## 11. Limitations

Question prioritization uses a deterministic
heuristic rather than statistical information gain.

The current implementation provides English
question text. Sinhala localization and graphical
interaction are planned for later development.

Agricultural accuracy requires domain expert
validation before real-world deployment.
