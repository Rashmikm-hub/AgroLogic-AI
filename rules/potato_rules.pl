% AgroLogic AI - Potato Diagnosis Rules

:- module(potato_rules, [potato_rule/2]).

potato_rule(potato_early_blight, [
    concentric_ring_spots,
    older_leaf_damage
]).

potato_rule(potato_late_blight, [
    water_soaked_leaf_spots,
    white_leaf_underside_growth
]).

potato_rule(potato_common_scab, [
    corky_tuber_lesions,
    rough_tuber_surface
]).
