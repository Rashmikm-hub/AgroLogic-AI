% AgroLogic AI - Rice Diagnosis Rules

:- module(rice_rules, [rice_rule/2]).

rice_rule(rice_blast, [
    spindle_shaped_lesions,
    grey_lesion_centres
]).

rice_rule(rice_bacterial_leaf_blight, [
    water_soaked_leaf_margins,
    yellow_leaf_streaks
]).

rice_rule(rice_brown_spot, [
    circular_brown_spots,
    dark_lesion_margins
]).
