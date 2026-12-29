"""AgroLogic AI - Knowledge Graph Explorer Engine."""

import json
from pathlib import Path
from collections import Counter

BASE = Path(__file__).resolve().parent


class KnowledgeGraphExplorer:

    def __init__(self, graph_path=None):

        with open(
            graph_path or BASE / "graph_data.json",
            encoding="utf-8"
        ) as file:
            self.data = json.load(file)

        self.nodes = self.data["nodes"]
        self.edges = self.data["edges"]

        self.node_index = {
            node["id"]: node
            for node in self.nodes
        }

    # --------------------------------------
    # Node lookup
    # --------------------------------------

    def find_node(self, identifier, node_type=None):

        matches = [
            node for node in self.nodes
            if node["identifier"] == identifier
            and (
                node_type is None
                or node["type"] == node_type
            )
        ]

        return matches[0] if len(matches) == 1 else None

    # --------------------------------------
    # Search nodes
    # --------------------------------------

    def search(self, query, node_type=None):

        query = query.strip().casefold()

        return [
            node for node in self.nodes
            if (
                query in node["label"].casefold()
                or query in node["identifier"].casefold()
            )
            and (
                node_type is None
                or node["type"] == node_type
            )
        ]

    # --------------------------------------
    # Filter by node category
    # --------------------------------------

    def filter_by_type(self, node_type):

        return [
            node for node in self.nodes
            if node["type"] == node_type
        ]

    # --------------------------------------
    # Find connected nodes
    # --------------------------------------

    def neighbors(self, node_id):

        if node_id not in self.node_index:
            return []

        results = []

        for edge in self.edges:

            if edge["source"] == node_id:

                results.append({
                    "node": self.node_index[edge["target"]],
                    "relationship": edge["relationship"],
                    "direction": "outgoing"
                })

            elif edge["target"] == node_id:

                results.append({
                    "node": self.node_index[edge["source"]],
                    "relationship": edge["relationship"],
                    "direction": "incoming"
                })

        return results

    # --------------------------------------
    # Selected node details
    # --------------------------------------

    def node_details(self, node_id):

        node = self.node_index.get(node_id)

        if node is None:
            return None

        connections = self.neighbors(node_id)

        return {
            **node,
            "connection_count": len(connections),
            "connections": connections
        }

    # --------------------------------------
    # Build selected subgraph
    # --------------------------------------

    def subgraph(self, node_ids):

        selected = set(node_ids)

        nodes = [
            node for node in self.nodes
            if node["id"] in selected
        ]

        edges = [
            edge for edge in self.edges
            if edge["source"] in selected
            and edge["target"] in selected
        ]

        return {
            "nodes": nodes,
            "edges": edges,
            "statistics": {
                "total_nodes": len(nodes),
                "total_edges": len(edges),
                "node_categories": dict(Counter(
                    node["type"] for node in nodes
                ))
            }
        }

    # --------------------------------------
    # Disease-centered graph
    # --------------------------------------

    def disease_subgraph(self, disease_id):

        disease = self.find_node(
            disease_id, "Disease"
        )

        if disease is None:
            return self.subgraph([])

        selected = {disease["id"]}

        for connection in self.neighbors(
            disease["id"]
        ):

            selected.add(
                connection["node"]["id"]
            )

        return self.subgraph(selected)

    # --------------------------------------
    # Crop-centered graph
    # --------------------------------------

    def crop_subgraph(self, crop_id):

        crop = self.find_node(crop_id, "Crop")

        if crop is None:
            return self.subgraph([])

        selected = {crop["id"]}

        for connection in self.neighbors(
            crop["id"]
        ):

            disease = connection["node"]

            if disease["type"] != "Disease":
                continue

            selected.add(disease["id"])

            for related in self.neighbors(
                disease["id"]
            ):

                selected.add(
                    related["node"]["id"]
                )

        return self.subgraph(selected)

    # --------------------------------------
    # Shared symptom discovery
    # --------------------------------------

    def shared_symptoms(self):

        results = []

        for symptom in self.filter_by_type(
            "Symptom"
        ):

            diseases = [
                connection["node"]
                for connection in self.neighbors(
                    symptom["id"]
                )
                if connection["node"]["type"]
                == "Disease"
                and connection["relationship"]
                == "hasSymptom"
            ]

            if len(diseases) > 1:

                results.append({
                    "symptom": symptom,
                    "diseases": diseases,
                    "disease_count": len(diseases)
                })

        return sorted(
            results,
            key=lambda item: (
                -item["disease_count"],
                item["symptom"]["label"]
            )
        )


if __name__ == "__main__":

    explorer = KnowledgeGraphExplorer()

    print("\n===== GRAPH EXPLORER DEMONSTRATION =====")

    print("\n[01] Search: Blast")

    for node in explorer.search("blast"):
        print(node["label"], "-", node["type"])

    print("\n[02] Rice Crop Subgraph")

    rice = explorer.crop_subgraph("rice")

    print("Nodes:", rice["statistics"]["total_nodes"])
    print("Edges:", rice["statistics"]["total_edges"])

    print("\n[03] Rice Blast Subgraph")

    blast = explorer.disease_subgraph("rice_blast")

    print("Nodes:", blast["statistics"]["total_nodes"])
    print("Edges:", blast["statistics"]["total_edges"])

    print("\n[04] Shared Symptoms")

    shared = explorer.shared_symptoms()

    for item in shared:

        print(
            item["symptom"]["label"],
            "-",
            item["disease_count"],
            "diseases"
        )

        for disease in item["diseases"]:
            print("   ", disease["identifier"])

    print("\n===== GRAPH EXPLORER VALIDATION =====")

    disease = explorer.find_node(
        "rice_blast", "Disease"
    )

    checks = [
        ("Node lookup", disease is not None),

        ("Disease search",
         len(explorer.search("blast", "Disease")) == 1),

        ("Case insensitive search",
         explorer.search("BLAST") ==
         explorer.search("blast")),

        ("Crop category filter",
         len(explorer.filter_by_type("Crop")) == 4),

        ("Disease category filter",
         len(explorer.filter_by_type("Disease")) == 12),

        ("Symptom category filter",
         len(explorer.filter_by_type("Symptom")) == 42),

        ("Disease connections",
         len(explorer.neighbors(disease["id"])) == 10),

        ("Disease node details",
         explorer.node_details(
             disease["id"]
         )["connection_count"] == 10),

        ("Disease subgraph nodes",
         blast["statistics"]["total_nodes"] == 11),

        ("Disease subgraph edges",
         blast["statistics"]["total_edges"] == 10),

        ("Rice disease coverage",
         rice["statistics"]["node_categories"]["Disease"]
         == 3),

        ("Shared symptom discovery",
         len(shared) == 6),

        ("Invalid node protection",
         explorer.node_details("unknown") is None),

        ("Invalid crop protection",
         explorer.crop_subgraph(
             "unknown"
         )["statistics"]["total_nodes"] == 0),

        ("Invalid disease protection",
         explorer.disease_subgraph(
             "unknown"
         )["statistics"]["total_nodes"] == 0),

        ("Unknown search protection",
         explorer.search("unknown_xyz") == [])
    ]

    for name, passed in checks:

        assert passed, f"FAIL: {name}"

        print(f"PASS: {name}")

    print("\nPASS: All 16 graph explorer tests completed.")

