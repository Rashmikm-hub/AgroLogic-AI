% AgroLogic AI - Advisory Engine Tests

:- use_module('../knowledge_base/diseases.pl').
:- use_module('../engine/inference.pl').
:- use_module('../engine/recommendation.pl').
:- use_module('../engine/explanation.pl').
:- use_module(library(plunit)).

% ==========================================================
% RECOMMENDATION ENGINE - 4 TESTS
% ==========================================================

:- begin_tests(recommendation).

test(treatment_retrieval) :-
    once(get_treatments(rice_blast, T)),
    length(T, 2).

test(prevention_retrieval) :-
    once(get_preventions(rice_blast, P)),
    length(P, 2).

test(all_diseases_have_recommendations) :-
    forall(
        disease(_, D),
        (
            recommend(D, T, P),
            length(T, 2),
            length(P, 2)
        )
    ).

test(invalid_disease, [fail]) :-
    recommend(unknown_disease, _, _).

:- end_tests(recommendation).

% ==========================================================
% EXPLANATION ENGINE - 4 TESTS
% ==========================================================

:- begin_tests(explanation).

test(valid_explanation) :-
    once(explain_diagnosis(rice,
        [spindle_shaped_lesions, grey_lesion_centres],
        rice_blast, E)),
    get_dict(rule_satisfied, E, true),
    get_dict(symptom_coverage, E, 50),
    get_dict(status, E, possible_disease).

test(all_rules_explainable) :-
    forall(
        diagnosis_rule(C, D, Required),
        (
            explain_diagnosis(C, Required, D, E),
            get_dict(rule_satisfied, E, true)
        )
    ).

test(unreported_symptoms) :-
    once(explain_diagnosis(rice,
        [spindle_shaped_lesions, grey_lesion_centres],
        rice_blast, E)),
    get_dict(unreported_symptoms, E, Missing),
    length(Missing, 2),
    memberchk(neck_rot, Missing),
    memberchk(brown_lesion_margins, Missing).

test(unsupported_explanation, [fail]) :-
    explain_diagnosis(rice, [neck_rot], rice_blast, _).

:- end_tests(explanation).
