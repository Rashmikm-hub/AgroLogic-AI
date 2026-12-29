# AgroLogic AI - Intelligent Farmer Action Plan Generator

## 1. Overview

The Intelligent Farmer Action Plan Generator converts
rule-supported disease assessments into structured,
bilingual agricultural advisory plans.

It helps farmers understand appropriate management,
prevention and symptom monitoring activities.

## 2. Core Features

- Evidence-based action plan generation.
- Integration with the Prolog follow-up engine.
- Disease-specific management recommendations.
- Disease prevention recommendations.
- Dynamic symptom monitoring checklists.
- Multiple disease action plans.
- Sinhala and English language support.
- Insufficient evidence protection.
- Offline knowledge retrieval.

## 3. System Inputs

The action plan generator accepts:

- Selected crop identifier.
- Confirmed symptoms.
- Explicitly absent symptoms.
- Uncertain symptoms.
- Preferred language.

## 4. Reasoning Process

1. Validate crop and symptom identifiers.
2. Validate evidence consistency.
3. Execute the Prolog assessment engine.
4. Identify rule-supported possible diseases.
5. Retrieve management recommendations.
6. Retrieve prevention recommendations.
7. Generate symptom monitoring checklists.
8. Localize the resulting action plan.

## 5. Evidence Representation

Four symptom monitoring states are supported:

- Confirmed
- Absent
- Unsure
- Unreported

Unreported and uncertain symptoms are not
automatically considered absent.

## 6. Knowledge Integration

The action plan generator integrates:

- Prolog disease inference.
- Intelligent follow-up reasoning.
- Agricultural knowledge base.
- Exported agricultural knowledge.
- Bilingual localization dictionaries.

Recommendations are retrieved from the existing
knowledge base instead of inventing new treatments.

## 7. Disease Coverage

Supported crops:

- Rice
- Tomato
- Chilli
- Potato

Supported diseases: 12

Unique symptom identifiers: 42

## 8. Example

Crop: Rice

Confirmed symptoms:

- spindle_shaped_lesions
- grey_lesion_centres

Rule-supported possible disease:

- Rice Blast

Management recommendations:

- Avoid excessive nitrogen fertilizer.
- Consult an agricultural officer about approved
  disease control.

Prevention recommendations:

- Grow locally recommended resistant rice varieties.
- Use certified disease-free seed paddy.

Monitoring checklist:

- Spindle shaped lesions
- Grey lesion centres
- Brown lesion margins
- Neck rot

## 9. Evidence Protection

Disease-specific action plans are generated only
when the relevant diagnosis rules are satisfied.

The system rejects invalid identifiers,
contradictory evidence and cross-crop observations.

Insufficient evidence does not establish that
a crop is disease-free.

## 10. Automated Validation

Total automated tests: 30

Passed: 30
Failed: 0

Validation includes:

- All 12 disease rules.
- English and Sinhala coverage.
- Management and prevention retrieval.
- Monitoring state representation.
- Multiple disease handling.
- Insufficient evidence protection.
- Input validation.
- Educational safeguards.

## 11. Academic Significance

This feature demonstrates the practical application
of knowledge representation and symbolic reasoning
to agricultural decision support.

It converts logical inference results into
structured and explainable recommendations.

## 12. Implementation Files

- action_plan/__init__.py
- action_plan/plan_engine.py
- tests/test_action_plan.py
- docs/action_plan.md

## 13. Limitations

The generated plans provide educational guidance.
They are not confirmed agricultural diagnoses.

The system does not prescribe pesticide dosages,
application schedules or unverified treatments.

Agricultural expert validation is required before
real-world deployment.

Graphical user interface integration remains pending.
