% AgroLogic AI - Resolution-Based Reasoning Engine
% CCS2582 Knowledge Representation - Group 02
%
% Academic demonstration of propositional/ground resolution by refutation
% using CNF clauses generated from fol_model.pl via cnf_converter.pl.
% Note: Does NOT replace the main backward chaining inference engine.

:- module(resolution, [
    complementary/2,
    resolve_pair/3,
    instantiate_clause/3,
    prove_disease_by_resolution/4,
    show_resolution_proof/3
]).

:- use_module('cnf_converter.pl', [cnf_clause/2]).

% ---------------------------------------------------------
% Complementary literal check
% ---------------------------------------------------------
complementary(pos(Atom), neg(Atom)).
complementary(neg(Atom), pos(Atom)).

% ---------------------------------------------------------
% Substitute symbolic variable x with a concrete plant ID
% ---------------------------------------------------------
instantiate_term(x, Plant, Plant) :- !.
instantiate_term(Term, Plant, Result) :-
    compound(Term), !,
    Term =.. [Functor | Args],
    maplist(instantiate_arg(Plant), Args, NewArgs),
    Result =.. [Functor | NewArgs].
instantiate_term(Term, _, Term).

instantiate_arg(Plant, Arg, NewArg) :-
    instantiate_term(Arg, Plant, NewArg).

instantiate_literal(pos(Atom), Plant, pos(NewAtom)) :-
    instantiate_term(Atom, Plant, NewAtom).
instantiate_literal(neg(Atom), Plant, neg(NewAtom)) :-
    instantiate_term(Atom, Plant, NewAtom).

instantiate_clause(Clause, Plant, GroundClause) :-
    maplist(instantiate_literal_wrap(Plant), Clause, GroundClause).

instantiate_literal_wrap(Plant, Lit, NewLit) :-
    instantiate_literal(Lit, Plant, NewLit).

% ---------------------------------------------------------
% Resolve two clauses on a single complementary literal pair
% ---------------------------------------------------------
resolve_pair(Clause1, Clause2, Resolvent) :-
    select(Lit1, Clause1, Rest1),
    select(Lit2, Clause2, Rest2),
    complementary(Lit1, Lit2),
    append(Rest1, Rest2, Combined),
    sort(Combined, Resolvent).

% ---------------------------------------------------------
% Resolution by refutation for a disease and observed facts
%
% Facts format: list of ground atoms, e.g.:
%   [crop_type(plant1, rice),
%    observed(plant1, spindle_shaped_lesions),
%    observed(plant1, grey_lesion_centres)]
%
% Succeeds with ProofSteps if the empty clause [] is derived.
% Fails if the facts are insufficient to prove the disease.
% ---------------------------------------------------------
prove_disease_by_resolution(Plant, Disease, Facts, ProofSteps) :-
    atom(Plant),
    atom(Disease),
    is_list(Facts),
    cnf_clause(Disease, SymbolicClause),
    instantiate_clause(SymbolicClause, Plant, RuleClause),
    NegGoal = [neg(possible_disease(Plant, Disease))],
    findall([pos(Fact)], member(Fact, Facts), FactClauses),
    % Step 1: resolve rule clause with negated goal
    resolve_pair(RuleClause, NegGoal, FirstResolvent),
    Step1 = step(RuleClause, NegGoal, FirstResolvent),
    % Step 2+: resolve remaining negative literals against unit facts
    resolve_against_facts(FirstResolvent, FactClauses, [Step1], 50, ProofSteps).

resolve_against_facts([], _, Acc, _, ProofSteps) :- !,
    reverse(Acc, ProofSteps).
resolve_against_facts(Current, FactClauses, Acc, MaxSteps, ProofSteps) :-
    MaxSteps > 0,
    member(FactClause, FactClauses),
    resolve_pair(Current, FactClause, Next),
    \+ memberchk(step(_, FactClause, Next), Acc),
    NextMax is MaxSteps - 1,
    resolve_against_facts(Next, FactClauses, [step(Current, FactClause, Next) | Acc], NextMax, ProofSteps).

% ---------------------------------------------------------
% Pretty-print the resolution proof steps
% ---------------------------------------------------------
show_resolution_proof(Plant, Disease, Facts) :-
    format('~n=== Resolution Proof for possible_disease(~w, ~w) ===~n', [Plant, Disease]),
    (   prove_disease_by_resolution(Plant, Disease, Facts, Steps)
    ->  print_steps(Steps, 1),
        format('RESULT: Empty clause [] derived. PROVED.~n')
    ;   format('RESULT: Could not derive empty clause [] from given facts and rule.~n')
    ).

print_steps([], _).
print_steps([step(C1, C2, Res) | Rest], N) :-
    format('Step ~w:~n  Clause A:  ~w~n  Clause B:  ~w~n  Resolvent: ~w~n', [N, C1, C2, Res]),
    N1 is N + 1,
    print_steps(Rest, N1).
