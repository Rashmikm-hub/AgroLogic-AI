% AgroLogic AI - Unification Demonstration Module
% CCS2582 Knowledge Representation - Group 02
%
% Demonstrates how logical unification works in Prolog, including:
% - Variable-to-constant unification
% - Variable-to-variable unification
% - Compound term unification
% - Multiple variable substitutions
% - Failed unification
% - Occurs-check handling

:- module(unification, [
    safe_unify/3,
    demonstrate_unification/3,
    run_unification_demos/0
]).

% ---------------------------------------------------------
% Unify two terms with occurs-check enabled
% Returns Result = unified | failed
% ---------------------------------------------------------
safe_unify(Term1, Term2, unified) :-
    unify_with_occurs_check(Term1, Term2), !.
safe_unify(_, _, failed).

% ---------------------------------------------------------
% Demonstrate unification with readable output
% ---------------------------------------------------------
demonstrate_unification(Label, Term1, Term2) :-
    format('~n--- ~w ---~n', [Label]),
    format('Term 1: ~q~n', [Term1]),
    format('Term 2: ~q~n', [Term2]),
    copy_term(Term1-Term2, T1-T2),
    (   unify_with_occurs_check(T1, T2)
    ->  format('Status: SUCCESS~n'),
        format('Unified Term: ~q~n', [T1])
    ;   format('Status: FAILED (terms cannot be unified)~n')
    ).

% ---------------------------------------------------------
% Run all required unification demonstrations
% ---------------------------------------------------------
run_unification_demos :-
    format('~n============================================~n'),
    format('   AGROLOGIC AI - UNIFICATION DEMOS~n'),
    format('============================================~n'),
    demonstrate_unification(
        '1. Variable-to-Constant',
        crop_type(X, rice),
        crop_type(plant1, rice)
    ),
    demonstrate_unification(
        '2. Variable-to-Variable',
        observed(X, spindle_shaped_lesions),
        observed(Y, spindle_shaped_lesions)
    ),
    demonstrate_unification(
        '3. Compound Term with Multiple Variables',
        rule(crop_type(P, C), observed(P, S)),
        rule(crop_type(plant1, rice), observed(plant1, grey_lesion_centres))
    ),
    demonstrate_unification(
        '4. Failed Unification (Mismatching Constants)',
        crop_type(P2, rice),
        crop_type(plant1, tomato)
    ),
    demonstrate_unification(
        '5. Occurs-Check Failure (Infinite Structure Prevention)',
        Z,
        symptom(Z)
    ),
    format('~n============================================~n').
