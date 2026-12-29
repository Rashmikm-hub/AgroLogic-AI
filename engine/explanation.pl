% AgroLogic AI - Explainable Logical Reasoning

:- module(explanation, [
    explain_diagnosis/4
]).

:- use_module('../knowledge_base/diseases.pl').
:- use_module('../knowledge_base/symptoms.pl').
:- use_module('inference.pl').
:- use_module(library(lists)).

explain_diagnosis(Crop, Observed, Disease, Explanation) :-
    diagnose(Crop, Observed, Disease),
    disease_name(Disease, Name),
    disease_type(Disease, Type),
    diagnosis_rule(Crop, Disease, Required),
    symptom_match(Crop, Observed, Disease, Score, Matched),

    findall(S, symptom(Disease, S), Known),
    sort(Known, UniqueKnown),
    subtract(UniqueKnown, Matched, Missing),

    Explanation = explanation{
        crop: Crop,
        disease: Disease,
        disease_name: Name,
        disease_type: Type,
        required_symptoms: Required,
        matched_symptoms: Matched,
        unreported_symptoms: Missing,
        symptom_coverage: Score,
        rule_satisfied: true,
        reasoning_method: backward_chaining,
        status: possible_disease
    }.
