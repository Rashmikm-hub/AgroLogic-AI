# Unification Demonstration Module

**Module:** CCS2582 – Knowledge Representation  
**Group:** 02 — AgroLogic AI

## 1. Overview

Unification is the process of finding a substitution that makes two logical expressions identical. In Prolog, unification drives both rule matching and backward-chaining inference.

`logic/unification.pl` provides an academic demonstration of unification using SWI-Prolog's `unify_with_occurs_check/2` predicate to safely handle recursive/infinite terms.

## 2. Demonstrated Cases

| Case | Term 1 | Term 2 | Result |
|------|--------|--------|--------|
| Variable-to-Constant | `crop_type(X, rice)` | `crop_type(plant1, rice)` | **SUCCESS** (`X = plant1`) |
| Variable-to-Variable | `observed(X, spindle_shaped_lesions)` | `observed(Y, spindle_shaped_lesions)` | **SUCCESS** (`X = Y`) |
| Compound Term (Multiple Vars) | `rule(crop_type(P, C), observed(P, S))` | `rule(crop_type(plant1, rice), observed(plant1, grey_lesion_centres))` | **SUCCESS** (`P = plant1`, `C = rice`, `S = grey_lesion_centres`) |
| Mismatching Constants | `crop_type(P2, rice)` | `crop_type(plant1, tomato)` | **FAILED** |
| Occurs-Check | `Z` | `symptom(Z)` | **FAILED** (prevents infinite structure) |

## 3. Running & Testing

```bash
# Run all unification demonstrations
swipl -q -s logic/unification.pl -g "run_unification_demos,halt."

# Run automated tests
swipl -q -s tests/test_unification.pl -g "run_tests,halt."
