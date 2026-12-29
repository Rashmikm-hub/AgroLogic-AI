"""AgroLogic AI - SPARQL Semantic Query Engine."""

from pathlib import Path

from rdflib import Graph, Namespace

BASE = Path(__file__).resolve().parent

AGRO = Namespace("https://example.org/agrologic-ai#")

PREFIXES = """
PREFIX agro: <https://example.org/agrologic-ai#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
"""


class SemanticQueryEngine:

    def __init__(self, ontology_path=None):

        self.graph = Graph()

        self.graph.parse(
            str(ontology_path or BASE / "agrologic.ttl"),
            format="turtle"
        )

    def execute(self, query, bindings=None):

        result = self.graph.query(
            PREFIXES + query,
            initBindings=bindings or {}
        )

        return [
            {
                str(key): str(value)
                for key, value in row.asdict().items()
            }
            for row in result
        ]

    # --------------------------------------
    # Crop disease search
    # --------------------------------------

    def crop_diseases(self, crop_id):

        return self.execute("""
            SELECT DISTINCT ?id ?name
            WHERE {
                ?crop agro:affectedBy ?disease .
                ?disease agro:identifier ?id ;
                         rdfs:label ?name .
            }
            ORDER BY ?name
        """, {
            "crop": AGRO[f"crop_{crop_id}"]
        })

    # --------------------------------------
    # Disease symptoms
    # --------------------------------------

    def disease_symptoms(self, disease_id):

        return self.execute("""
            SELECT DISTINCT ?id ?name
            WHERE {
                ?disease agro:hasSymptom ?symptom .
                ?symptom agro:identifier ?id ;
                         rdfs:label ?name .
            }
            ORDER BY ?name
        """, {
            "disease": AGRO[f"disease_{disease_id}"]
        })

    # --------------------------------------
    # Disease treatments
    # --------------------------------------

    def disease_treatments(self, disease_id):

        return self.execute("""
            SELECT DISTINCT ?name
            WHERE {
                ?disease agro:hasTreatment ?treatment .
                ?treatment rdfs:label ?name .
            }
            ORDER BY ?name
        """, {
            "disease": AGRO[f"disease_{disease_id}"]
        })

    # --------------------------------------
    # Disease prevention
    # --------------------------------------

    def disease_prevention(self, disease_id):

        return self.execute("""
            SELECT DISTINCT ?name
            WHERE {
                ?disease agro:hasPrevention ?prevention .
                ?prevention rdfs:label ?name .
            }
            ORDER BY ?name
        """, {
            "disease": AGRO[f"disease_{disease_id}"]
        })

    # --------------------------------------
    # Pathogen classification
    # --------------------------------------

    def diseases_by_pathogen(self, pathogen_type):

        return self.execute("""
            SELECT DISTINCT ?id ?name
            WHERE {
                ?disease agro:hasPathogenType ?pathogen ;
                         agro:identifier ?id ;
                         rdfs:label ?name .
            }
            ORDER BY ?name
        """, {
            "pathogen": AGRO[f"pathogentype_{pathogen_type}"]
        })

    # --------------------------------------
    # Shared symptom discovery
    # --------------------------------------

    def diseases_by_symptom(self, symptom_id):

        return self.execute("""
            SELECT DISTINCT ?id ?name ?crop_name
            WHERE {
                ?disease agro:hasSymptom ?symptom ;
                         agro:identifier ?id ;
                         rdfs:label ?name ;
                         agro:affectsCrop ?crop .

                ?crop rdfs:label ?crop_name .
            }
            ORDER BY ?name
        """, {
            "symptom": AGRO[f"symptom_{symptom_id}"]
        })

    # --------------------------------------
    # Complete disease profile
    # --------------------------------------

    def disease_profile(self, disease_id):

        metadata = self.execute("""
            SELECT DISTINCT ?name ?crop_name ?pathogen_name
            WHERE {
                ?disease rdfs:label ?name ;
                         agro:affectsCrop ?crop ;
                         agro:hasPathogenType ?pathogen .

                ?crop rdfs:label ?crop_name .
                ?pathogen rdfs:label ?pathogen_name .
            }
        """, {
            "disease": AGRO[f"disease_{disease_id}"]
        })

        if not metadata:
            return None

        return {
            "id": disease_id,
            **metadata[0],
            "symptoms": self.disease_symptoms(disease_id),
            "treatments": self.disease_treatments(disease_id),
            "prevention": self.disease_prevention(disease_id)
        }


if __name__ == "__main__":

    engine = SemanticQueryEngine()

    print("\n===== SPARQL QUERY DEMONSTRATION =====")

    print("\n[01] Rice Diseases")

    for row in engine.crop_diseases("rice"):
        print(row["name"])

    print("\n[02] Rice Blast Symptoms")

    for row in engine.disease_symptoms("rice_blast"):
        print(row["name"])

    print("\n[03] Rice Blast Treatments")

    for row in engine.disease_treatments("rice_blast"):
        print(row["name"])

    print("\n[04] Rice Blast Prevention")

    for row in engine.disease_prevention("rice_blast"):
        print(row["name"])

    print("\n[05] Fungal Diseases")

    for row in engine.diseases_by_pathogen("fungal"):
        print(row["name"])

    print("\n[06] Diseases Sharing Concentric Ring Spots")

    for row in engine.diseases_by_symptom(
        "concentric_ring_spots"
    ):
        print(row["name"], "-", row["crop_name"])

    print("\n===== SEMANTIC QUERY VALIDATION =====")

    checks = [
        ("Rice diseases",
         len(engine.crop_diseases("rice")), 3),

        ("Tomato diseases",
         len(engine.crop_diseases("tomato")), 3),

        ("Chilli diseases",
         len(engine.crop_diseases("chilli")), 3),

        ("Potato diseases",
         len(engine.crop_diseases("potato")), 3),

        ("Rice Blast symptoms",
         len(engine.disease_symptoms("rice_blast")), 4),

        ("Rice Blast treatments",
         len(engine.disease_treatments("rice_blast")), 2),

        ("Rice Blast prevention",
         len(engine.disease_prevention("rice_blast")), 2),

        ("Fungal diseases",
         len(engine.diseases_by_pathogen("fungal")), 6),

        ("Shared symptoms",
         len(engine.diseases_by_symptom(
             "concentric_ring_spots")), 2),

        ("Invalid crop",
         len(engine.crop_diseases("unknown")), 0)
    ]

    for name, actual, expected in checks:

        assert actual == expected, (
            f"{name}: expected {expected}, got {actual}"
        )

        print(f"PASS: {name}")

    profile = engine.disease_profile("rice_blast")

    assert profile is not None
    assert len(profile["symptoms"]) == 4
    assert len(profile["treatments"]) == 2
    assert len(profile["prevention"]) == 2

    print("PASS: Complete disease profile")

    assert engine.disease_profile("unknown") is None

    print("PASS: Invalid disease protection")

    print("\nPASS: All 12 semantic query tests completed.")

