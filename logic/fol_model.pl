% AgroLogic AI - First-Order Logic Model
% CCS2582 Knowledge Representation - Group 02

:- module(fol_model, [
    fol_rule/2,
    fol_rules/1,
    show_fol_rules/0
]).

:- use_module('../engine/inference.pl', [diagnosis_rule/3]).

% Symbolic FOL representation:
% forall(Variable, Formula)
% implies(Antecedent, Consequent)
% and(Left, Right)
%
% x represents a bound variable in the symbolic formula.
% crop_type(x, Crop) identifies the crop type.
% observed(x, Symptom) represents reported evidence.
% possible_disease(x, Disease) represents an advisory conclusion.

symptom_formula(X, Symptom, observed(X, Symptom)).

conjunction([Formula], Formula).

conjunction([First, Second | Rest], and(First, Remaining)) :-
    conjunction([Second | Rest], Remaining).

fol_rule(Disease, forall(x, implies(Body, Head))) :-
    diagnosis_rule(Crop, Disease, Required),
    maplist(symptom_formula(x), Required, Observations),
    conjunction([crop_type(x, Crop) | Observations], Body),
    Head = possible_disease(x, Disease).

fol_rules(Rules) :-
    findall(Disease-Formula,
        fol_rule(Disease, Formula), Rules).

show_fol_rules :-
    forall(
        fol_rule(Disease, Formula),
        (
            nl,
            format('Disease: ~w~n', [Disease]),
            write_term(Formula, [quoted(true)]),
            nl
        )
    ).
