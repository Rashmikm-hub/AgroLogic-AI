# AgroLogic AI - Semantic Knowledge Graph

## 1. Overview

The Knowledge Graph represents agricultural knowledge
as interconnected entities and semantic relationships.

It is automatically generated from the AgroLogic AI
RDF/OWL ontology, which is derived from the existing
Prolog knowledge base.

## 2. Architecture

Prolog Knowledge Base
    -> JSON Knowledge Export
    -> RDF/OWL Ontology
    -> Knowledge Graph Generator
    -> Graph JSON Data
    -> Knowledge Graph Explorer
    -> Interactive User Interface (planned)

## 3. Node Categories

| Category | Nodes |
|---|---:|
| Crop | 4 |
| Disease | 12 |
| Symptom | 42 |
| Treatment | 23 |
| Prevention | 24 |
| PathogenType | 4 |
| Total | 109 |

## 4. Semantic Relationships

| Relationship | Edges |
|---|---:|
| affectedBy | 12 |
| hasSymptom | 48 |
| hasTreatment | 24 |
| hasPrevention | 24 |
| hasPathogenType | 12 |
| Total | 120 |

The inverse affectsCrop relationship is omitted
from the visualization data to avoid redundant edges.

## 5. Graph Explorer Capabilities

- Entity lookup
- Case-insensitive node search
- Node category filtering
- Connected entity discovery
- Selected node details
- Crop-centered subgraphs
- Disease-centered subgraphs
- Shared symptom discovery
- Invalid input handling

## 6. Shared Symptom Discovery

The graph identifies six symptoms associated with
multiple diseases.

Tomato Early Blight and Potato Early Blight:

- Concentric ring spots
- Dark leaf spots
- Leaf yellowing

Tomato Late Blight and Potato Late Blight:

- Dark leaf lesions
- Water soaked leaf spots
- White leaf underside growth

These relationships support knowledge exploration
and future disease comparison functionality.

Shared symptoms alone do not confirm a diagnosis.

## 7. Demonstration Results

Complete knowledge graph:

- Nodes: 109
- Edges: 120

Rice crop subgraph:

- Nodes: 30
- Edges: 30

Rice Blast disease subgraph:

- Nodes: 11
- Edges: 10

## 8. Validation

Graph Generator: 12/12 checks passed.

Graph Explorer: 16/16 tests passed.

Total graph validation checks: 28/28 passed.

Validation covers graph structure, unique identifiers,
edge integrity, JSON serialization, search, filtering,
subgraph generation and invalid input handling.

## 9. Implementation Files

- knowledge_graph/graph_generator.py
- knowledge_graph/graph_explorer.py
- knowledge_graph/graph_data.json

## 10. Rebuilding and Testing

Run from the project root after regenerating
the ontology:

    python knowledge_graph/graph_generator.py

    python knowledge_graph/graph_explorer.py

The Python environment must have RDFLib installed.

## 11. Academic Significance

The knowledge graph demonstrates explicit semantic
relationships between agricultural entities.

It extends the rule-based expert system with
structured knowledge exploration and provides
a foundation for explainable visualization.

## 12. Limitations

The graph represents the existing knowledge base.

Graph validation does not establish agricultural
accuracy or clinical certainty of plant diagnoses.

The graph explorer is currently a Python engine.
Interactive graphical visualization and multilingual
labels are planned for the user interface stage.

The Prolog inference engine remains responsible
for rule-based disease diagnosis.
