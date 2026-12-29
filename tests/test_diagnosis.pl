% AgroLogic AI - Knowledge Base and Diagnosis Tests
% CCS2582 Knowledge Representation - Group 02

:- use_module('../knowledge_base/crops.pl').
:- use_module('../knowledge_base/diseases.pl').
:- use_module('../knowledge_base/symptoms.pl').
:- use_module('../knowledge_base/treatments.pl').
:- use_module('../knowledge_base/prevention.pl').
:- use_module('../engine/inference.pl').
:- use_module('../engine/working_memory.pl').
:- use_module(library(plunit)).

% ==========================================================
% KNOWLEDGE BASE INTEGRITY - 8 TESTS
% ==========================================================

:- begin_tests(knowledge_base).

test(crop_count) :-
    findall(C, crop(C), L),
    length(L, 4).

test(disease_count) :-
    findall(D, disease(_, D), L),
    length(L, 12).

test(symptom_count) :-
    findall(D-S, symptom(D, S), L),
    length(L, 48).

test(treatment_count) :-
    findall(D-T, treatment(D, T), L),
    length(L, 24).

test(prevention_count) :-
    findall(D-P, prevention(D, P), L),
    length(L, 24).

test(valid_crop_relationships) :-
    forall(disease(C, _), crop(C)).

test(complete_disease_metadata) :-
    forall(
        disease(_, D),
        (disease_name(D, _), disease_type(D, _))
    ).

test(complete_knowledge_coverage) :-
    forall(
        disease(_, D),
        (
            findall(S, symptom(D, S), SL),
            length(SL, 4),
            findall(T, treatment(D, T), TL),
            length(TL, 2),
            findall(P, prevention(D, P), PL),
            length(PL, 2)
        )
    ).

:- end_tests(knowledge_base).

% ==========================================================
% POSITIVE DIAGNOSIS - 12 TESTS
% ==========================================================

:- begin_tests(positive_diagnosis).

test(rice_blast) :-
    once(diagnose(rice,
        [spindle_shaped_lesions, grey_lesion_centres],
        rice_blast)).

test(rice_bacterial_leaf_blight) :-
    once(diagnose(rice,
        [water_soaked_leaf_margins, yellow_leaf_streaks],
        rice_bacterial_leaf_blight)).

test(rice_brown_spot) :-
    once(diagnose(rice,
        [circular_brown_spots, dark_lesion_margins],
        rice_brown_spot)).

test(tomato_early_blight) :-
    once(diagnose(tomato,
        [concentric_ring_spots, dark_leaf_spots],
        tomato_early_blight)).

test(tomato_late_blight) :-
    once(diagnose(tomato,
        [water_soaked_leaf_spots, white_leaf_underside_growth],
        tomato_late_blight)).

test(tomato_bacterial_wilt) :-
    once(diagnose(tomato,
        [sudden_wilting, bacterial_ooze],
        tomato_bacterial_wilt)).

test(chilli_anthracnose) :-
    once(diagnose(chilli,
        [sunken_fruit_lesions, circular_fruit_spots],
        chilli_anthracnose)).

test(chilli_leaf_curl) :-
    once(diagnose(chilli,
        [leaf_curling, stunted_growth],
        chilli_leaf_curl)).

test(chilli_powdery_mildew) :-
    once(diagnose(chilli,
        [white_powdery_growth, yellow_leaf_patches],
        chilli_powdery_mildew)).

test(potato_early_blight) :-
    once(diagnose(potato,
        [concentric_ring_spots, older_leaf_damage],
        potato_early_blight)).

test(potato_late_blight) :-
    once(diagnose(potato,
        [water_soaked_leaf_spots, white_leaf_underside_growth],
        potato_late_blight)).

test(potato_common_scab) :-
    once(diagnose(potato,
        [corky_tuber_lesions, rough_tuber_surface],
        potato_common_scab)).

:- end_tests(positive_diagnosis).

% ==========================================================
% NEGATIVE DIAGNOSIS - 6 TESTS
% ==========================================================

:- begin_tests(negative_diagnosis).

test(empty_observations, [fail]) :-
    diagnose(rice, [], _).

test(insufficient_evidence, [fail]) :-
    diagnose(rice, [neck_rot], _).

test(invalid_crop, [fail]) :-
    diagnose(unknown_crop,
        [spindle_shaped_lesions, grey_lesion_centres], _).

test(incorrect_crop, [fail]) :-
    diagnose(potato,
        [spindle_shaped_lesions, grey_lesion_centres], _).

test(unknown_symptom, [fail]) :-
    diagnose(rice, [unknown_symptom], _).

test(non_ground_observations, [fail]) :-
    diagnose(rice, [_, _], _).

:- end_tests(negative_diagnosis).

% ==========================================================
% SYMPTOM COVERAGE - 5 TESTS
% ==========================================================

:- begin_tests(symptom_coverage).

test(zero_coverage) :-
    once(symptom_match(rice, [], rice_blast, 0, [])).

test(twenty_five_percent) :-
    once(symptom_match(rice,
        [spindle_shaped_lesions], rice_blast, 25, _)).

test(fifty_percent) :-
    once(symptom_match(rice,
        [spindle_shaped_lesions, grey_lesion_centres],
        rice_blast, 50, _)).

test(full_coverage) :-
    once(symptom_match(rice,
        [spindle_shaped_lesions, grey_lesion_centres,
         brown_lesion_margins, neck_rot],
        rice_blast, 100, _)).

test(duplicate_symptoms) :-
    once(symptom_match(rice,
        [spindle_shaped_lesions, spindle_shaped_lesions],
        rice_blast, 25, _)).

:- end_tests(symptom_coverage).

% ==========================================================
% DYNAMIC WORKING MEMORY - 5 TESTS
% ==========================================================

:- begin_tests(working_memory).

test(select_crop,
    [setup(clear_memory), cleanup(clear_memory)]) :-
    once(set_crop(rice)),
    once(selected_crop(rice)).

test(store_observation,
    [setup(clear_memory), cleanup(clear_memory)]) :-
    once(set_crop(rice)),
    once(add_symptom(neck_rot)),
    get_observations([neck_rot]).

test(prevent_duplicate_observations,
    [setup(clear_memory), cleanup(clear_memory)]) :-
    once(set_crop(rice)),
    once(add_symptom(neck_rot)),
    once(add_symptom(neck_rot)),
    get_observations([neck_rot]).

test(clear_session,
    [setup(clear_memory), cleanup(clear_memory)]) :-
    once(set_crop(rice)),
    once(add_symptom(neck_rot)),
    clear_memory,
    \+ selected_crop(_),
    \+ observed_symptom(_).

test(diagnose_from_memory,
    [setup(clear_memory), cleanup(clear_memory)]) :-
    once(set_crop(rice)),
    once(add_symptom(spindle_shaped_lesions)),
    once(add_symptom(grey_lesion_centres)),
    once(diagnose_current([result(rice_blast, 50, _)])).

:- end_tests(working_memory).
