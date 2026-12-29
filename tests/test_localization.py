import unittest
import json
from pathlib import Path
from string import Formatter

from localization import LanguageManager


class TestLanguageManager(unittest.TestCase):

    def setUp(self):

        self.manager = LanguageManager("en")

    # ------------------------------------------
    # Language management tests
    # ------------------------------------------

    def test_01_default_language(self):

        self.assertEqual(
            LanguageManager().get_language(), "en"
        )

    def test_02_available_languages(self):

        self.assertEqual(
            set(self.manager.get_available_languages()),
            {"en", "si"}
        )

    def test_03_switch_to_sinhala(self):

        self.manager.set_language("si")

        self.assertEqual(
            self.manager.get_language(), "si"
        )

    def test_04_switch_back_to_english(self):

        self.manager.set_language("si")
        self.manager.set_language("en")

        self.assertEqual(
            self.manager.get_language(), "en"
        )

    def test_05_invalid_language(self):

        with self.assertRaises(ValueError):
            self.manager.set_language("fr")

    def test_06_invalid_category(self):

        with self.assertRaises(ValueError):
            self.manager.translate("unknown", "rice")

    # ------------------------------------------
    # Translation coverage tests
    # ------------------------------------------

    def test_07_english_coverage(self):

        report = self.manager.get_language_report()

        self.assertEqual(
            report["total_entries"], 167
        )

    def test_08_sinhala_coverage(self):

        self.manager.set_language("si")

        report = self.manager.get_language_report()

        self.assertEqual(
            report["total_entries"], 167
        )

    def test_09_matching_translation_keys(self):

        en = self.manager.translations["en"]
        si = self.manager.translations["si"]

        for category in self.manager.CATEGORIES:

            with self.subTest(category=category):

                self.assertEqual(
                    set(en[category]),
                    set(si[category])
                )

    def test_10_no_empty_translations(self):

        for language in ["en", "si"]:

            dictionary = self.manager.translations[
                language
            ]

            for category in self.manager.CATEGORIES:

                for key, value in dictionary[
                    category
                ].items():

                    with self.subTest(
                        language=language,
                        category=category,
                        key=key
                    ):

                        self.assertIsInstance(value, str)
                        self.assertTrue(value.strip())

    def test_11_template_placeholders(self):

        en = self.manager.translations["en"]["templates"]
        si = self.manager.translations["si"]["templates"]

        def fields(template):

            return {
                field
                for _, field, _, _ in
                Formatter().parse(template)
                if field is not None
            }

        for key in en:

            with self.subTest(template=key):

                self.assertEqual(
                    fields(en[key]),
                    fields(si[key])
                )

    def test_12_knowledge_base_coverage(self):

        root = Path(__file__).resolve().parents[1]

        kb = json.loads(
            (root / "ontology" / "knowledge_data.json")
            .read_text(encoding="utf-8-sig")
        )

        expected = {
            "crops": {
                crop["id"] for crop in kb["crops"]
            },
            "diseases": {
                disease["id"]
                for disease in kb["diseases"]
            },
            "pathogen_types": {
                disease["type"]
                for disease in kb["diseases"]
            }
        }

        for category in [
            "symptoms", "treatments", "prevention"
        ]:

            expected[category] = {
                value
                for disease in kb["diseases"]
                for value in disease[category]
            }

        for language in ["en", "si"]:

            for category, keys in expected.items():

                with self.subTest(
                    language=language,
                    category=category
                ):

                    actual = set(
                        self.manager.translations[
                            language
                        ][category]
                    )

                    self.assertEqual(actual, keys)

    # ------------------------------------------
    # Translation and fallback tests
    # ------------------------------------------

    def test_13_english_crop_translation(self):

        self.assertEqual(
            self.manager.crop("rice"), "Rice"
        )

    def test_14_sinhala_crop_translation(self):

        self.manager.set_language("si")

        self.assertEqual(
            self.manager.crop("rice"), "වී"
        )

    def test_15_english_fallback(self):

        self.manager.set_language("si")

        del self.manager.translations["si"]["crops"]["rice"]

        self.assertEqual(
            self.manager.crop("rice"), "Rice"
        )

        self.assertIn(
            ("si", "crops", "rice"),
            self.manager.get_missing_translations()
        )

    def test_16_unknown_key_fallback(self):

        self.assertEqual(
            self.manager.crop("unknown_crop"),
            "unknown_crop"
        )

    def test_17_missing_translation_tracking(self):

        self.manager.crop("unknown_crop")
        self.manager.crop("unknown_crop")

        self.assertEqual(
            self.manager.get_missing_translations(),
            [("en", "crops", "unknown_crop")]
        )

    def test_18_explicit_language_override(self):

        self.assertEqual(
            self.manager.translate(
                "crops", "rice", language="si"
            ),
            "වී"
        )

        self.assertEqual(
            self.manager.get_language(), "en"
        )

    # ------------------------------------------
    # Dynamic localization tests
    # ------------------------------------------

    def test_19_english_follow_up(self):

        question = self.manager.follow_up_question(
            "grey_lesion_centres"
        )

        self.assertIn(
            "Grey lesion centres", question
        )

    def test_20_sinhala_follow_up(self):

        self.manager.set_language("si")

        question = self.manager.follow_up_question(
            "grey_lesion_centres"
        )

        self.assertIn(
            "ලපවල මැද අළු පැහැ වීම", question
        )

    def test_21_answer_identifier_preservation(self):

        self.manager.set_language("si")

        original = {
            "symptom": "grey_lesion_centres",
            "answers": ["yes", "no", "unsure"]
        }

        localized = self.manager.localize_follow_up(
            original
        )

        self.assertEqual(
            localized["symptom"],
            original["symptom"]
        )

        self.assertEqual(
            localized["answers"],
            original["answers"]
        )

        self.assertEqual(
            localized["answer_labels"]["yes"], "ඔව්"
        )

        self.assertNotIn("answer_labels", original)

    def test_22_disease_profile_localization(self):

        self.manager.set_language("si")

        original = {
            "id": "rice_blast",
            "crop": "rice",
            "pathogen_type": "fungal",
            "symptoms": [
                "spindle_shaped_lesions",
                "grey_lesion_centres"
            ],
            "symptom_coverage": 50,
            "rule_status": "rule_supported",
            "treatments": [
                "Avoid excessive nitrogen fertilizer"
            ],
            "prevention": [
                "Use certified disease-free seed paddy"
            ]
        }

        localized = (
            self.manager.localize_disease_profile(
                original
            )
        )

        self.assertEqual(
            localized["id"], "rice_blast"
        )

        self.assertEqual(
            localized["localized_name"],
            "වී බ්ලාස්ට් රෝගය"
        )

        self.assertEqual(
            localized["symptom_coverage"], 50
        )

        self.assertEqual(
            localized["localized_crop"], "වී"
        )

        self.assertEqual(
            len(localized["localized_symptoms"]), 2
        )

        self.assertEqual(
            len(localized["localized_treatments"]), 1
        )

        self.assertEqual(
            len(localized["localized_prevention"]), 1
        )

        self.assertNotIn(
            "localized_name", original
        )

    def test_23_bilingual_reasoning(self):

        explanation = {
            "crop": "rice",
            "disease": "rice_blast",
            "matched_symptoms": [
                "spindle_shaped_lesions",
                "grey_lesion_centres"
            ],
            "rule_satisfied": True,
            "symptom_coverage": 50
        }

        for language in ["en", "si"]:

            self.manager.set_language(language)

            messages = (
                self.manager.reasoning_explanation(
                    explanation
                )
            )

            output = "\n".join(messages)

            self.assertIn(
                self.manager.disease("rice_blast"),
                output
            )

            self.assertIn("50%", output)

            self.assertIn(
                self.manager.ui("coverage_notice"),
                messages
            )

            self.assertIn(
                self.manager.ui("disclaimer"),
                messages
            )

    def test_24_no_missing_known_translations(self):

        for language in ["en", "si"]:

            self.manager.set_language(language)

            for category in self.manager.CATEGORIES:

                for key in self.manager.translations[
                    language
                ][category]:

                    self.manager.translate(category, key)

        self.assertEqual(
            self.manager.get_missing_translations(), []
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)
