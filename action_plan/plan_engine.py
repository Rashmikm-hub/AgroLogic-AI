import json
import re
import subprocess

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ActionPlanEngine:

    def __init__(self):

        self.kb = self._load_json(
            "ontology/knowledge_data.json"
        )

        self.translations = {
            lang: self._load_json(
                f"localization/translations/{lang}.json"
            )
            for lang in ("en", "si")
        }

        self.crops = {
            item["id"]
            for item in self.kb["crops"]
        }

        self.diseases = {
            item["id"]: item
            for item in self.kb["diseases"]
        }

    def _load_json(self, relative):

        return json.loads(
            (ROOT / relative).read_text(
                encoding="utf-8-sig"
            )
        )

    def _translate(self, category, key, language):

        english = self.translations["en"][category]

        target = self.translations[language][category]

        if key in target:
            return target[key]

        for identifier, value in english.items():

            if value == key:
                return target[identifier]

        raise KeyError(
            f"Missing translation: {category}/{key}"
        )

    def _crop_of(self, disease_id):

        disease = self.diseases[disease_id]

        crop_id = disease.get(
            "crop_id", disease.get("crop")
        )

        if isinstance(crop_id, str):

            if crop_id in self.crops:
                return crop_id

        matches = [
            crop for crop in self.crops
            if disease_id.startswith(crop + "_")
        ]

        if len(matches) != 1:
            raise ValueError(
                f"Unknown crop association: {disease_id}"
            )

        return matches[0]

    @staticmethod
    def _safe_atom(value):

        if not isinstance(value, str):

            raise ValueError("Invalid evidence identifier")

        if not re.fullmatch(
            r"[a-z][a-z0-9_]*", value
        ):

            raise ValueError("Invalid Prolog identifier")

        return value

    def _normalize_evidence(self, evidence):

        if not isinstance(evidence, (list, tuple)):

            raise ValueError("Evidence must be a list")

        return sorted({
            self._safe_atom(item)
            for item in evidence
        })

    def _validate_evidence(
        self, crop_id, confirmed, absent, unsure
    ):

        if crop_id not in self.crops:

            raise ValueError("Unknown crop")

        confirmed = self._normalize_evidence(
            confirmed
        )

        absent = self._normalize_evidence(absent)

        unsure = self._normalize_evidence(unsure)

        yes = set(confirmed)

        no = set(absent)

        uncertain = set(unsure)

        if (
            yes & no
            or yes & uncertain
            or no & uncertain
        ):

            raise ValueError("Contradictory evidence")

        valid_symptoms = {
            symptom
            for disease_id, disease
            in self.diseases.items()
            if self._crop_of(disease_id) == crop_id
            for symptom in disease["symptoms"]
        }

        invalid = (
            yes | no | uncertain
        ) - valid_symptoms

        if invalid:

            raise ValueError(
                f"Invalid crop symptoms: {sorted(invalid)}"
            )

        return confirmed, absent, unsure

    def _prolog_assessment(
        self, crop_id, confirmed, absent, unsure
    ):

        crop = self._safe_atom(crop_id)

        def prolog_list(items):

            return "[" + ",".join(items) + "]"

        goal = (
            "use_module(library(http/json)),"
            f"assessment({crop},"
            f"{prolog_list(confirmed)},"
            f"{prolog_list(absent)},"
            f"{prolog_list(unsure)},R),"
            "get_dict(status,R,S),"
            "(get_dict(supported_diseases,R,D)"
            "->true;D=[]),"
            "json_write_dict(current_output,"
            "_{status:S,supported_diseases:D}),"
            "nl,halt."
        )

        result = subprocess.run(
            [
                "swipl",
                "-q",
                "-s",
                str(ROOT / "engine/follow_up.pl"),
                "-g",
                goal
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
            check=True
        )

        return json.loads(result.stdout)

    def generate(
        self,
        crop_id,
        confirmed=(),
        absent=(),
        unsure=(),
        language="en"
    ):

        if language not in ("en", "si"):

            raise ValueError("Unsupported language")

        confirmed, absent, unsure = (
            self._validate_evidence(
                crop_id, confirmed, absent, unsure
            )
        )

        assessment = self._prolog_assessment(
            crop_id, confirmed, absent, unsure
        )

        status = assessment["status"]

        supported = assessment["supported_diseases"]

        if status != "possible_disease":

            supported = []

        common_actions = {

            "en": [
                "Record observed symptoms and changes.",
                "Consult an agricultural officer for confirmation.",
                "Do not select chemical treatments solely from this result."
            ],

            "si": [
                "\u0db1\u0dd2\u0dbb\u0dd3\u0d9a\u0dca\u0dc2\u0dab\u0dba \u0d9a\u0dc5 \u0dbd\u0d9a\u0dca\u0dc2\u0dab \u0dc3\u0dc4 \u0dc0\u0dd9\u0db1\u0dc3\u0dca\u0d9a\u0db8\u0dca \u0dc3\u0da7\u0dc4\u0db1\u0dca \u0d9a\u0dbb\u0db1\u0dca\u0db1.",
                "\u0dad\u0dc4\u0dc0\u0dd4\u0dbb\u0dd4 \u0d9a\u0dd2\u0dbb\u0dd3\u0db8 \u0dc3\u0db3\u0dc4\u0dcf \u0d9a\u0dd8\u0dc2\u0dd2\u0d9a\u0dbb\u0dca\u0db8 \u0db1\u0dd2\u0dbd\u0db0\u0dcf\u0dbb\u0dd2\u0dba\u0dd9\u0d9a\u0dd4 \u0dc4\u0db8\u0dd4\u0dc0\u0db1\u0dca\u0db1.",
                "\u0db8\u0dd9\u0db8 \u0db4\u0dca\u0dbb\u0dad\u0dd2\u0db5\u0dbd\u0dba \u0db8\u0dad \u0db4\u0db8\u0dab\u0d9a\u0dca \u0db4\u0daf\u0db1\u0db8\u0dca\u0dc0 \u0dbb\u0dc3\u0dcf\u0dba\u0db1\u0dd2\u0d9a \u0db4\u0dca\u0dbb\u0dad\u0dd2\u0d9a\u0dcf\u0dbb \u0dad\u0ddd\u0dbb\u0dcf \u0d9c\u0db1\u0dca\u0db1 \u0d91\u0db4\u0dcf."
            ]
        }

        disease_plans = []

        for disease_id in sorted(set(supported)):

            if self._crop_of(disease_id) != crop_id:

                raise ValueError(
                    "Invalid inferred crop association"
                )

            disease = self.diseases[disease_id]

            monitoring = []

            for symptom in disease["symptoms"]:

                if symptom in confirmed:
                    evidence_state = "confirmed"

                elif symptom in absent:
                    evidence_state = "absent"

                elif symptom in unsure:
                    evidence_state = "unsure"

                else:
                    evidence_state = "unreported"

                monitoring.append({
                    "symptom_id": symptom,
                    "name": self._translate(
                        "symptoms", symptom, language
                    ),
                    "evidence_state": evidence_state
                })

            disease_plans.append({

                "disease_id": disease_id,

                "disease_name": self._translate(
                    "diseases", disease_id, language
                ),

                "rule_supported": True,

                "management": [
                    self._translate(
                        "treatments", item, language
                    )
                    for item in disease["treatments"]
                ],

                "prevention": [
                    self._translate(
                        "prevention", item, language
                    )
                    for item in disease["prevention"]
                ],

                "monitoring_checklist": monitoring,

                "confirmation_required": True

            })

        return {

            "crop_id": crop_id,

            "crop_name": self._translate(
                "crops", crop_id, language
            ),

            "language": language,

            "reasoning_method":
                "prolog_rule_based_assessment",

            "assessment_status": status,

            "confirmed_symptoms": confirmed,

            "absent_symptoms": absent,

            "unsure_symptoms": unsure,

            "immediate_actions":
                common_actions[language],

            "disease_plans": disease_plans,

            "requires_further_evidence":
                status != "possible_disease",

            "educational_only": True,

            "agricultural_confirmation_required": True

        }


if __name__ == "__main__":

    engine = ActionPlanEngine()

    print("\n[01] Rice Blast Action Plan")

    plan = engine.generate(
        "rice",
        [
            "spindle_shaped_lesions",
            "grey_lesion_centres"
        ]
    )

    print(json.dumps(
        plan,
        indent=2,
        ensure_ascii=False
    ))

    assert plan["assessment_status"] == "possible_disease"

    assert len(plan["disease_plans"]) == 1

    print("\n[02] Insufficient Evidence")

    incomplete = engine.generate(
        "rice",
        ["spindle_shaped_lesions"]
    )

    assert incomplete["disease_plans"] == []

    print("PASS: Unsupported treatment plan blocked")

    print("\n[03] Sinhala Action Plan")

    sinhala = engine.generate(
        "rice",
        [
            "spindle_shaped_lesions",
            "grey_lesion_centres"
        ],
        language="si"
    )

    assert sinhala["language"] == "si"

    assert (
        sinhala["disease_plans"][0]["disease_name"]
        != plan["disease_plans"][0]["disease_name"]
    )

    print("PASS: Sinhala action plan generated")

    print("\nPASS: Farmer Action Plan demonstration")

