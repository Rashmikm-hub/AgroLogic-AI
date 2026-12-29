% AgroLogic AI - Interactive Console Interface

:- module(console, [run_console/0]).

:- use_module('../knowledge_base/crops.pl').
:- use_module('../knowledge_base/diseases.pl').
:- use_module('../knowledge_base/symptoms.pl').
:- use_module('../engine/inference.pl').
:- use_module('../engine/recommendation.pl').
:- use_module('../engine/explanation.pl').
:- use_module(library(readutil)).
:- use_module(library(lists)).
:- use_module(library(apply)).

run_console :-
    nl,
    writeln('============================================'),
    writeln('               AGROLOGIC AI'),
    writeln('     Intelligent Crop Disease Advisor'),
    writeln('     CCS2582 Knowledge Representation'),
    writeln('                  Group 02'),
    writeln('============================================'),
    main_menu.

main_menu :-
    nl,
    writeln('1. Start disease diagnosis'),
    writeln('2. Exit'),
    write('Select an option: '),
    flush_output,
    read_line_to_string(user_input, Input),
    ( Input == "1" ->
        diagnosis_session,
        main_menu
    ; Input == "2" ->
        writeln('Thank you for using AgroLogic AI.')
    ; Input == end_of_file ->
        true
    ;
        writeln('Invalid option. Please try again.'),
        main_menu
    ).

diagnosis_session :-
    nl,
    writeln('SELECT CROP'),
    findall(C, crop(C), Crops),
    show_options(Crops, 1),
    write('Enter crop number: '),
    flush_output,
    read_line_to_string(user_input, Input),
    ( parse_number(Input, Number),
      nth1(Number, Crops, Crop) ->
        select_symptoms(Crop)
    ;
        writeln('Invalid crop selection.')
    ).

select_symptoms(Crop) :-
    findall(
        S,
        (disease(Crop, D), symptom(D, S)),
        RawSymptoms
    ),
    sort(RawSymptoms, Symptoms),

    nl,
    format('Selected crop: ~w~n', [Crop]),
    writeln('AVAILABLE SYMPTOMS'),
    show_options(Symptoms, 1),

    nl,
    writeln('Enter observed symptom numbers separated by spaces.'),
    writeln('Example: 1 3 5'),
    write('Observed symptoms: '),
    flush_output,
    read_line_to_string(user_input, Input),

    ( parse_selection(Input, Symptoms, Observed) ->
        ranked_diagnoses(Crop, Observed, Results),
        display_results(Crop, Observed, Results)
    ;
        writeln('Invalid symptom selection.')
    ).

parse_number(Input, Number) :-
    string(Input),
    normalize_space(string(Clean), Input),
    catch(number_string(Number, Clean), _, fail),
    integer(Number),
    Number > 0.

parse_selection(Input, Symptoms, Observed) :-
    string(Input),
    split_string(Input, " ,", " ,", Parts),
    Parts \= [],
    maplist(parse_number, Parts, Numbers),
    maplist(select_item(Symptoms), Numbers, Selected),
    sort(Selected, Observed).

select_item(Items, Number, Item) :-
    nth1(Number, Items, Item).

show_options([], _).

show_options([Item|Rest], Number) :-
    readable_label(Item, Label),
    format('~d. ~w~n', [Number, Label]),
    Next is Number + 1,
    show_options(Rest, Next).

readable_label(Item, Label) :-
    atomic_list_concat(Parts, '_', Item),
    atomic_list_concat(Parts, ' ', Label).

display_results(_, _, []) :-
    nl,
    writeln('============================================'),
    writeln('NO RULE-SUPPORTED DIAGNOSIS'),
    writeln('============================================'),
    writeln('The selected symptoms provide insufficient evidence.'),
    writeln('This does not mean the crop is disease-free.'),
    writeln('Observe additional symptoms or consult an agricultural officer.').

display_results(Crop, Observed, [Result|Rest]) :-
    nl,
    writeln('============================================'),
    writeln('              DIAGNOSIS RESULTS'),
    writeln('============================================'),
    display_candidate(Crop, Observed, Result),
    forall(
        member(Other, Rest),
        display_candidate(Crop, Observed, Other)
    ),
    nl,
    writeln('IMPORTANT: Educational advisory system only.'),
    writeln('Symptom coverage is not a disease probability.'),
    writeln('Consult an agricultural officer for confirmation.').

display_candidate(Crop, Observed, result(Disease, Score, Matched)) :-
    explain_diagnosis(Crop, Observed, Disease, Explanation),
    recommend(Disease, Treatments, Preventions),

    get_dict(disease_name, Explanation, Name),
    get_dict(disease_type, Explanation, Type),
    get_dict(required_symptoms, Explanation, Required),
    get_dict(unreported_symptoms, Explanation, Missing),

    nl,
    format('Possible disease: ~w~n', [Name]),
    format('Disease type: ~w~n', [Type]),
    format('Symptom coverage: ~d%~n', [Score]),

    nl,
    writeln('WHY THIS DISEASE WAS SUGGESTED:'),
    writeln('All required rule conditions were satisfied.'),

    writeln('Required symptoms:'),
    print_items(Required),

    writeln('Matched symptoms:'),
    print_items(Matched),

    writeln('Known symptoms not reported:'),
    print_items(Missing),

    nl,
    writeln('MANAGEMENT RECOMMENDATIONS:'),
    print_items(Treatments),

    nl,
    writeln('PREVENTION METHODS:'),
    print_items(Preventions),

    writeln('--------------------------------------------').

print_items([]) :-
    writeln('  None').

print_items([Item|Rest]) :-
    print_item(Item),
    forall(member(Other, Rest), print_item(Other)).

print_item(Item) :-
    readable_label(Item, Label),
    format('  - ~w~n', [Label]).
