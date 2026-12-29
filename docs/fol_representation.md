# AgroLogic AI - First-Order Logic Representation

## 1. Introduction

AgroLogic AI is a rule-based agricultural advisory system
developed using First-Order Logic and SWI-Prolog.

The system represents crop types, diseases, observed symptoms,
treatments and prevention methods using structured knowledge.

## 2. Domain

The domain contains individual crop cases, crop types,
diseases and observable symptoms.

Supported crops:

- Rice
- Tomato
- Chilli
- Potato

The knowledge base contains 12 crop-disease associations.

## 3. Predicate Definitions

| Predicate | Description |
|---|---|
| crop_type(X,C) | Case X belongs to crop type C |
| observed(X,S) | Symptom S is reported for case X |
| possible_disease(X,D) | Disease D is supported by an advisory rule for case X |
| disease(C,D) | Disease D is associated with crop C |
| symptom(D,S) | Symptom S is associated with disease D |
| treatment(D,T) | Management recommendation T is associated with disease D |
| prevention(D,P) | Prevention recommendation P is associated with disease D |

## 4. Logical Components

- Universal quantification
- Constants
- Variables
- Predicates
- Logical conjunction
- Logical implication

## 5. General Diagnosis Rule

For every crop case X:

crop_type(X,C) AND observed(X,S1) AND observed(X,S2)
IMPLIES possible_disease(X,D)

Here C, S1, S2 and D are instantiated with the constants
of a particular disease rule.

## 6. Example - Rice Blast

For every crop case X, if the crop is rice and the
reported symptoms include spindle-shaped lesions and
grey lesion centres, then Rice Blast is a possible disease.

FOL:

forall X (
    crop_type(X,rice)
    AND observed(X,spindle_shaped_lesions)
    AND observed(X,grey_lesion_centres)
    IMPLIES possible_disease(X,rice_blast)
)

## 7. Prolog Implementation

The formal model is implemented in:

logic/fol_model.pl

The FOL formulas are generated dynamically from the
existing Prolog diagnosis rules.

This avoids maintaining separate duplicate rule definitions.

## 8. Validation

- FOL formula generation: 12/12 disease rules
- Existing automated regression tests: 44/44 passed

## 9. Limitations

The logical conclusions represent possible diseases,
not confirmed biological diagnoses.

Symptom coverage is not a statistical probability.

Agricultural source verification and professional
validation are required before real-world deployment.

## 10. Next Stage

The generated FOL formulas will be converted into
Conjunctive Normal Form for resolution-based reasoning.

## 11. Complete Generated FOL Rule Base


Disease: rice_blast
forall(x,implies(and(crop_type(x,rice),and(observed(x,spindle_shaped_lesions),observed(x,grey_lesion_centres))),possible_disease(x,rice_blast)))

Disease: rice_bacterial_leaf_blight
forall(x,implies(and(crop_type(x,rice),and(observed(x,water_soaked_leaf_margins),observed(x,yellow_leaf_streaks))),possible_disease(x,rice_bacterial_leaf_blight)))

Disease: rice_brown_spot
forall(x,implies(and(crop_type(x,rice),and(observed(x,circular_brown_spots),observed(x,dark_lesion_margins))),possible_disease(x,rice_brown_spot)))

Disease: tomato_early_blight
forall(x,implies(and(crop_type(x,tomato),and(observed(x,concentric_ring_spots),observed(x,dark_leaf_spots))),possible_disease(x,tomato_early_blight)))

Disease: tomato_late_blight
forall(x,implies(and(crop_type(x,tomato),and(observed(x,water_soaked_leaf_spots),observed(x,white_leaf_underside_growth))),possible_disease(x,tomato_late_blight)))

Disease: tomato_bacterial_wilt
forall(x,implies(and(crop_type(x,tomato),and(observed(x,sudden_wilting),observed(x,bacterial_ooze))),possible_disease(x,tomato_bacterial_wilt)))

Disease: chilli_anthracnose
forall(x,implies(and(crop_type(x,chilli),and(observed(x,sunken_fruit_lesions),observed(x,circular_fruit_spots))),possible_disease(x,chilli_anthracnose)))

Disease: chilli_leaf_curl
forall(x,implies(and(crop_type(x,chilli),and(observed(x,leaf_curling),observed(x,stunted_growth))),possible_disease(x,chilli_leaf_curl)))

Disease: chilli_powdery_mildew
forall(x,implies(and(crop_type(x,chilli),and(observed(x,white_powdery_growth),observed(x,yellow_leaf_patches))),possible_disease(x,chilli_powdery_mildew)))

Disease: potato_early_blight
forall(x,implies(and(crop_type(x,potato),and(observed(x,concentric_ring_spots),observed(x,older_leaf_damage))),possible_disease(x,potato_early_blight)))

Disease: potato_late_blight
forall(x,implies(and(crop_type(x,potato),and(observed(x,water_soaked_leaf_spots),observed(x,white_leaf_underside_growth))),possible_disease(x,potato_late_blight)))

Disease: potato_common_scab
forall(x,implies(and(crop_type(x,potato),and(observed(x,corky_tuber_lesions),observed(x,rough_tuber_surface))),possible_disease(x,potato_common_scab)))
