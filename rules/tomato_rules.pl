% AgroLogic AI - Tomato Diagnosis Rules

:- module(tomato_rules, [tomato_rule/2]).

tomato_rule(tomato_early_blight, [
    concentric_ring_spots,
    dark_leaf_spots
]).

tomato_rule(tomato_late_blight, [
    water_soaked_leaf_spots,
    white_leaf_underside_growth
]).

tomato_rule(tomato_bacterial_wilt, [
    sudden_wilting,
    bacterial_ooze
]).
