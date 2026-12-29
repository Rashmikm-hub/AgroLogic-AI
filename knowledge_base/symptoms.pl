% AgroLogic AI - Symptom Knowledge Base
% CCS2582 Knowledge Representation - Group 02

:- module(symptoms, [symptom/2]).

% Rice Blast
symptom(rice_blast, spindle_shaped_lesions).
symptom(rice_blast, grey_lesion_centres).
symptom(rice_blast, brown_lesion_margins).
symptom(rice_blast, neck_rot).

% Rice Bacterial Leaf Blight
symptom(rice_bacterial_leaf_blight, water_soaked_leaf_margins).
symptom(rice_bacterial_leaf_blight, yellow_leaf_streaks).
symptom(rice_bacterial_leaf_blight, leaf_tip_drying).
symptom(rice_bacterial_leaf_blight, seedling_wilting).

% Rice Brown Spot
symptom(rice_brown_spot, circular_brown_spots).
symptom(rice_brown_spot, oval_leaf_lesions).
symptom(rice_brown_spot, dark_lesion_margins).
symptom(rice_brown_spot, grain_discoloration).

% Tomato Early Blight
symptom(tomato_early_blight, concentric_ring_spots).
symptom(tomato_early_blight, dark_leaf_spots).
symptom(tomato_early_blight, leaf_yellowing).
symptom(tomato_early_blight, stem_lesions).

% Tomato Late Blight
symptom(tomato_late_blight, water_soaked_leaf_spots).
symptom(tomato_late_blight, dark_leaf_lesions).
symptom(tomato_late_blight, white_leaf_underside_growth).
symptom(tomato_late_blight, brown_fruit_lesions).

% Tomato Bacterial Wilt
symptom(tomato_bacterial_wilt, sudden_wilting).
symptom(tomato_bacterial_wilt, permanent_wilting).
symptom(tomato_bacterial_wilt, bacterial_ooze).
symptom(tomato_bacterial_wilt, vascular_discoloration).

% Chilli Anthracnose
symptom(chilli_anthracnose, sunken_fruit_lesions).
symptom(chilli_anthracnose, circular_fruit_spots).
symptom(chilli_anthracnose, dark_fruit_lesions).
symptom(chilli_anthracnose, fruit_rot).

% Chilli Viral Leaf Curl
symptom(chilli_leaf_curl, leaf_curling).
symptom(chilli_leaf_curl, leaf_puckering).
symptom(chilli_leaf_curl, reduced_leaf_size).
symptom(chilli_leaf_curl, stunted_growth).

% Chilli Powdery Mildew
symptom(chilli_powdery_mildew, white_powdery_growth).
symptom(chilli_powdery_mildew, yellow_leaf_patches).
symptom(chilli_powdery_mildew, brown_leaf_patches).
symptom(chilli_powdery_mildew, premature_leaf_drop).

% Potato Early Blight
symptom(potato_early_blight, concentric_ring_spots).
symptom(potato_early_blight, dark_leaf_spots).
symptom(potato_early_blight, leaf_yellowing).
symptom(potato_early_blight, older_leaf_damage).

% Potato Late Blight
symptom(potato_late_blight, water_soaked_leaf_spots).
symptom(potato_late_blight, dark_leaf_lesions).
symptom(potato_late_blight, white_leaf_underside_growth).
symptom(potato_late_blight, brown_tuber_rot).

% Potato Common Scab
symptom(potato_common_scab, corky_tuber_lesions).
symptom(potato_common_scab, rough_tuber_surface).
symptom(potato_common_scab, raised_tuber_scabs).
symptom(potato_common_scab, pitted_tuber_scabs).
