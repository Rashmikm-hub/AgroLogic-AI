:- use_module('../engine/disease_comparison.pl').
:- use_module(library(plunit)).

:- begin_tests(disease_comparison).

% ------------------------------------------
% Disease profile tests
% ------------------------------------------

test(valid_profile, [nondet]) :-
    disease_profile(
        tomato, tomato_early_blight,
        [], [], P
    ),
    P.id == tomato_early_blight,
    P.pathogen_type == fungal.

test(profile_symptoms, [nondet]) :-
    disease_profile(
        rice, rice_blast, [], [], P
    ),
    length(P.symptoms, 4).

test(profile_recommendations, [nondet]) :-
    disease_profile(
        rice, rice_blast, [], [], P
    ),
    length(P.treatments, 2),
    length(P.prevention, 2).

test(coverage_zero, [nondet]) :-
    disease_profile(
        tomato, tomato_early_blight,
        [], [], P
    ),
    P.symptom_coverage =:= 0.

test(coverage_fifty, [nondet]) :-
    disease_profile(
        tomato, tomato_early_blight,
        [concentric_ring_spots, dark_leaf_spots],
        [], P
    ),
    P.symptom_coverage =:= 50.

test(coverage_full, [nondet]) :-
    disease_profile(
        rice, rice_blast,
        [
            spindle_shaped_lesions,
            grey_lesion_centres,
            brown_lesion_margins,
            neck_rot
        ],
        [], P
    ),
    P.symptom_coverage =:= 100.

% ------------------------------------------
% Rule status tests
% ------------------------------------------

test(rule_supported, [nondet]) :-
    disease_profile(
        rice, rice_blast,
        [spindle_shaped_lesions, grey_lesion_centres],
        [], P
    ),
    P.rule_status == rule_supported.

test(rule_excluded, [nondet]) :-
    disease_profile(
        rice, rice_blast,
        [spindle_shaped_lesions],
        [grey_lesion_centres], P
    ),
    P.rule_status == rule_excluded.

test(rule_pending, [nondet]) :-
    disease_profile(
        rice, rice_blast,
        [spindle_shaped_lesions],
        [], P
    ),
    P.rule_status == more_evidence_required.

% ------------------------------------------
% Multiple disease comparison tests
% ------------------------------------------

test(two_diseases, [nondet]) :-
    compare_diseases(
        tomato,
        [tomato_early_blight, tomato_late_blight],
        [], [], [], R
    ),
    R.disease_count =:= 2,
    length(R.diseases, 2).

test(three_diseases, [nondet]) :-
    compare_diseases(
        rice,
        [
            rice_blast,
            rice_brown_spot,
            rice_bacterial_leaf_blight
        ],
        [], [], [], R
    ),
    R.disease_count =:= 3,
    length(R.diseases, 3).

test(common_symptoms, [nondet]) :-
    compare_diseases(
        tomato,
        [tomato_early_blight, tomato_late_blight],
        [], [], [], R
    ),
    R.common_symptoms == [].

test(distinguishing_symptoms, [nondet]) :-
    compare_diseases(
        tomato,
        [tomato_early_blight, tomato_late_blight],
        [], [], [], R
    ),
    length(R.distinguishing_symptoms, 8).

test(symptom_matrix, [nondet]) :-
    compare_diseases(
        tomato,
        [tomato_early_blight, tomato_late_blight],
        [], [], [], R
    ),
    length(R.symptom_matrix, 8).

test(shared_symptom_association, [nondet]) :-
    symptom_comparison(
        [tomato_early_blight, potato_early_blight],
        concentric_ring_spots, Row
    ),
    length(Row.associated_diseases, 2),
    Row.not_listed_in == [].

test(duplicate_disease_handling, [nondet]) :-
    compare_diseases(
        tomato,
        [
            tomato_early_blight,
            tomato_early_blight,
            tomato_late_blight
        ],
        [], [], [], R
    ),
    R.disease_count =:= 2.

% ------------------------------------------
% Evidence handling tests
% ------------------------------------------

test(uncertain_evidence, [nondet]) :-
    compare_diseases(
        rice,
        [rice_blast, rice_brown_spot],
        [spindle_shaped_lesions],
        [],
        [grey_lesion_centres],
        R
    ),
    member(P, R.diseases),
    P.id == rice_blast,
    P.uncertain_symptoms == [grey_lesion_centres],
    P.rule_status == more_evidence_required,
    \+ memberchk(
        grey_lesion_centres,
        P.unreported_symptoms
    ).

test(absent_evidence, [nondet]) :-
    compare_diseases(
        rice,
        [rice_blast, rice_brown_spot],
        [spindle_shaped_lesions],
        [grey_lesion_centres],
        [],
        R
    ),
    member(P, R.diseases),
    P.id == rice_blast,
    P.absent_symptoms == [grey_lesion_centres],
    P.rule_status == rule_excluded.

test(coverage_meaning, [nondet]) :-
    compare_diseases(
        rice,
        [rice_blast, rice_brown_spot],
        [], [], [], R
    ),
    R.coverage_meaning ==
        symptom_coverage_not_probability.

% ------------------------------------------
% Invalid input protection
% ------------------------------------------

test(invalid_crop, [fail]) :-
    compare_diseases(
        unknown,
        [rice_blast, rice_brown_spot],
        [], [], [], _
    ).

test(invalid_disease, [fail]) :-
    compare_diseases(
        rice,
        [rice_blast, unknown_disease],
        [], [], [], _
    ).

test(single_disease, [fail]) :-
    compare_diseases(
        rice, [rice_blast],
        [], [], [], _
    ).

test(cross_crop_comparison, [fail]) :-
    compare_diseases(
        rice,
        [rice_blast, tomato_early_blight],
        [], [], [], _
    ).

test(conflicting_evidence, [fail]) :-
    compare_diseases(
        rice,
        [rice_blast, rice_brown_spot],
        [spindle_shaped_lesions],
        [spindle_shaped_lesions],
        [], _
    ).

:- end_tests(disease_comparison).
