# AgroLogic AI - Agricultural Domain Ontology

## 1. Overview

The Agricultural Domain Ontology extends the Prolog
expert system with semantic knowledge representation
using RDF, OWL and SPARQL.

The ontology is generated automatically from the
existing Prolog knowledge base.

## 2. Technologies

- SWI-Prolog
- Python
- RDFLib 7.6.0
- RDF
- OWL
- SPARQL
- Turtle
- RDF/XML

## 3. Ontology Classes

| Class | Individuals |
|---|---:|
| Crop | 4 |
| Disease | 12 |
| Symptom | 42 |
| Treatment | 23 |
| Prevention | 24 |
| PathogenType | 4 |
| Total | 109 |

## 4. Object Properties

| Property | Domain | Range |
|---|---|---|
| affectedBy | Crop | Disease |
| affectsCrop | Disease | Crop |
| hasSymptom | Disease | Symptom |
| hasTreatment | Disease | Treatment |
| hasPrevention | Disease | Prevention |
| hasPathogenType | Disease | PathogenType |

The affectedBy and affectsCrop properties are
defined as inverse properties.

## 5. Datatype Properties

- identifier
- scientificName
- cropCategory

## 6. Knowledge Generation Pipeline

Prolog Knowledge Base
    -> JSON Knowledge Export
    -> RDFLib Ontology Generator
    -> RDF Triples
    -> Turtle and OWL Files
    -> SPARQL Semantic Query Engine
    -> Knowledge Graph Visualization (planned)

## 7. Semantic Query Capabilities

- Retrieve diseases associated with a crop.
- Retrieve disease symptoms.
- Retrieve treatment recommendations.
- Retrieve prevention recommendations.
- Classify diseases by pathogen type.
- Discover diseases sharing common symptoms.
- Retrieve complete disease profiles.

## 8. Implementation Files

- ontology/knowledge_exporter.pl
- ontology/knowledge_data.json
- ontology/build_ontology.py
- ontology/agrologic.ttl
- ontology/agrologic.owl
- ontology/semantic_queries.py

## 9. Validation Results

- Ontology classes: 6
- Ontology individuals: 109
- RDF triples: 619
- Crop-disease associations: 12
- Symptom associations: 48
- Treatment associations: 24
- Prevention associations: 24
- Pathogen associations: 12

Structural and serialization validation: 10/10 passed.

Semantic query validation: 12/12 passed.

## 10. Benefits

The ontology provides a machine-readable representation
of agricultural knowledge and supports semantic
relationships, reusable knowledge and structured queries.

It also provides a foundation for interactive knowledge
graph visualization and disease comparison.

## 11. Limitations

The ontology is an educational prototype.

Structural validation does not establish agricultural
accuracy or full OWL logical consistency.

SPARQL queries retrieve represented knowledge and
do not constitute a general-purpose OWL reasoner.

Professional agricultural validation is required
before real-world deployment.

## 12. Rebuilding the Ontology

From the project root:

    swipl -q -s ontology/knowledge_exporter.pl -g "export_knowledge('ontology/knowledge_data.json'),halt."

    python ontology/build_ontology.py

    python ontology/semantic_queries.py

The Python environment must have RDFLib installed.

Regenerate the ontology whenever the Prolog knowledge
base changes.
