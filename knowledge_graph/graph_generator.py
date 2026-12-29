"""AgroLogic AI - Ontology-driven Knowledge Graph."""

import json
from collections import Counter
from pathlib import Path

from rdflib import Graph, Namespace
from rdflib.namespace import RDF, RDFS


BASE = Path(__file__).resolve().parent
ROOT = BASE.parent

AGRO = Namespace("https://example.org/agrologic-ai#")

NODE_TYPES = {
    "Crop": {
        "color": "#22c55e",
        "size": 35
    },
    "Disease": {
        "color": "#ef4444",
        "size": 28
    },
    "Symptom": {
        "color": "#f59e0b",
        "size": 18
    },
    "Treatment": {
        "color": "#3b82f6",
        "size": 18
    },
    "Prevention": {
        "color": "#06b6d4",
        "size": 18
    },
    "PathogenType": {
        "color": "#a855f7",
        "size": 24
    }
}

RELATIONSHIPS = {
    "affectedBy": "Affected by",
    "hasSymptom": "Has symptom",
    "hasTreatment": "Has treatment",
    "hasPrevention": "Has prevention",
    "hasPathogenType": "Has pathogen type"
}


class KnowledgeGraphGenerator:

    def __init__(self, ontology_path=None):

        self.graph = Graph()

        self.graph.parse(
            str(
                ontology_path
                or ROOT / "ontology" / "agrologic.ttl"
            ),
            format="turtle"
        )

    # --------------------------------------
    # Generate nodes
    # --------------------------------------

    def generate_nodes(self):

        nodes = []

        for category, style in NODE_TYPES.items():

            subjects = sorted(
                set(self.graph.subjects(
                    RDF.type,
                    AGRO[category]
                )),
                key=str
            )

            for subject in subjects:

                label = self.graph.value(
                    subject,
                    RDFS.label
                )

                identifier = self.graph.value(
                    subject,
                    AGRO.identifier
                )

                node = {
                    "id": str(subject),
                    "identifier": str(identifier),
                    "label": str(label),
                    "type": category,
                    "color": style["color"],
                    "size": style["size"]
                }

                if category == "Crop":

                    node["scientific_name"] = str(
                        self.graph.value(
                            subject,
                            AGRO.scientificName
                        )
                    )

                    node["crop_category"] = str(
                        self.graph.value(
                            subject,
                            AGRO.cropCategory
                        )
                    )

                nodes.append(node)

        return nodes

    # --------------------------------------
    # Generate semantic relationships
    # --------------------------------------

    def generate_edges(self):

        edges = []

        for relation, label in RELATIONSHIPS.items():

            triples = sorted(
                self.graph.triples(
                    (None, AGRO[relation], None)
                ),
                key=lambda triple: (
                    str(triple[0]),
                    str(triple[2])
                )
            )

            for source, predicate, target in triples:

                edges.append({
                    "id": (
                        f"{source}|{relation}|{target}"
                    ),
                    "source": str(source),
                    "target": str(target),
                    "relationship": relation,
                    "label": label
                })

        return edges

    # --------------------------------------
    # Generate graph statistics
    # --------------------------------------

    def generate_statistics(self, nodes, edges):

        node_counts = Counter(
            node["type"] for node in nodes
        )

        edge_counts = Counter(
            edge["relationship"] for edge in edges
        )

        return {
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "node_categories": dict(node_counts),
            "relationship_categories": dict(edge_counts)
        }

    # --------------------------------------
    # Build complete knowledge graph
    # --------------------------------------

    def build(self):

        nodes = self.generate_nodes()
        edges = self.generate_edges()

        node_ids = {
            node["id"] for node in nodes
        }

        assert len(node_ids) == len(nodes), (
            "Duplicate node identifiers"
        )

        assert len({
            edge["id"] for edge in edges
        }) == len(edges), "Duplicate edge identifiers"

        for edge in edges:

            assert edge["source"] in node_ids
            assert edge["target"] in node_ids

        return {
            "name": "AgroLogic AI Knowledge Graph",
            "version": "1.0.0",
            "nodes": nodes,
            "edges": edges,
            "statistics": self.generate_statistics(
                nodes,
                edges
            )
        }

    # --------------------------------------
    # Export graph JSON
    # --------------------------------------

    def export(self, path=None):

        output = Path(
            path or BASE / "graph_data.json"
        )

        data = self.build()

        with open(
            output,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=2,
                ensure_ascii=False
            )

        return data


if __name__ == "__main__":

    generator = KnowledgeGraphGenerator()

    data = generator.export()

    stats = data["statistics"]

    print("\n===== KNOWLEDGE GRAPH STATISTICS =====")

    print("Total Nodes:", stats["total_nodes"])
    print("Total Edges:", stats["total_edges"])

    print("\nNode Categories:")

    for category, count in stats[
        "node_categories"
    ].items():

        print(f"  {category}: {count}")

    print("\nRelationship Categories:")

    for category, count in stats[
        "relationship_categories"
    ].items():

        print(f"  {category}: {count}")

    print("\n===== GRAPH VALIDATION =====")

    checks = [
        ("Total nodes", stats["total_nodes"], 109),
        ("Total edges", stats["total_edges"], 120),

        ("Crop nodes",
         stats["node_categories"]["Crop"], 4),

        ("Disease nodes",
         stats["node_categories"]["Disease"], 12),

        ("Symptom nodes",
         stats["node_categories"]["Symptom"], 42),

        ("Treatment nodes",
         stats["node_categories"]["Treatment"], 23),

        ("Prevention nodes",
         stats["node_categories"]["Prevention"], 24),

        ("Pathogen nodes",
         stats["node_categories"]["PathogenType"], 4)
    ]

    for name, actual, expected in checks:

        assert actual == expected, (
            f"{name}: expected {expected}, got {actual}"
        )

        print(f"PASS: {name}")

    print("PASS: Unique node identifiers")
    print("PASS: Unique edge identifiers")
    print("PASS: All edge endpoints exist")

    with open(
        BASE / "graph_data.json",
        encoding="utf-8"
    ) as file:

        saved = json.load(file)

    assert saved == data

    print("PASS: JSON round-trip validation")

    print("\nPASS: All 12 graph validation checks completed.")

