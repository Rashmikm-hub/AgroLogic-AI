
% ==========================================================
% AgroLogic AI - Intelligent Crop Disease Advisory System
% Module: CCS2582 Knowledge Representation
% Group: 02
% File: knowledge_base/crops.pl
% Purpose: Represent crop-related domain knowledge
% ==========================================================

:- module(crops, [
    crop/1,
    crop_name/2,
    crop_category/2,
    scientific_name/2
]).

% ----------------------------------------------------------
% Crop facts
% ----------------------------------------------------------

crop(rice).
crop(tomato).
crop(chilli).
crop(potato).

% ----------------------------------------------------------
% Human-readable crop names
% ----------------------------------------------------------

crop_name(rice, 'Rice').
crop_name(tomato, 'Tomato').
crop_name(chilli, 'Chilli').
crop_name(potato, 'Potato').

% ----------------------------------------------------------
% Crop classification
% ----------------------------------------------------------

crop_category(rice, cereal).
crop_category(tomato, vegetable).
crop_category(chilli, vegetable).
crop_category(potato, tuber).

% ----------------------------------------------------------
% Scientific names
% ----------------------------------------------------------

scientific_name(rice, 'Oryza sativa').
scientific_name(tomato, 'Solanum lycopersicum').
scientific_name(chilli, 'Capsicum annuum').
scientific_name(potato, 'Solanum tuberosum').

% ==========================================================
% End of crop knowledge base
% ==========================================================
