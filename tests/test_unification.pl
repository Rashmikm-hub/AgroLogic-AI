% AgroLogic AI - Automated Tests for Unification Module
% CCS2582 Knowledge Representation - Group 02

:- begin_tests(unification_module).

:- use_module('../logic/unification.pl').

test(variable_to_constant) :-
    safe_unify(crop_type(X, rice), crop_type(plant1, rice), Result),
    assertion(Result == unified),
    assertion(X == plant1).

test(variable_to_variable) :-
    safe_unify(observed(X, spindle_shaped_lesions), observed(Y, spindle_shaped_lesions), Result),
    assertion(Result == unified),
    assertion(X == Y).

test(compound_term_multiple_variables) :-
    safe_unify(
        rule(crop_type(P, C), observed(P, S)),
        rule(crop_type(plant1, rice), observed(plant1, grey_lesion_centres)),
        Result
    ),
    assertion(Result == unified),
    assertion(P == plant1),
    assertion(C == rice),
    assertion(S == grey_lesion_centres).

test(failed_unification_mismatching_constants) :-
    safe_unify(crop_type(_, rice), crop_type(plant1, tomato), Result),
    assertion(Result == failed).

test(occurs_check_prevents_infinite_term) :-
    safe_unify(Z, symptom(Z), Result),
    assertion(Result == failed).

:- end_tests(unification_module).
