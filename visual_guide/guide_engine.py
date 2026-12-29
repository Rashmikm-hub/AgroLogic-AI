import json

from pathlib import Path
from copy import deepcopy


class VisualGuide:

    SUPPORTED_LANGUAGES = ("en", "si")

    def __init__(self, language="en", data_path=None):

        root = Path(__file__).resolve().parents[1]

        self.data_path = (
            Path(data_path)
            if data_path
            else root / "visual_guide/guide_data.json"
        )

        self.data = json.loads(
            self.data_path.read_text(
                encoding="utf-8-sig"
            )
        )

        self.crops = {
            item["id"]: item
            for item in self.data["crops"]
        }

        self.diseases = {
            item["id"]: item
            for item in self.data["diseases"]
        }

        self.symptoms = {
            item["id"]: item
            for item in self.data["symptoms"]
        }

        self.set_language(language)

    def set_language(self, language):

        if language not in self.SUPPORTED_LANGUAGES:
            raise ValueError(
                f"Unsupported language: {language}"
            )

        self.language = language

    def get_language(self):

        return self.language

    def available_languages(self):

        return list(self.SUPPORTED_LANGUAGES)

    def _translate(self, value):

        if isinstance(value, dict):

            return value.get(
                self.language,
                value.get("en", "")
            )

        return value

    def _localize(self, record):

        if record is None:
            return None

        result = deepcopy(record)

        result["name"] = self._translate(
            result["name"]
        )

        if "description" in result:

            result["description"] = self._translate(
                result["description"]
            )

        if result.get("image"):

            image = result["image"]

            image["caption"] = self._translate(
                image["caption"]
            )

        return result

    def list_crops(self):

        return [
            self._localize(item)
            for item in self.crops.values()
        ]

    def get_crop(self, crop_id):

        return self._localize(
            self.crops.get(crop_id)
        )

    def list_diseases(self, crop_id=None):

        if crop_id is not None:

            if crop_id not in self.crops:
                return []

        return [
            self._localize(item)
            for item in self.diseases.values()
            if crop_id is None
            or item["crop_id"] == crop_id
        ]

    def get_disease(self, disease_id):

        record = self.diseases.get(disease_id)

        if record is None:
            return None

        result = self._localize(record)

        result["symptom_details"] = [
            self._localize(self.symptoms[symptom])
            for symptom in record["symptoms"]
        ]

        return result

    def list_symptoms(self, crop_id=None):

        if crop_id is not None:

            if crop_id not in self.crops:
                return []

        return [
            self._localize(item)
            for item in self.symptoms.values()
            if crop_id is None
            or crop_id in item["related_crops"]
        ]

    def get_symptom(self, symptom_id):

        record = self.symptoms.get(symptom_id)

        if record is None:
            return None

        result = self._localize(record)

        result["related_disease_details"] = []

        for disease_id in record["related_diseases"]:

            disease = self.diseases[disease_id]

            result["related_disease_details"].append({
                "id": disease_id,
                "name": self._translate(
                    disease["name"]
                ),
                "crop_id": disease["crop_id"]
            })

        return result

    def related_disease_photos(self, symptom_id):

        record = self.symptoms.get(symptom_id)

        if record is None:
            return []

        photos = []

        for disease_id in record["related_diseases"]:

            disease = self._localize(
                self.diseases[disease_id]
            )

            if disease.get("image"):

                photos.append({
                    "disease_id": disease_id,
                    "disease_name": disease["name"],
                    "crop_id": disease["crop_id"],
                    "reference_type": "related_disease",
                    "image": disease["image"],
                    "exact_symptom_photo": False
                })

        return photos

    def search(
        self,
        query,
        entity_type=None,
        crop_id=None
    ):

        if not isinstance(query, str):
            raise TypeError(
                "Search query must be a string"
            )

        query = query.strip().casefold()

        if not query:
            return []

        categories = {
            "crop": self.crops,
            "disease": self.diseases,
            "symptom": self.symptoms
        }

        if entity_type is not None:

            if entity_type not in categories:
                raise ValueError(
                    "Unknown entity type"
                )

            categories = {
                entity_type: categories[entity_type]
            }

        if crop_id is not None:

            if crop_id not in self.crops:
                return []

        results = []

        for category, records in categories.items():

            for item in records.values():

                if crop_id is not None:

                    if (
                        category == "crop"
                        and item["id"] != crop_id
                    ):
                        continue

                    if (
                        category == "disease"
                        and item["crop_id"] != crop_id
                    ):
                        continue

                    if (
                        category == "symptom"
                        and crop_id not in item["related_crops"]
                    ):
                        continue

                searchable = [
                    item["id"],
                    item["id"].replace("_", " "),
                    *item["name"].values()
                ]

                if "description" in item:

                    searchable.extend(
                        item["description"].values()
                    )

                if any(
                    query in text.casefold()
                    for text in searchable
                ):

                    result = self._localize(item)

                    result["entity_type"] = category

                    results.append(result)

        return results

    def statistics(self):

        return deepcopy(
            self.data["statistics"]
        )


if __name__ == "__main__":

    guide = VisualGuide()

    print("PASS: Visual Guide Engine loaded")

    print("\n[01] Available Crops")

    for crop in guide.list_crops():

        print(crop["name"])

    print("\n[02] Rice Disease Guide")

    for disease in guide.list_diseases("rice"):

        print(disease["name"])

        print(
            "Image:",
            disease["image"]["local_path"]
        )

    print("\n[03] Rice Blast Symptom Guide")

    profile = guide.get_disease("rice_blast")

    for symptom in profile["symptom_details"]:

        print(symptom["name"])
        print(" ", symptom["description"])

    print("\n[04] Shared Symptom Connections")

    symptom = guide.get_symptom(
        "concentric_ring_spots"
    )

    for disease in symptom["related_disease_details"]:

        print(
            disease["id"],
            "-",
            disease["crop_id"]
        )

    print("\n[05] Related Disease Photographs")

    photos = guide.related_disease_photos(
        "concentric_ring_spots"
    )

    for photo in photos:

        print(photo["disease_id"])
        print(photo["image"]["local_path"])

    print("\n[06] Bilingual Search")

    results = guide.search(
        "blast",
        entity_type="disease"
    )

    for result in results:

        print(result["name"])

    guide.set_language("si")

    assert guide.get_language() == "si"

    assert guide.get_crop("rice")["name"] != "Rice"

    print("PASS: Sinhala language switching")

    print("\n[07] Image Credit Information")

    guide.set_language("en")

    photo = guide.get_disease(
        "rice_blast"
    )["image"]

    print("Author:", photo["author"])
    print("License:", photo["license"])
    print("Review:", photo["verification_status"])

    print("\n[08] Visual Guide Statistics")

    print(guide.statistics())

    print("\nPASS: Visual Guide demonstration completed")

