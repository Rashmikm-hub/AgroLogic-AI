import unittest
import json
import hashlib

from pathlib import Path

from visual_guide.guide_engine import VisualGuide


ROOT = Path(__file__).resolve().parents[1]


class TestVisualGuide(unittest.TestCase):

    def setUp(self):

        self.guide = VisualGuide("en")

    def test_01_statistics(self):

        stats = self.guide.statistics()

        self.assertEqual(stats["crops"], 4)
        self.assertEqual(stats["diseases"], 12)
        self.assertEqual(stats["symptoms"], 42)
        self.assertEqual(stats["image_slots"], 58)
        self.assertEqual(stats["available_images"], 16)

    def test_02_all_crops(self):

        crops = self.guide.list_crops()

        self.assertEqual(
            {crop["id"] for crop in crops},
            {"rice", "tomato", "chilli", "potato"}
        )

    def test_03_crop_lookup(self):

        crop = self.guide.get_crop("rice")

        self.assertEqual(crop["name"], "Rice")

        self.assertEqual(
            len(crop["diseases"]), 3
        )

    def test_04_invalid_crop(self):

        self.assertIsNone(
            self.guide.get_crop("unknown_crop")
        )

    def test_05_all_diseases(self):

        self.assertEqual(
            len(self.guide.list_diseases()), 12
        )

    def test_06_crop_disease_filter(self):

        for crop in self.guide.list_crops():

            diseases = self.guide.list_diseases(
                crop["id"]
            )

            self.assertEqual(len(diseases), 3)

            self.assertTrue(all(
                d["crop_id"] == crop["id"]
                for d in diseases
            ))

    def test_07_invalid_disease_filter(self):

        self.assertEqual(
            self.guide.list_diseases("unknown"),
            []
        )

    def test_08_disease_profile(self):

        disease = self.guide.get_disease(
            "rice_blast"
        )

        self.assertEqual(
            disease["name"], "Rice Blast"
        )

        self.assertEqual(
            len(disease["symptom_details"]), 4
        )

    def test_09_invalid_disease(self):

        self.assertIsNone(
            self.guide.get_disease("unknown")
        )

    def test_10_all_symptoms(self):

        self.assertEqual(
            len(self.guide.list_symptoms()), 42
        )

    def test_11_crop_symptom_filter(self):

        symptoms = self.guide.list_symptoms("rice")

        self.assertEqual(len(symptoms), 12)

        self.assertTrue(all(
            "rice" in item["related_crops"]
            for item in symptoms
        ))

    def test_12_invalid_symptom_filter(self):

        self.assertEqual(
            self.guide.list_symptoms("unknown"),
            []
        )

    def test_13_symptom_profile(self):

        symptom = self.guide.get_symptom(
            "spindle_shaped_lesions"
        )

        self.assertTrue(symptom["description"])

        self.assertIn(
            "rice_blast",
            symptom["related_diseases"]
        )

    def test_14_shared_symptoms(self):

        symptom = self.guide.get_symptom(
            "concentric_ring_spots"
        )

        self.assertEqual(
            set(symptom["related_diseases"]),
            {
                "tomato_early_blight",
                "potato_early_blight"
            }
        )

    def test_15_invalid_symptom(self):

        self.assertIsNone(
            self.guide.get_symptom("unknown")
        )

    def test_16_english_search(self):

        results = self.guide.search(
            "blast",
            entity_type="disease"
        )

        self.assertIn(
            "rice_blast",
            [item["id"] for item in results]
        )

    def test_17_case_insensitive_search(self):

        self.assertEqual(
            self.guide.search("BLAST"),
            self.guide.search("blast")
        )

    def test_18_identifier_search(self):

        results = self.guide.search(
            "rice_blast"
        )

        self.assertIn(
            "rice_blast",
            [item["id"] for item in results]
        )

    def test_19_sinhala_search(self):

        self.guide.set_language("si")

        term = self.guide.get_crop("rice")["name"]

        results = self.guide.search(
            term,
            entity_type="crop"
        )

        self.assertIn(
            "rice",
            [item["id"] for item in results]
        )

    def test_20_crop_filtered_search(self):

        results = self.guide.search(
            "blight",
            entity_type="disease",
            crop_id="tomato"
        )

        self.assertTrue(results)

        self.assertTrue(all(
            item["crop_id"] == "tomato"
            for item in results
        ))

    def test_21_entity_type_filter(self):

        results = self.guide.search(
            "rice",
            entity_type="crop"
        )

        self.assertTrue(results)

        self.assertTrue(all(
            item["entity_type"] == "crop"
            for item in results
        ))

    def test_22_empty_search(self):

        self.assertEqual(
            self.guide.search(""),
            []
        )

    def test_23_invalid_entity_type(self):

        with self.assertRaises(ValueError):

            self.guide.search(
                "rice",
                entity_type="unknown"
            )

    def test_24_invalid_language(self):

        with self.assertRaises(ValueError):

            self.guide.set_language("unknown")

    def test_25_language_switching(self):

        english = self.guide.get_crop("rice")["name"]

        self.guide.set_language("si")

        sinhala = self.guide.get_crop("rice")["name"]

        self.assertNotEqual(english, sinhala)

        self.guide.set_language("en")

        self.assertEqual(
            self.guide.get_crop("rice")["name"],
            english
        )

    def test_26_data_mutation_protection(self):

        crop = self.guide.get_crop("rice")

        crop["name"] = "Modified"

        self.assertEqual(
            self.guide.get_crop("rice")["name"],
            "Rice"
        )

    def test_27_original_image_integrity(self):

        manifest = json.loads(
            (
                ROOT / "assets/images/IMAGE_MANIFEST.json"
            ).read_text(encoding="utf-8-sig")
        )

        self.assertEqual(
            len(manifest["images"]), 16
        )

        for item in manifest["images"]:

            path = ROOT / item["local_path"]

            self.assertTrue(path.is_file())

            data = path.read_bytes()

            self.assertTrue(
                data.startswith(b"\xff\xd8\xff")
            )

            self.assertEqual(
                hashlib.sha256(data).hexdigest(),
                item["sha256"]
            )

    def test_28_image_attribution(self):

        profiles = (
            self.guide.list_crops()
            + self.guide.list_diseases()
        )

        for profile in profiles:

            image = profile["image"]

            self.assertTrue(image["author"])
            self.assertTrue(image["license"])
            self.assertTrue(image["source_url"])
            self.assertTrue(image["license_url"])

    def test_29_related_photo_fallback(self):

        symptom = self.guide.get_symptom(
            "concentric_ring_spots"
        )

        self.assertIsNone(symptom["image"])

        photos = self.guide.related_disease_photos(
            "concentric_ring_spots"
        )

        self.assertEqual(len(photos), 2)

        self.assertTrue(all(
            photo["reference_type"] == "related_disease"
            and not photo["exact_symptom_photo"]
            for photo in photos
        ))

    def test_30_invalid_search_input(self):

        with self.assertRaises(TypeError):

            self.guide.search(None)


if __name__ == "__main__":

    unittest.main(verbosity=2)

