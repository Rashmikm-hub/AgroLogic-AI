% AgroLogic AI - Dynamic Working Memory

:- module(working_memory, [
    selected_crop/1,
    observed_symptom/1,
    set_crop/1,
    add_symptom/1,
    get_observations/1,
    clear_memory/0
]).

:- use_module('../knowledge_base/crops.pl').
:- use_module('../knowledge_base/symptoms.pl').

:- dynamic selected_crop/1.
:- dynamic observed_symptom/1.

set_crop(Crop) :-
    crop(Crop),
    clear_memory,
    assertz(selected_crop(Crop)).

add_symptom(Symptom) :-
    ground(Symptom),
    once(symptom(_, Symptom)),
    ( observed_symptom(Symptom)
    -> true
    ; assertz(observed_symptom(Symptom))
    ).

get_observations(Observations) :-
    findall(S, observed_symptom(S), Observations).

clear_memory :-
    retractall(selected_crop(_)),
    retractall(observed_symptom(_)).
