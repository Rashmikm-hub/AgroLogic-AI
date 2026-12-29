# AgroLogic AI - Bilingual Localization Engine

## 1. Overview

The Bilingual Localization Engine provides English
and Sinhala language support for AgroLogic AI.

It improves accessibility for Sri Lankan farmers
while preserving the original symbolic knowledge
representation and Prolog inference rules.

## 2. Supported Languages

- English (en)
- Sinhala (si)

Both languages are supported through local UTF-8
JSON translation dictionaries.

## 3. System Architecture

Prolog Knowledge Base
        |
Prolog Inference and Reasoning Engines
        |
Structured Data and Internal Identifiers
        |
Python Language Manager
        |
English or Sinhala Presentation

The localization layer is separated from the
underlying symbolic reasoning system.

## 4. Translation Coverage

Each language contains:

| Category | Entries |
|----------|---------|
| Crops | 4 |
| Diseases | 12 |
| Symptoms | 42 |
| Treatments | 23 |
| Prevention | 24 |
| Pathogen types | 4 |
| UI labels | 44 |
| Status messages | 6 |
| Dynamic templates | 8 |
| Total | 167 |

Total bilingual translation entries: 334.

## 5. Language Manager

The LanguageManager class provides:

- Runtime language switching.
- Translation lookup.
- English fallback.
- Original key fallback.
- Missing translation tracking.
- Explicit language override.
- Translation list processing.
- Dynamic message formatting.
- Disease profile localization.
- Follow-up question localization.
- Bilingual reasoning explanations.
- Translation coverage reports.

## 6. Identifier Preservation

Internal identifiers remain unchanged during
localization.

Examples:

- rice
- rice_blast
- spindle_shaped_lesions
- grey_lesion_centres

Translated presentation labels are added
without replacing the original identifiers.

This preserves compatibility with Prolog rules,
knowledge graph data and structured results.

## 7. Fallback Mechanism

The translation lookup follows this order:

1. Requested language translation.
2. English translation.
3. Original translation key.

Missing translation requests are recorded
for future maintenance.

## 8. Dynamic Question Localization

Follow-up questions are generated using
localized templates and symptom labels.

The answer identifiers remain unchanged:

- yes
- no
- unsure

Localized answer labels are provided separately.

## 9. Reasoning Localization

Supported explanation components include:

- Selected crop.
- Possible disease.
- Matched symptoms.
- Satisfied diagnosis rules.
- Symptom coverage.
- Educational disclaimer.

The language manager formats existing reasoning
results rather than performing new inference.

Symptom coverage is not disease probability.

## 10. Offline Operation

The localization engine operates locally.

It does not require:

- Internet connectivity.
- External translation APIs.
- Cloud translation services.
- Additional Python packages.

## 11. Automated Testing

Language management: 6 tests.
Translation coverage: 6 tests.
Translation and fallback: 6 tests.
Dynamic localization: 6 tests.

Total localization tests: 24.

Observed results:

- Passed: 24
- Failed: 0
- Execution time: 0.141 seconds

Existing Prolog regression tests:

- Passed: 88
- Failed: 0

Translation validation:

- Matching translation entries: 167
- Total bilingual entries: 334
- Missing translation keys: 0
- Empty translations: 0
- Template placeholder mismatches: 0

## 12. Implementation Files

- localization/__init__.py
- localization/language_manager.py
- localization/translations/en.json
- localization/translations/si.json
- tests/test_localization.py

## 13. Running the Tests

Python localization tests:

python -m unittest discover -s tests -p test_localization.py -v

Prolog regression tests:

swipl -q -s tests/run_tests.pl -g "run_all_tests,halt."

## 14. Academic Significance

The localization architecture demonstrates
separation of knowledge representation,
inference and presentation.

Language-independent symbolic identifiers
allow the same expert system to support
multiple human languages.

## 15. Limitations

Sinhala agricultural terminology requires
domain expert verification.

Automated translation coverage tests do not
establish linguistic or agricultural accuracy.

The current demonstration uses structured
sample reasoning data.

Live Prolog-to-UI integration, graphical
font rendering and end-to-end application
testing remain pending.

Translation dictionaries must be maintained
when the knowledge base is updated.
