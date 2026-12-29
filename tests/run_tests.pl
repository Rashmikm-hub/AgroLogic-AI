% AgroLogic AI - Central Automated Test Runner

:- use_module(library(plunit)).
:- ensure_loaded('test_diagnosis.pl').
:- ensure_loaded('test_recommendation.pl').

run_all_tests :-
    nl,
    writeln('============================================'),
    writeln('     AGROLOGIC AI - AUTOMATED TEST SUITE'),
    writeln('============================================'),
    ( run_tests ->
        nl,
        writeln('PASS: All automated tests completed successfully.')
    ;
        nl,
        writeln('FAIL: One or more automated tests failed.'),
        halt(1)
    ).

:- ensure_loaded('test_follow_up.pl').

:- ensure_loaded('test_disease_comparison.pl').
