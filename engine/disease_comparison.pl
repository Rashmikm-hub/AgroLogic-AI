% AgroLogic AI - Multiple Disease Comparison Engine

:- module(disease_comparison, [
    disease_profile/5,
    compare_diseases/6,
    symptom_comparison/3
]).

:- use_module('../knowledge_base/crops.pl').
:- use_module('../knowledge_base/diseases.pl').
:- use_module('../knowledge_base/symptoms.pl').
:- use_module('inference.pl').
:- use_module('recommendation.pl').
:- use_module('follow_up.pl', [assessment/5]).
:- use_module(library(lists)).

% ------------------------------------------
% Generate disease profile
% ------------------------------------------

disease_profile(Crop, Disease, Yes, No, Profile) :-
    once(assessment(Crop, Yes, No, [], _)),
    disease(Crop, Disease),
    disease_name(Disease, Name),
    disease_type(Disease, Type),

    findall(
        S,
        symptom(Disease, S),
        RawSymptoms
    ),

    sort(RawSymptoms, Symptoms),

    diagnosis_rule(Crop, Disease, Required),

    intersection(Symptoms, Yes, MatchedRaw),
    sort(MatchedRaw, Matched),

    intersection(Symptoms, No, AbsentRaw),
    sort(AbsentRaw, Absent),

    append(Yes, No, Reported),
    subtract(Symptoms, Reported, Unreported),

    subtract(Required, Yes, MissingRequired),

    intersection(
        Required,
        No,
        ContradictedRequired
    ),

    symptom_match(
        Crop, Yes, Disease, Coverage, _
    ),

    recommend(
        Disease,
        Treatments,
        Preventions
    ),

    (
        ContradictedRequired \= []
        -> Status = rule_excluded

        ; MissingRequired == []
        -> Status = rule_supported

        ; Status = more_evidence_required
    ),

    Profile = profile{
        id:Disease,
        name:Name,
        crop:Crop,
        pathogen_type:Type,
        symptoms:Symptoms,
        required_symptoms:Required,
        matched_symptoms:Matched,
        absent_symptoms:Absent,
        unreported_symptoms:Unreported,
        missing_required_symptoms:MissingRequired,
        contradicted_required_symptoms:ContradictedRequired,
        symptom_coverage:Coverage,
        treatments:Treatments,
        prevention:Preventions,
        rule_status:Status
    }.

% ------------------------------------------
% Symptom comparison matrix
% ------------------------------------------

symptom_comparison(Diseases, Symptom, Row) :-
    ground(Diseases),
    is_list(Diseases),
    Diseases \= [],

    forall(
        member(D, Diseases),
        once(disease(_, D))
    ),

    findall(
        D,
        (
            member(D, Diseases),
            symptom(D, Symptom)
        ),
        AssociatedRaw
    ),

    sort(AssociatedRaw, Associated),

    subtract(
        Diseases,
        Associated,
        NotListed
    ),

    Row = symptom_row{
        symptom:Symptom,
        associated_diseases:Associated,
        not_listed_in:NotListed
    }.

% ------------------------------------------
% Shared symptoms
% ------------------------------------------

common_symptoms(Diseases, Symptoms) :-
    Diseases = [First|Rest],

    findall(
        S,
        (
            symptom(First, S),

            forall(
                member(D, Rest),
                symptom(D, S)
            )
        ),
        Raw
    ),

    sort(Raw, Symptoms).

% ------------------------------------------
% Distinguishing symptoms
% ------------------------------------------

distinguishing_symptoms(Diseases, Symptoms) :-
    findall(
        S,
        (
            member(D, Diseases),
            symptom(D, S)
        ),
        Raw
    ),

    sort(Raw, AllSymptoms),

    common_symptoms(Diseases, Common),

    subtract(
        AllSymptoms,
        Common,
        Symptoms
    ).

% ------------------------------------------
% Complete disease comparison
% ------------------------------------------

compare_diseases(
    Crop, Diseases, Yes, No, Unsure, Result
) :-
    ground([Crop, Diseases, Yes, No, Unsure]),
    crop(Crop),
    is_list(Diseases),

    sort(Diseases, UniqueDiseases),
    length(UniqueDiseases, Count),
    Count >= 2,

    forall(
        member(D, UniqueDiseases),
        disease(Crop, D)
    ),

    once(assessment(
        Crop, Yes, No, Unsure, _
    )),

    findall(
        Profile,
        (
            member(D, UniqueDiseases),

            disease_profile(
                Crop, D, Yes, No, BaseProfile
            ),

            get_dict(
                symptoms,
                BaseProfile,
                Known
            ),

            intersection(
                Known,
                Unsure,
                UncertainRaw
            ),

            sort(UncertainRaw, Uncertain),

            get_dict(
                unreported_symptoms,
                BaseProfile,
                Unreported
            ),

            subtract(
                Unreported,
                Unsure,
                Unasked
            ),

            put_dict(
                _{
                    uncertain_symptoms:Uncertain,
                    unreported_symptoms:Unasked
                },
                BaseProfile,
                Profile
            )
        ),
        Profiles
    ),

    findall(
        S,
        (
            member(D, UniqueDiseases),
            symptom(D, S)
        ),
        RawSymptoms
    ),

    sort(RawSymptoms, AllSymptoms),

    findall(
        Row,
        (
            member(S, AllSymptoms),

            symptom_comparison(
                UniqueDiseases,
                S,
                Row
            )
        ),
        Matrix
    ),

    common_symptoms(
        UniqueDiseases,
        Common
    ),

    distinguishing_symptoms(
        UniqueDiseases,
        Distinguishing
    ),

    Result = comparison{
        crop:Crop,
        disease_count:Count,
        diseases:Profiles,
        symptom_matrix:Matrix,
        common_symptoms:Common,
        distinguishing_symptoms:Distinguishing,
        confirmed_evidence:Yes,
        absent_evidence:No,
        uncertain_evidence:Unsure,
        coverage_meaning:symptom_coverage_not_probability
    }.
