% AgroLogic AI - Intelligent Follow-up Question Engine

:- module(follow_up, [
    candidate_disease/5,
    follow_up_questions/5,
    next_question/5,
    assessment/5
]).

:- use_module('../knowledge_base/crops.pl').
:- use_module('../knowledge_base/diseases.pl').
:- use_module('../knowledge_base/symptoms.pl').
:- use_module('inference.pl', [diagnosis_rule/3]).
:- use_module(library(lists)).

% ------------------------------------------
% Validate evidence
% ------------------------------------------

valid_evidence(Crop, Yes, No, Unsure) :-
    ground([Crop, Yes, No, Unsure]),
    crop(Crop),
    is_list(Yes),
    is_list(No),
    is_list(Unsure),

    append([Yes, No, Unsure], All),

    forall(
        member(Symptom, All),
        once((
            disease(Crop, Disease),
            symptom(Disease, Symptom)
        ))
    ),

    intersection(Yes, No, []),
    intersection(Yes, Unsure, []),
    intersection(No, Unsure, []).

% ------------------------------------------
% Candidate disease discovery
% ------------------------------------------

candidate_disease(
    Crop, Yes, No, Disease, Missing
) :-
    valid_evidence(Crop, Yes, No, []),

    diagnosis_rule(Crop, Disease, Required),

    intersection(Required, No, []),

    subtract(Required, Yes, Missing).

% ------------------------------------------
% Human-readable question
% ------------------------------------------

question_text(Symptom, Question) :-
    atomic_list_concat(Parts, '_', Symptom),
    atomic_list_concat(Parts, ' ', Label),

    format(
        atom(Question),
        'Do you observe the following symptom: ~w?',
        [Label]
    ).

% ------------------------------------------
% Generate and prioritize questions
% ------------------------------------------

follow_up_questions(
    Crop, Yes, No, Unsure, Questions
) :-
    valid_evidence(Crop, Yes, No, Unsure),

    findall(
        Symptom,
        (
            candidate_disease(
                Crop, Yes, No, _, Missing
            ),

            member(Symptom, Missing),
            \+ memberchk(Symptom, Unsure)
        ),
        RawSymptoms
    ),

    sort(RawSymptoms, UniqueSymptoms),

    findall(
        key(NegSupport, NegAffected, Symptom)-Question,
        (
            member(Symptom, UniqueSymptoms),

            findall(
                Support,
                (
                    candidate_disease(
                        Crop, Yes, No,
                        Disease, Missing
                    ),

                    memberchk(Symptom, Missing),

                    diagnosis_rule(
                        Crop, Disease, Required
                    ),

                    intersection(
                        Required, Yes, Matched
                    ),

                    sort(Matched, UniqueMatched),
                    length(UniqueMatched, Support)
                ),
                Supports
            ),

            max_list(Supports, MaxSupport),
            length(Supports, Affected),

            NegSupport is -MaxSupport,
            NegAffected is -Affected,

            question_text(Symptom, Text),

            Question = question{
                symptom:Symptom,
                text:Text,
                confirmed_rule_evidence:MaxSupport,
                affected_candidates:Affected,
                answers:[yes, no, unsure]
            }
        ),
        Pairs
    ),

    keysort(Pairs, Sorted),

    findall(
        Question,
        member(_-Question, Sorted),
        Questions
    ).

% ------------------------------------------
% Select the next relevant question
% ------------------------------------------

next_question(
    Crop, Yes, No, Unsure, Question
) :-
    follow_up_questions(
        Crop, Yes, No, Unsure, Questions
    ),

    Questions = [Question|_].

% ------------------------------------------
% Complete evidence assessment
% ------------------------------------------

assessment(
    Crop, Yes, No, Unsure, Result
) :-
    valid_evidence(Crop, Yes, No, Unsure),

    findall(
        Disease,
        candidate_disease(
            Crop, Yes, No, Disease, []
        ),
        Supported
    ),

    findall(
        Disease,
        (
            candidate_disease(
                Crop, Yes, No, Disease, Missing
            ),

            Missing \= []
        ),
        Pending
    ),

    follow_up_questions(
        Crop, Yes, No, Unsure, Questions
    ),

    (
        Supported \= []
        -> Status = possible_disease

        ; Pending == []
        -> Status = no_supported_rule

        ; Questions \= []
        -> Status = more_evidence_required

        ; Status = insufficient_evidence
    ),

    Result = assessment{
        crop:Crop,
        confirmed_symptoms:Yes,
        absent_symptoms:No,
        uncertain_symptoms:Unsure,
        supported_diseases:Supported,
        pending_diseases:Pending,
        follow_up_questions:Questions,
        status:Status
    }.
