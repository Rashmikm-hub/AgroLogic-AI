import json
import hashlib

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_json(relative_path):

    return json.loads(
        (ROOT / relative_path).read_text(
            encoding="utf-8-sig"
        )
    )


def build_guide():

    kb = load_json("ontology/knowledge_data.json")

    registry = load_json(
        "visual_guide/image_registry.json"
    )

    descriptions = load_json(
        "visual_guide/symptom_descriptions.json"
    )

    translations = {
        "en": load_json(
            "localization/translations/en.json"
        ),
        "si": load_json(
            "localization/translations/si.json"
        )
    }

    image_index = {
        (item["entity_type"], item["entity_id"]): item
        for item in registry["images"]
    }

    def bilingual(category, key):

        return {
            lang: translations[lang][category][key]
            for lang in ("en", "si")
        }

    def get_image(entity_type, entity_id):

        record = image_index[(entity_type, entity_id)]

        relative = record.get("local_path")

        if not relative:
            return None

        path = (ROOT / relative).resolve()

        if not path.is_relative_to(ROOT):
            raise ValueError(
                f"Unsafe image path: {relative}"
            )

        if not path.is_file():
            raise FileNotFoundError(relative)

        data = path.read_bytes()

        checksum = hashlib.sha256(data).hexdigest()

        if checksum != record.get("sha256"):
            raise ValueError(
                f"Image integrity failure: {entity_id}"
            )

        return {
            "local_path": relative,
            "author": record["author"],
            "source_url": record["source_url"],
            "license": record["license"],
            "license_url": record["license_url"],
            "caption": record["caption"],
            "width": record.get("width"),
            "height": record.get("height"),
            "verification_status":
                record["verification_status"],
            "educational_reference": True
        }

    crops = []
    diseases = []
    symptoms = []

    # Build crop profiles.

    for crop in kb["crops"]:

        crop_id = crop["id"]

        related = [
            disease["id"]
            for disease in kb["diseases"]
            if image_index[
                ("disease", disease["id"])
            ]["crop_id"] == crop_id
        ]

        crops.append({
            "id": crop_id,
            "name": bilingual("crops", crop_id),
            "diseases": related,
            "image": get_image("crop", crop_id)
        })

    # Build disease profiles.

    for disease in kb["diseases"]:

        disease_id = disease["id"]

        crop_id = image_index[
            ("disease", disease_id)
        ]["crop_id"]

        diseases.append({
            "id": disease_id,
            "crop_id": crop_id,
            "name": bilingual(
                "diseases", disease_id
            ),
            "symptoms": disease["symptoms"],
            "image": get_image(
                "disease", disease_id
            )
        })

    # Build individual symptom profiles.

    symptom_ids = sorted({
        symptom
        for disease in kb["diseases"]
        for symptom in disease["symptoms"]
    })

    for symptom_id in symptom_ids:

        related = [
            disease["id"]
            for disease in kb["diseases"]
            if symptom_id in disease["symptoms"]
        ]

        related_crops = sorted({
            image_index[
                ("disease", disease_id)
            ]["crop_id"]
            for disease_id in related
        })

        symptoms.append({
            "id": symptom_id,
            "name": bilingual(
                "symptoms", symptom_id
            ),
            "description":
                descriptions[symptom_id],
            "related_diseases": related,
            "related_crops": related_crops,
            "image": get_image(
                "symptom", symptom_id
            )
        })

    all_entries = crops + diseases + symptoms

    available_images = sum(
        item["image"] is not None
        for item in all_entries
    )

    guide = {
        "system": "AgroLogic AI",
        "schema_version": "1.0.0",
        "languages": ["en", "si"],
        "educational_only": True,
        "statistics": {
            "crops": len(crops),
            "diseases": len(diseases),
            "symptoms": len(symptoms),
            "image_slots": len(all_entries),
            "available_images": available_images,
            "missing_images":
                len(all_entries) - available_images
        },
        "crops": crops,
        "diseases": diseases,
        "symptoms": symptoms
    }

    checks = [
        ("Crop coverage", len(crops) == 4),
        ("Disease coverage", len(diseases) == 12),
        ("Symptom coverage", len(symptoms) == 42),
        ("Image registry coverage", len(all_entries) == 58),
        ("Crop photos", all(c["image"] for c in crops)),
        ("Disease photos", all(d["image"] for d in diseases)),
        ("Available images", available_images == 16),
        ("Bilingual names", all(
            set(item["name"]) == {"en", "si"}
            for item in all_entries
        )),
        ("Bilingual descriptions", all(
            set(item["description"]) == {"en", "si"}
            for item in symptoms
        )),
        ("Valid crop associations", all(
            d["crop_id"] in {c["id"] for c in crops}
            for d in diseases
        ))
    ]

    print("\n===== VISUAL GUIDE VALIDATION =====")

    for name, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'}: {name}")

    if not all(passed for _, passed in checks):
        raise RuntimeError(
            "Visual guide validation failed"
        )

    output = ROOT / "visual_guide/guide_data.json"

    output.write_text(
        json.dumps(
            guide,
            ensure_ascii=False,
            indent=2
        ) + "\n",
        encoding="utf-8"
    )

    print("\n===== VISUAL GUIDE STATISTICS =====")

    for key, value in guide["statistics"].items():
        print(f"{key}: {value}")

    print("\nCREATED: visual_guide/guide_data.json")

    print(
        f"PASS: {len(checks)}/{len(checks)} validation checks"
    )

    return guide


if __name__ == "__main__":
    build_guide()
