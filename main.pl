% AgroLogic AI - Main Entry Point

:- use_module('knowledge_base/crops.pl').
:- use_module('knowledge_base/diseases.pl').
:- use_module('knowledge_base/symptoms.pl').
:- use_module('knowledge_base/treatments.pl').
:- use_module('knowledge_base/prevention.pl').

:- use_module('engine/working_memory.pl').
:- use_module('engine/inference.pl').
:- use_module('engine/recommendation.pl').
:- use_module('engine/explanation.pl').

:- use_module('interface/console.pl').

start :-
    writeln('========================================'),
    writeln('          AGROLOGIC AI'),
    writeln('  Crop Disease Advisory Expert System'),
    writeln('  CCS2582 - Group 02'),
    writeln('========================================'),
    writeln('All core system modules ready.').

run :-
    run_console.
