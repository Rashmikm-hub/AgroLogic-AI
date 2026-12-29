:- use_module('../engine/follow_up.pl').
:- use_module(library(plunit)).

:- begin_tests(follow_up_engine).

% ------------------------------------------
% Candidate disease tests
% ------------------------------------------

test(initial_candidates) :-
    findall(
        D,
        candidate_disease(rice, [], [], D, _),
        Diseases
    ),
    length(Diseases, 3).

test(partial_evidence, [nondet]) :-
    candidate_disease(
        rice,
        [spindle_shaped_lesions],
        [],
        rice_blast,
        Missing
    ),
    Missing == [grey_lesion_centres].

test(complete_evidence, [nondet]) :-
    candidate_disease(
        rice,
        [spindle_shaped_lesions, grey_lesion_centres],
        [],
        rice_blast,
        []
    ).

test(negative_evidence, [fail]) :-
    candidate_disease(
        rice,
        [spindle_shaped_lesions],
        [grey_lesion_centres],
        rice_blast,
        _
    ).

% ------------------------------------------
% Question generation tests
% ------------------------------------------

test(initial_questions, [nondet]) :-
    follow_up_questions(rice, [], [], [], Questions),
    length(Questions, 6).

test(question_priority, [nondet]) :-
    next_question(
        rice,
        [spindle_shaped_lesions],
        [],
        [],
        Question
    ),
    Question.symptom == grey_lesion_centres.

test(confirmed_symptom_not_repeated, [nondet]) :-
    follow_up_questions(
        rice,
        [spindle_shaped_lesions],
        [],
        [],
        Questions
    ),
    \+ (
        member(Q, Questions),
        Q.symptom == spindle_shaped_lesions
    ).

test(absent_symptom_not_repeated, [nondet]) :-
    follow_up_questions(
        rice,
        [],
        [grey_lesion_centres],
        [],
        Questions
    ),
    \+ (
        member(Q, Questions),
        Q.symptom == grey_lesion_centres
    ).

test(uncertain_symptom_not_repeated, [nondet]) :-
    follow_up_questions(
        rice,
        [spindle_shaped_lesions],
        [],
        [grey_lesion_centres],
        Questions
    ),
    \+ (
        member(Q, Questions),
        Q.symptom == grey_lesion_centres
    ).

test(answer_options, [nondet]) :-
    next_question(rice, [], [], [], Question),
    Question.answers == [yes, no, unsure].

% ------------------------------------------
% Assessment tests
% ------------------------------------------

test(confirmed_diagnosis, [nondet]) :-
    assessment(
        rice,
        [spindle_shaped_lesions, grey_lesion_centres],
        [],
        [],
        Result
    ),
    Result.status == possible_disease,
    Result.supported_diseases == [rice_blast].

test(more_evidence_required, [nondet]) :-
    assessment(
        rice,
        [spindle_shaped_lesions],
        [],
        [],
        Result
    ),
    Result.status == more_evidence_required.

test(uncertainty_preserves_candidate, [nondet]) :-
    assessment(
        rice,
        [spindle_shaped_lesions],
        [],
        [grey_lesion_centres],
        Result
    ),
    memberchk(rice_blast, Result.pending_diseases).

test(all_rules_excluded, [nondet]) :-
    assessment(
        rice,
        [],
        [
            spindle_shaped_lesions,
            water_soaked_leaf_margins,
            circular_brown_spots
        ],
        [],
        Result
    ),
    Result.status == no_supported_rule,
    Result.supported_diseases == [],
    Result.pending_diseases == [].

test(insufficient_evidence, [nondet]) :-
    assessment(
        rice,
        [],
        [
            water_soaked_leaf_margins,
            circular_brown_spots
        ],
        [
            spindle_shaped_lesions,
            grey_lesion_centres
        ],
        Result
    ),
    Result.status == insufficient_evidence,
    Result.follow_up_questions == [].

% ------------------------------------------
% Invalid input protection
% ------------------------------------------

test(invalid_crop, [fail]) :-
    assessment(unknown, [], [], [], _).

test(unknown_symptom, [fail]) :-
    assessment(rice, [unknown_symptom], [], [], _).

test(wrong_crop_symptom, [fail]) :-
    assessment(rice, [corky_tuber_lesions], [], [], _).

test(conflicting_evidence, [fail]) :-
    assessment(
        rice,
        [spindle_shaped_lesions],
        [spindle_shaped_lesions],
        [],
        _
    ).

test(non_ground_evidence, [fail]) :-
    assessment(rice, [_], [], [], _).

:- end_tests(follow_up_engine).
