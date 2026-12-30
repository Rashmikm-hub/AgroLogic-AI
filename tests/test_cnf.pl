% AgroLogic AI - Automated Tests for CNF Converter
% CCS2582 Knowledge Representation - Group 02

:- begin_tests(cnf_converter).

:- use_module('../logic/cnf_converter.pl').
:- use_module('../logic/fol_model.pl', [fol_rule/2]).

test(all_12_diseases_converted) :-
    cnf_clauses(Clauses),
    length(Clauses, 12).

test(rice_blast_cnf_structure) :-
    cnf_clause(rice_blast, Clause),
    memberchk(neg(crop_type(x, rice)), Clause),
    memberchk(neg(observed(x, spindle_shaped_lesions)), Clause),
    memberchk(neg(observed(x, grey_lesion_centres)), Clause),
    memberchk(pos(possible_disease(x, rice_blast)), Clause).

test(implication_elimination) :-
    eliminate_implication(implies(a, b), Result),
    assertion(Result == or(not(a), b)).

test(double_negation_elimination) :-
    move_negation_inward(not(not(a)), Result),
    assertion(Result == pos(a)).

test(de_morgan_and) :-
    move_negation_inward(not(and(a, b)), Result),
    assertion(Result == or(neg(a), neg(b))).

test(de_morgan_or) :-
    move_negation_inward(not(or(a, b)), Result),
    assertion(Result == and(neg(a), neg(b))).

test(drop_universal_quantifier) :-
    drop_universal_quantifiers(forall(x, pos(p(x))), Result),
    assertion(Result == pos(p(x))).

test(every_clause_has_one_positive_conclusion) :-
    forall(
        cnf_clause(Disease, Clause),
        (
            include(is_positive_disease, Clause, Positives),
            assertion(Positives == [pos(possible_disease(x, Disease))])
        )
    ).

is_positive_disease(pos(possible_disease(_, _))).

:- end_tests(cnf_converter).
