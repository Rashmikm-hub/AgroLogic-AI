% AgroLogic AI - Logical Inference Engine
% CCS2582 Knowledge Representation - Group 02

:- module(inference, [
    diagnosis_rule/3,
    diagnose/3,
    symptom_match/5,
    ranked_diagnoses/3,
    diagnose_current/1
]).

:- use_module('../knowledge_base/crops.pl').
:- use_module('../knowledge_base/diseases.pl').
:- use_module('../knowledge_base/symptoms.pl').

:- use_module('../rules/rice_rules.pl').
:- use_module('../rules/tomato_rules.pl').
:- use_module('../rules/chilli_rules.pl').
:- use_module('../rules/potato_rules.pl').

:- use_module('working_memory.pl').
:- use_module(library(lists)).

% Connect crop-specific rule bases.

diagnosis_rule(rice, Disease, Required) :-
    rice_rule(Disease, Required).

diagnosis_rule(tomato, Disease, Required) :-
    tomato_rule(Disease, Required).

diagnosis_rule(chilli, Disease, Required) :-
    chilli_rule(Disease, Required).

diagnosis_rule(potato, Disease, Required) :-
    potato_rule(Disease, Required).

% Recursive logical conjunction.
% All required symptoms must be observed.

all_present([], _).

all_present([Symptom|Rest], Observed) :-
    memberchk(Symptom, Observed),
    all_present(Rest, Observed).

% Rule-based inference.

diagnose(Crop, Observed, Disease) :-
    crop(Crop),
    is_list(Observed),
    ground(Observed),
    disease(Crop, Disease),
    diagnosis_rule(Crop, Disease, Required),
    Required \= [],
    all_present(Required, Observed).

% Calculate symptom coverage.
% Score is a coverage percentage, not a probability.

symptom_match(Crop, Observed, Disease, Score, Matched) :-
    crop(Crop),
    is_list(Observed),
    ground(Observed),
    disease(Crop, Disease),
    findall(S, symptom(Disease, S), Known),
    sort(Known, UniqueKnown),
    sort(Observed, UniqueObserved),
    intersection(UniqueKnown, UniqueObserved, Matched),
    length(UniqueKnown, Total),
    length(Matched, Count),
    Total > 0,
    Score is round((Count / Total) * 100).

% Rank rule-supported candidates by symptom coverage.

ranked_diagnoses(Crop, Observed, Results) :-
    findall(
        Score-result(Disease, Score, Matched),
        (
            diagnose(Crop, Observed, Disease),
            symptom_match(Crop, Observed, Disease, Score, Matched)
        ),
        Pairs
    ),
    keysort(Pairs, Ascending),
    reverse(Ascending, Descending),
    findall(Result, member(_-Result, Descending), Results).

% Diagnose using dynamic working memory.

diagnose_current(Results) :-
    selected_crop(Crop),
    get_observations(Observed),
    ranked_diagnoses(Crop, Observed, Results).
