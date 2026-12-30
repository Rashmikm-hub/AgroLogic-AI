# Conjunctive Normal Form (CNF) and Resolution Reasoning

**Module:** CCS2582 – Knowledge Representation  
**Group:** 02 — AgroLogic AI

## 1. Overview

This document explains how the First-Order Logic (FOL) disease diagnosis rules defined in `logic/fol_model.pl` are converted into **Conjunctive Normal Form (CNF)** clauses (`logic/cnf_converter.pl`) and used in a **resolution-by-refutation** demonstration engine (`logic/resolution.pl`).

The resolution engine is an academic demonstration module and does **not** replace the main backward-chaining inference engine in `engine/inference.pl`.

## 2. FOL to CNF Conversion Pipeline

The converter in `logic/cnf_converter.pl` transforms each symbolic rule through four steps:

1. **Implication Elimination:** Replace $A \rightarrow B$ with $\neg A \lor B$.
2. **Move Negations Inward (NNF):** Apply De Morgan's laws and double-negation elimination so negations apply only to atomic predicates (`neg(Atom)`).
3. **Drop Universal Quantifiers:** Remove `forall(x, ...)` because variables are implicitly universally quantified. *(Skolemization is not required because the 12 current rules contain no existential quantifiers.)*
4. **Flatten to Clause List:** Express each rule as a disjunction of `pos(Atom)` and `neg(Atom)` literals.

### Example: Rice Blast

- **FOL Rule:**  
  `∀x [(crop_type(x, rice) ∧ observed(x, spindle_shaped_lesions) ∧ observed(x, grey_lesion_centres)) → possible_disease(x, rice_blast)]`
- **CNF Clause:**  
  `¬crop_type(x, rice) ∨ ¬observed(x, spindle_shaped_lesions) ∨ ¬observed(x, grey_lesion_centres) ∨ possible_disease(x, rice_blast)`

## 3. Resolution by Refutation

To prove `possible_disease(plant1, rice_blast)` from observed facts:

1. Instantiate the rule clause with `x = plant1`.
2. Add the **negated goal**: `[neg(possible_disease(plant1, rice_blast))]`.
3. Repeatedly resolve complementary literal pairs (`pos(A)` and `neg(A)`).
4. If the **empty clause `[]`** is derived, the goal is logically proved.

If the proof fails, it means the provided facts and rules are insufficient to derive the conclusion—not that the disease is biologically absent.

## 4. Running & Testing

```bash
# Display all 12 CNF clauses
swipl -q -s logic/cnf_converter.pl -g "show_cnf_clauses,halt."

# Run Rice Blast resolution proof demonstration
swipl -q -s logic/resolution.pl -g "show_resolution_proof(plant1, rice_blast, [crop_type(plant1, rice), observed(plant1, spindle_shaped_lesions), observed(plant1, grey_lesion_centres)]),halt."

# Run automated tests
swipl -q -s tests/test_cnf.pl -g "run_tests,halt."
swipl -q -s tests/test_resolution.pl -g "run_tests,halt."
