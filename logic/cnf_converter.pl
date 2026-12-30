% AgroLogic AI - Conjunctive Normal Form (CNF) Converter
% CCS2582 Knowledge Representation - Group 02
%
% Converts symbolic First-Order Logic rules from fol_model.pl into
% Conjunctive Normal Form (CNF) clauses for resolution reasoning.
%
% CNF Clause representation:
% A clause is a list of literals representing a disjunction (OR).
% - Positive literal: pos(Atom)
% - Negative literal: neg(Atom)
% A CNF formula is a list of clauses representing a conjunction (AND).

:- module(cnf_converter, [
    fol_to_cnf/2,
    cnf_clause/2,
    cnf_clauses/1,
    eliminate_implication/2,
    move_negation_inward/2,
    drop_universal_quantifiers/2,
    to_clause_list/2,
    show_cnf_clauses/0,
    show_conversion_example/1
]).

:- use_module('fol_model.pl', [
    fol_rule/2,
    fol_rules/1
]).

% ---------------------------------------------------------
% Step 1: Eliminate implications (A -> B === ~A v B)
% ---------------------------------------------------------
eliminate_implication(implies(A, B), or(not(A1), B1)) :- !,
    eliminate_implication(A, A1),
    eliminate_implication(B, B1).
eliminate_implication(and(A, B), and(A1, B1)) :- !,
    eliminate_implication(A, A1),
    eliminate_implication(B, B1).
eliminate_implication(or(A, B), or(A1, B1)) :- !,
    eliminate_implication(A, A1),
    eliminate_implication(B, B1).
eliminate_implication(not(A), not(A1)) :- !,
    eliminate_implication(A, A1).
eliminate_implication(forall(V, F), forall(V, F1)) :- !,
    eliminate_implication(F, F1).
eliminate_implication(Atom, Atom).

% ---------------------------------------------------------
% Step 2: Move negations inward (De Morgan's laws & double negation)
% ---------------------------------------------------------
move_negation_inward(not(not(A)), A1) :- !,
    move_negation_inward(A, A1).
move_negation_inward(not(and(A, B)), or(A1, B1)) :- !,
    move_negation_inward(not(A), A1),
    move_negation_inward(not(B), B1).
move_negation_inward(not(or(A, B)), and(A1, B1)) :- !,
    move_negation_inward(not(A), A1),
    move_negation_inward(not(B), B1).
move_negation_inward(and(A, B), and(A1, B1)) :- !,
    move_negation_inward(A, A1),
    move_negation_inward(B, B1).
move_negation_inward(or(A, B), or(A1, B1)) :- !,
    move_negation_inward(A, A1),
    move_negation_inward(B, B1).
move_negation_inward(forall(V, F), forall(V, F1)) :- !,
    move_negation_inward(F, F1).
move_negation_inward(not(Atom), neg(Atom)) :- !.
move_negation_inward(pos(Atom), pos(Atom)) :- !.
move_negation_inward(neg(Atom), neg(Atom)) :- !.
move_negation_inward(Atom, pos(Atom)).

% ---------------------------------------------------------
% Step 3: Drop universal quantifiers
% (No existential quantifiers exist in the current 12 rules,
%  so Skolemization is not required for this knowledge base.)
% ---------------------------------------------------------
drop_universal_quantifiers(forall(_, F), F1) :- !,
    drop_universal_quantifiers(F, F1).
drop_universal_quantifiers(F, F).

% ---------------------------------------------------------
% Step 4: Flatten conjunctions/disjunctions into CNF clause list
% ---------------------------------------------------------
to_clause_list(and(A, B), Clauses) :- !,
    to_clause_list(A, ClausesA),
    to_clause_list(B, ClausesB),
    append(ClausesA, ClausesB, Clauses).
to_clause_list(Formula, [Literals]) :-
    flatten_disjunction(Formula, Literals).

flatten_disjunction(or(A, B), Literals) :- !,
    flatten_disjunction(A, LitsA),
    flatten_disjunction(B, LitsB),
    append(LitsA, LitsB, Literals).
flatten_disjunction(pos(Atom), [pos(Atom)]) :- !.
flatten_disjunction(neg(Atom), [neg(Atom)]) :- !.
flatten_disjunction(Atom, [pos(Atom)]).

% ---------------------------------------------------------
% Complete FOL -> CNF conversion pipeline
% ---------------------------------------------------------
fol_to_cnf(FolFormula, Clauses) :-
    eliminate_implication(FolFormula, Step1),
    move_negation_inward(Step1, Step2),
    drop_universal_quantifiers(Step2, Step3),
    to_clause_list(Step3, Clauses).

% Get single CNF clause for a given disease
cnf_clause(Disease, Clause) :-
    fol_rule(Disease, FolFormula),
    fol_to_cnf(FolFormula, [Clause]).

% Get all 12 disease CNF clauses as Disease-Clause pairs
cnf_clauses(Clauses) :-
    findall(Disease-Clause, cnf_clause(Disease, Clause), Clauses).

% ---------------------------------------------------------
% Pretty printing for demonstration and report
% ---------------------------------------------------------
format_literal(pos(Atom), Text) :-
    format(atom(Text), '~w', [Atom]).
format_literal(neg(Atom), Text) :-
    format(atom(Text), '¬~w', [Atom]).

show_clause(Clause) :-
    maplist(format_literal, Clause, Texts),
    atomic_list_concat(Texts, ' ∨ ', Line),
    write(Line),
    nl.

show_cnf_clauses :-
    forall(
        cnf_clause(Disease, Clause),
        (
            format('~nDisease: ~w~n', [Disease]),
            write('CNF: '),
            show_clause(Clause)
        )
    ).

show_conversion_example(Disease) :-
    fol_rule(Disease, Fol),
    eliminate_implication(Fol, S1),
    move_negation_inward(S1, S2),
    drop_universal_quantifiers(S2, S3),
    to_clause_list(S3, [Clause]),
    format('~n=== CNF Conversion Example: ~w ===~n', [Disease]),
    format('1. Original FOL:              ~w~n', [Fol]),
    format('2. Implication Elimination:   ~w~n', [S1]),
    format('3. Negation Inward (NNF):     ~w~n', [S2]),
    format('4. Drop Universal Quantifier: ~w~n', [S3]),
    write('5. Final CNF Clause:          '),
    show_clause(Clause).
