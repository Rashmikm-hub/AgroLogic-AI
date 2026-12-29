% AgroLogic AI - Recommendation Engine
% CCS2582 Knowledge Representation - Group 02

:- module(recommendation, [
    get_treatments/2,
    get_preventions/2,
    recommend/3
]).

:- use_module('../knowledge_base/diseases.pl').
:- use_module('../knowledge_base/treatments.pl').
:- use_module('../knowledge_base/prevention.pl').

get_treatments(Disease, Treatments) :-
    disease(_, Disease),
    findall(T, treatment(Disease, T), Treatments).

get_preventions(Disease, Preventions) :-
    disease(_, Disease),
    findall(P, prevention(Disease, P), Preventions).

recommend(Disease, Treatments, Preventions) :-
    get_treatments(Disease, Treatments),
    get_preventions(Disease, Preventions).
