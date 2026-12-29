% AgroLogic AI - Chilli Diagnosis Rules

:- module(chilli_rules, [chilli_rule/2]).

chilli_rule(chilli_anthracnose, [
    sunken_fruit_lesions,
    circular_fruit_spots
]).

chilli_rule(chilli_leaf_curl, [
    leaf_curling,
    stunted_growth
]).

chilli_rule(chilli_powdery_mildew, [
    white_powdery_growth,
    yellow_leaf_patches
]).
