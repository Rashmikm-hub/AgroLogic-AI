% AgroLogic AI - Semantic Knowledge Exporter

:- module(knowledge_exporter, [
    knowledge_data/1,
    export_knowledge/1
]).

:- use_module('../knowledge_base/crops.pl').
:- use_module('../knowledge_base/diseases.pl').
:- use_module('../knowledge_base/symptoms.pl').
:- use_module('../knowledge_base/treatments.pl').
:- use_module('../knowledge_base/prevention.pl').
:- use_module(library(http/json)).

crop_record(Record) :-
    crop(ID),
    crop_name(ID, Name),
    crop_category(ID, Category),
    scientific_name(ID, Scientific),
    Record = _{
        id:ID,
        name:Name,
        category:Category,
        scientific_name:Scientific
    }.

disease_record(Record) :-
    disease(Crop, ID),
    disease_name(ID, Name),
    disease_type(ID, Type),
    findall(S, symptom(ID, S), Symptoms),
    findall(T, treatment(ID, T), Treatments),
    findall(P, prevention(ID, P), Preventions),
    Record = _{
        id:ID,
        crop:Crop,
        name:Name,
        type:Type,
        symptoms:Symptoms,
        treatments:Treatments,
        prevention:Preventions
    }.

knowledge_data(Data) :-
    findall(C, crop_record(C), Crops),
    findall(D, disease_record(D), Diseases),
    Data = _{
        system:'AgroLogic AI',
        crops:Crops,
        diseases:Diseases
    }.

export_knowledge(Path) :-
    knowledge_data(Data),
    setup_call_cleanup(
        open(Path, write, Stream, [encoding(utf8)]),
        json_write_dict(Stream, Data, [width(80)]),
        close(Stream)
    ).
