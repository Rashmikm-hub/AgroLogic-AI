% ==========================================================
% AgroLogic AI - Intelligent Crop Disease Advisory System
% Module: CCS2582 Knowledge Representation
% Group: 02
% File: knowledge_base/diseases.pl
% ==========================================================

:- module(diseases, [
    disease/2,
    disease_name/2,
    disease_type/2
]).

% Crop-disease relationships

disease(rice, rice_blast).
disease(rice, rice_bacterial_leaf_blight).
disease(rice, rice_brown_spot).

disease(tomato, tomato_early_blight).
disease(tomato, tomato_late_blight).
disease(tomato, tomato_bacterial_wilt).

disease(chilli, chilli_anthracnose).
disease(chilli, chilli_leaf_curl).
disease(chilli, chilli_powdery_mildew).

disease(potato, potato_early_blight).
disease(potato, potato_late_blight).
disease(potato, potato_common_scab).

% Human-readable disease names

disease_name(rice_blast, 'Rice Blast').
disease_name(rice_bacterial_leaf_blight, 'Bacterial Leaf Blight').
disease_name(rice_brown_spot, 'Brown Spot').

disease_name(tomato_early_blight, 'Early Blight').
disease_name(tomato_late_blight, 'Late Blight').
disease_name(tomato_bacterial_wilt, 'Bacterial Wilt').

disease_name(chilli_anthracnose, 'Anthracnose').
disease_name(chilli_leaf_curl, 'Viral Leaf Curl').
disease_name(chilli_powdery_mildew, 'Powdery Mildew').

disease_name(potato_early_blight, 'Early Blight').
disease_name(potato_late_blight, 'Late Blight').
disease_name(potato_common_scab, 'Common Scab').

% Disease classification

disease_type(rice_blast, fungal).
disease_type(rice_bacterial_leaf_blight, bacterial).
disease_type(rice_brown_spot, fungal).

disease_type(tomato_early_blight, fungal).
disease_type(tomato_late_blight, oomycete).
disease_type(tomato_bacterial_wilt, bacterial).

disease_type(chilli_anthracnose, fungal).
disease_type(chilli_leaf_curl, viral).
disease_type(chilli_powdery_mildew, fungal).

disease_type(potato_early_blight, fungal).
disease_type(potato_late_blight, oomycete).
disease_type(potato_common_scab, bacterial).

% ==========================================================
% End of disease knowledge base
% ==========================================================
