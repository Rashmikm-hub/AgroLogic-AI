% AgroLogic AI - Automated Tests for Resolution Engine
% CCS2582 Knowledge Representation - Group 02

:- begin_tests(resolution_engine).

:- use_module('../logic/resolution.pl').

test(prove_rice_blast_success) :-
    Facts = [
        crop_type(plant1, rice),
        observed(plant1, spindle_shaped_lesions),
        observed(plant1, grey_lesion_centres)
    ],
    prove_disease_by_resolution(plant1, rice_blast, Facts, Steps),
    length(Steps, 4),
    last(Steps, step(_, _, [])).

test(insufficient_evidence_fails, [fail]) :-
    Facts = [
        crop_type(plant1, rice),
        observed(plant1, spindle_shaped_lesions)
    ],
    prove_disease_by_resolution(plant1, rice_blast, Facts, _).

test(incorrect_crop_rejected, [fail]) :-
    Facts = [
        crop_type(plant1, tomato),
        observed(plant1, spindle_shaped_lesions),
        observed(plant1, grey_lesion_centres)
    ],
    prove_disease_by_resolution(plant1, rice_blast, Facts, _).

test(complementary_literals) :-
    complementary(pos(a), neg(a)),
    complementary(neg(a), pos(a)),
    \+ complementary(pos(a), pos(a)).

test(empty_clause_derivation) :-
    resolve_pair([pos(p)], [neg(p)], Resolvent),
    assertion(Resolvent == []).

test(invalid_input_fails, [fail]) :-
    prove_disease_by_resolution(123, rice_blast, [], _).

:- end_tests(resolution_engine).

