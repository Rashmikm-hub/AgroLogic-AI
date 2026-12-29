"""AgroLogic AI - Agricultural Domain Ontology."""

import json
import hashlib
from pathlib import Path

from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, OWL, XSD


BASE = Path(__file__).resolve().parent

AGRO = Namespace("https://example.org/agrologic-ai#")

graph = Graph()

graph.bind("agro", AGRO)
graph.bind("owl", OWL)
graph.bind("rdf", RDF)
graph.bind("rdfs", RDFS)
graph.bind("xsd", XSD)

ontology = URIRef("https://example.org/agrologic-ai")

graph.add((ontology, RDF.type, OWL.Ontology))
graph.add((ontology, RDFS.label, Literal("AgroLogic AI Ontology")))
graph.add((ontology, OWL.versionInfo, Literal("1.0.0")))

graph.add((
    ontology,
    RDFS.comment,
    Literal(
        "Educational agricultural advisory ontology. "
        "Disease rules and recommendations require "
        "agricultural validation before field deployment."
    )
))

# ------------------------------------------
# 1. Ontology Classes
# ------------------------------------------

classes = [
    "Crop",
    "Disease",
    "Symptom",
    "Treatment",
    "Prevention",
    "PathogenType"
]

for name in classes:
    graph.add((AGRO[name], RDF.type, OWL.Class))
    graph.add((AGRO[name], RDFS.label, Literal(name)))

# ------------------------------------------
# 2. Object Properties
# ------------------------------------------

object_properties = [
    ("affectedBy", "Crop", "Disease"),
    ("affectsCrop", "Disease", "Crop"),
    ("hasSymptom", "Disease", "Symptom"),
    ("hasTreatment", "Disease", "Treatment"),
    ("hasPrevention", "Disease", "Prevention"),
    ("hasPathogenType", "Disease", "PathogenType")
]

for prop, domain, range_class in object_properties:
    graph.add((AGRO[prop], RDF.type, OWL.ObjectProperty))
    graph.add((AGRO[prop], RDFS.domain, AGRO[domain]))
    graph.add((AGRO[prop], RDFS.range, AGRO[range_class]))

graph.add((
    AGRO.affectedBy,
    OWL.inverseOf,
    AGRO.affectsCrop
))

# ------------------------------------------
# 3. Datatype Properties
# ------------------------------------------

datatype_properties = [
    ("scientificName", "Crop"),
    ("cropCategory", "Crop"),
    ("identifier", None)
]

for prop, domain in datatype_properties:
    graph.add((AGRO[prop], RDF.type, OWL.DatatypeProperty))
    graph.add((AGRO[prop], RDFS.range, XSD.string))

    if domain:
        graph.add((AGRO[prop], RDFS.domain, AGRO[domain]))

# ------------------------------------------
# 4. Individual Generator
# ------------------------------------------

def individual(class_name, identifier, label):

    node = AGRO[f"{class_name.lower()}_{identifier}"]

    graph.add((node, RDF.type, OWL.NamedIndividual))
    graph.add((node, RDF.type, AGRO[class_name]))
    graph.add((node, RDFS.label, Literal(label, lang="en")))
    graph.add((node, AGRO.identifier, Literal(identifier)))

    return node


def stable_id(text):
    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()


# ------------------------------------------
# 5. Import Prolog Knowledge
# ------------------------------------------

with open(
    BASE / "knowledge_data.json",
    encoding="utf-8-sig"
) as file:
    data = json.load(file)

crop_nodes = {}

for crop in data["crops"]:

    node = individual(
        "Crop",
        crop["id"],
        crop["name"]
    )

    crop_nodes[crop["id"]] = node

    graph.add((
        node,
        AGRO.scientificName,
        Literal(crop["scientific_name"])
    ))

    graph.add((
        node,
        AGRO.cropCategory,
        Literal(crop["category"])
    ))

# ------------------------------------------
# 6. Disease Relationships
# ------------------------------------------

for disease in data["diseases"]:

    disease_node = individual(
        "Disease",
        disease["id"],
        disease["name"]
    )

    crop_node = crop_nodes[disease["crop"]]

    graph.add((
        crop_node,
        AGRO.affectedBy,
        disease_node
    ))

    graph.add((
        disease_node,
        AGRO.affectsCrop,
        crop_node
    ))

    pathogen = individual(
        "PathogenType",
        disease["type"],
        disease["type"].title()
    )

    graph.add((
        disease_node,
        AGRO.hasPathogenType,
        pathogen
    ))

    for symptom in disease["symptoms"]:

        symptom_node = individual(
            "Symptom",
            symptom,
            symptom.replace("_", " ").title()
        )

        graph.add((
            disease_node,
            AGRO.hasSymptom,
            symptom_node
        ))

    for treatment in disease["treatments"]:

        treatment_node = individual(
            "Treatment",
            stable_id(treatment),
            treatment
        )

        graph.add((
            disease_node,
            AGRO.hasTreatment,
            treatment_node
        ))

    for prevention in disease["prevention"]:

        prevention_node = individual(
            "Prevention",
            stable_id(prevention),
            prevention
        )

        graph.add((
            disease_node,
            AGRO.hasPrevention,
            prevention_node
        ))

# ------------------------------------------
# 7. Export Ontology
# ------------------------------------------

graph.serialize(
    destination=str(BASE / "agrologic.ttl"),
    format="turtle"
)

graph.serialize(
    destination=str(BASE / "agrologic.owl"),
    format="xml"
)

# ------------------------------------------
# 8. Ontology Validation
# ------------------------------------------

print("\n===== ONTOLOGY VALIDATION =====")

for name in classes:

    count = len(set(
        graph.subjects(RDF.type, AGRO[name])
    ))

    print(f"{name} individuals: {count}")

checks = [
    ("Ontology classes", len(set(
        graph.subjects(RDF.type, OWL.Class))), 6),

    ("Crop individuals", len(set(
        graph.subjects(RDF.type, AGRO.Crop))), 4),

    ("Disease individuals", len(set(
        graph.subjects(RDF.type, AGRO.Disease))), 12),

    ("Crop-Disease relationships", len(list(
        graph.triples((None, AGRO.affectedBy, None)))), 12),

    ("Symptom relationships", len(list(
        graph.triples((None, AGRO.hasSymptom, None)))), 48),

    ("Treatment relationships", len(list(
        graph.triples((None, AGRO.hasTreatment, None)))), 24),

    ("Prevention relationships", len(list(
        graph.triples((None, AGRO.hasPrevention, None)))), 24),

    ("Pathogen relationships", len(list(
        graph.triples((None, AGRO.hasPathogenType, None)))), 12)
]

for name, actual, expected in checks:

    if actual != expected:
        raise AssertionError(
            f"{name}: expected {expected}, got {actual}"
        )

    print(f"PASS: {name} = {actual}")

for filename, file_format in [
    ("agrologic.ttl", "turtle"),
    ("agrologic.owl", "xml")
]:

    loaded = Graph()
    loaded.parse(str(BASE / filename), format=file_format)

    assert set(loaded) == set(graph), filename

    print(f"PASS: {filename} round-trip validation")

print(f"\nTotal RDF triples: {len(graph)}")
print("PASS: Ontology structural validation completed.")

