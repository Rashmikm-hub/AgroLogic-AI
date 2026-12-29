import unittest

from unittest.mock import patch

from action_plan.plan_engine import ActionPlanEngine


RULE_CASES = [

    ("rice", "rice_blast",
     ["spindle_shaped_lesions", "grey_lesion_centres"]),

    ("rice", "rice_bacterial_leaf_blight",
     ["water_soaked_leaf_margins", "yellow_leaf_streaks"]),

    ("rice", "rice_brown_spot",
     ["circular_brown_spots", "dark_lesion_margins"]),

    ("tomato", "tomato_early_blight",
     ["concentric_ring_spots", "dark_leaf_spots"]),

    ("tomato", "tomato_late_blight",
     ["water_soaked_leaf_spots", "white_leaf_underside_growth"]),

    ("tomato", "tomato_bacterial_wilt",
     ["sudden_wilting", "bacterial_ooze"]),

    ("chilli", "chilli_anthracnose",
     ["sunken_fruit_lesions", "circular_fruit_spots"]),

    ("chilli", "chilli_leaf_curl",
     ["leaf_curling", "stunted_growth"]),

    ("chilli", "chilli_powdery_mildew",
     ["white_powdery_growth", "yellow_leaf_patches"]),

    ("potato", "potato_early_blight",
     ["concentric_ring_spots", "older_leaf_damage"]),

    ("potato", "potato_late_blight",
     ["water_soaked_leaf_spots", "white_leaf_underside_growth"]),

    ("potato", "potato_common_scab",
     ["corky_tuber_lesions", "rough_tuber_surface"])
]


class TestActionPlan(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.engine = ActionPlanEngine()

    def rice_plan(self, **kwargs):

        return self.engine.generate(
            "rice",
            [
                "spindle_shaped_lesions",
                "grey_lesion_centres"
            ],
            **kwargs
        )

    def test_01_rice_blast(self):

        plan = self.rice_plan()

        self.assertEqual(
            plan["assessment_status"],
            "possible_disease"
        )

        self.assertEqual(
            plan["disease_plans"][0]["disease_id"],
            "rice_blast"
        )

    def test_02_all_disease_coverage(self):

        for crop, disease, symptoms in RULE_CASES:

            with self.subTest(disease=disease):

                plan = self.engine.generate(
                    crop, symptoms
                )

                self.assertIn(
                    disease,
                    [
                        item["disease_id"]
                        for item in plan["disease_plans"]
                    ]
                )

    def test_03_english_coverage(self):

        for crop, disease, symptoms in RULE_CASES:

            with self.subTest(disease=disease):

                plan = self.engine.generate(
                    crop, symptoms, language="en"
                )

                self.assertEqual(
                    plan["language"], "en"
                )

                self.assertTrue(
                    plan["disease_plans"]
                )

    def test_04_sinhala_coverage(self):

        for crop, disease, symptoms in RULE_CASES:

            with self.subTest(disease=disease):

                plan = self.engine.generate(
                    crop, symptoms, language="si"
                )

                self.assertEqual(
                    plan["language"], "si"
                )

                selected = next(
                    p for p in plan["disease_plans"]
                    if p["disease_id"] == disease
                )

                self.assertTrue(
                    selected["disease_name"]
                )

                self.assertTrue(
                    selected["management"]
                )

                self.assertTrue(
                    selected["prevention"]
                )

    def test_05_management_retrieval(self):

        plan = self.rice_plan()

        self.assertEqual(
            plan["disease_plans"][0]["management"],
            self.engine.diseases["rice_blast"]["treatments"]
        )

    def test_06_prevention_retrieval(self):

        plan = self.rice_plan()

        self.assertEqual(
            plan["disease_plans"][0]["prevention"],
            self.engine.diseases["rice_blast"]["prevention"]
        )

    def test_07_immediate_actions(self):

        plan = self.rice_plan()

        self.assertEqual(
            len(plan["immediate_actions"]), 3
        )

    def test_08_monitoring_coverage(self):

        plan = self.rice_plan()

        monitoring = plan["disease_plans"][0][
            "monitoring_checklist"
        ]

        self.assertEqual(len(monitoring), 4)

    def test_09_confirmed_evidence(self):

        plan = self.rice_plan()

        monitoring = plan["disease_plans"][0][
            "monitoring_checklist"
        ]

        states = {
            item["symptom_id"]: item["evidence_state"]
            for item in monitoring
        }

        self.assertEqual(
            states["spindle_shaped_lesions"],
            "confirmed"
        )

    def test_10_absent_evidence(self):

        plan = self.rice_plan(
            absent=["neck_rot"]
        )

        states = {
            item["symptom_id"]: item["evidence_state"]
            for item in plan["disease_plans"][0][
                "monitoring_checklist"
            ]
        }

        self.assertEqual(
            states["neck_rot"], "absent"
        )

    def test_11_unsure_evidence(self):

        plan = self.rice_plan(
            unsure=["neck_rot"]
        )

        states = {
            item["symptom_id"]: item["evidence_state"]
            for item in plan["disease_plans"][0][
                "monitoring_checklist"
            ]
        }

        self.assertEqual(
            states["neck_rot"], "unsure"
        )

    def test_12_unreported_evidence(self):

        plan = self.rice_plan()

        states = {
            item["symptom_id"]: item["evidence_state"]
            for item in plan["disease_plans"][0][
                "monitoring_checklist"
            ]
        }

        self.assertEqual(
            states["neck_rot"], "unreported"
        )

    def test_13_insufficient_evidence(self):

        plan = self.engine.generate(
            "rice",
            ["spindle_shaped_lesions"]
        )

        self.assertEqual(
            plan["disease_plans"], []
        )

        self.assertTrue(
            plan["requires_further_evidence"]
        )

    def test_14_empty_evidence(self):

        plan = self.engine.generate("rice")

        self.assertEqual(
            plan["disease_plans"], []
        )

    def test_15_negative_required_evidence(self):

        plan = self.engine.generate(
            "rice",
            confirmed=["spindle_shaped_lesions"],
            absent=["grey_lesion_centres"]
        )

        self.assertEqual(
            plan["disease_plans"], []
        )

    def test_16_uncertain_required_evidence(self):

        plan = self.engine.generate(
            "rice",
            confirmed=["spindle_shaped_lesions"],
            unsure=["grey_lesion_centres"]
        )

        self.assertEqual(
            plan["disease_plans"], []
        )

    def test_17_multiple_disease_plans(self):

        plan = self.engine.generate(
            "rice",
            [
                "spindle_shaped_lesions",
                "grey_lesion_centres",
                "water_soaked_leaf_margins",
                "yellow_leaf_streaks"
            ]
        )

        self.assertEqual(
            {
                item["disease_id"]
                for item in plan["disease_plans"]
            },
            {
                "rice_blast",
                "rice_bacterial_leaf_blight"
            }
        )

    def test_18_duplicate_evidence(self):

        plan = self.engine.generate(
            "rice",
            [
                "spindle_shaped_lesions",
                "spindle_shaped_lesions",
                "grey_lesion_centres"
            ]
        )

        self.assertEqual(
            len(plan["confirmed_symptoms"]), 2
        )

    def test_19_unknown_crop(self):

        with self.assertRaises(ValueError):

            self.engine.generate("unknown")

    def test_20_unknown_symptom(self):

        with self.assertRaises(ValueError):

            self.engine.generate(
                "rice",
                ["unknown_symptom"]
            )

    def test_21_cross_crop_symptom(self):

        with self.assertRaises(ValueError):

            self.engine.generate(
                "rice",
                ["corky_tuber_lesions"]
            )

    def test_22_invalid_language(self):

        with self.assertRaises(ValueError):

            self.engine.generate(
                "rice",
                language="unknown"
            )

    def test_23_confirmed_absent_conflict(self):

        with self.assertRaises(ValueError):

            self.engine.generate(
                "rice",
                confirmed=["neck_rot"],
                absent=["neck_rot"]
            )

    def test_24_confirmed_unsure_conflict(self):

        with self.assertRaises(ValueError):

            self.engine.generate(
                "rice",
                confirmed=["neck_rot"],
                unsure=["neck_rot"]
            )

    def test_25_absent_unsure_conflict(self):

        with self.assertRaises(ValueError):

            self.engine.generate(
                "rice",
                absent=["neck_rot"],
                unsure=["neck_rot"]
            )

    def test_26_invalid_evidence_type(self):

        with self.assertRaises(ValueError):

            self.engine.generate(
                "rice",
                confirmed="neck_rot"
            )

    def test_27_invalid_prolog_identifier(self):

        with self.assertRaises(ValueError):

            self.engine.generate(
                "rice",
                ["invalid;identifier"]
            )

    def test_28_educational_safeguard(self):

        plan = self.rice_plan()

        self.assertTrue(
            plan["educational_only"]
        )

        self.assertTrue(
            plan["agricultural_confirmation_required"]
        )

        self.assertTrue(
            plan["disease_plans"][0][
                "confirmation_required"
            ]
        )

    def test_29_reasoning_method(self):

        plan = self.rice_plan()

        self.assertEqual(
            plan["reasoning_method"],
            "prolog_rule_based_assessment"
        )

    def test_30_unsupported_plan_protection(self):

        with patch.object(
            self.engine,
            "_prolog_assessment",
            return_value={
                "status": "more_evidence_required",
                "supported_diseases": ["rice_blast"]
            }
        ):

            plan = self.engine.generate(
                "rice",
                ["spindle_shaped_lesions"]
            )

            self.assertEqual(
                plan["disease_plans"], []
            )


if __name__ == "__main__":

    unittest.main(verbosity=2)

