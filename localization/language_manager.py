import json
from pathlib import Path


class LanguageManager:

    SUPPORTED_LANGUAGES = {
        "en": "English",
        "si": "සිංහල"
    }

    CATEGORIES = (
        "crops",
        "diseases",
        "symptoms",
        "treatments",
        "prevention",
        "pathogen_types",
        "ui",
        "status",
        "templates"
    )

    def __init__(self, language="en", translation_dir=None):

        self.translation_dir = (
            Path(translation_dir)
            if translation_dir is not None
            else Path(__file__).resolve().parent / "translations"
        )

        self.translations = {}
        self.missing_translations = set()

        self._load_translations()
        self.set_language(language)

    def _load_translations(self):

        for language in self.SUPPORTED_LANGUAGES:

            path = self.translation_dir / f"{language}.json"

            with path.open(encoding="utf-8-sig") as file:
                self.translations[language] = json.load(file)

    def set_language(self, language):

        if language not in self.SUPPORTED_LANGUAGES:
            raise ValueError(
                f"Unsupported language: {language}"
            )

        self.current_language = language

        return self.current_language

    def get_language(self):

        return self.current_language

    def get_available_languages(self):

        return dict(self.SUPPORTED_LANGUAGES)

    def translate(self, category, key, language=None):

        language = (
            self.current_language
            if language is None
            else language
        )

        if language not in self.SUPPORTED_LANGUAGES:
            raise ValueError(
                f"Unsupported language: {language}"
            )

        if category not in self.CATEGORIES:
            raise ValueError(
                f"Unknown translation category: {category}"
            )

        value = (
            self.translations[language]
            .get(category, {})
            .get(key)
        )

        if isinstance(value, str) and value.strip():
            return value

        self.missing_translations.add(
            (language, category, key)
        )

        fallback = (
            self.translations["en"]
            .get(category, {})
            .get(key)
        )

        if isinstance(fallback, str) and fallback.strip():
            return fallback

        return str(key)

    def crop(self, crop_id):

        return self.translate("crops", crop_id)

    def disease(self, disease_id):

        return self.translate("diseases", disease_id)

    def symptom(self, symptom_id):

        return self.translate("symptoms", symptom_id)

    def treatment(self, text):

        return self.translate("treatments", text)

    def prevention(self, text):

        return self.translate("prevention", text)

    def pathogen(self, pathogen_type):

        return self.translate(
            "pathogen_types",
            pathogen_type
        )

    def ui(self, key):

        return self.translate("ui", key)

    def status(self, status_id):

        return self.translate("status", status_id)

    def translate_list(self, category, values):

        return [
            self.translate(category, value)
            for value in values
        ]

    def format_message(self, template_key, **values):

        template = self.translate(
            "templates",
            template_key
        )

        return template.format(**values)

    def follow_up_question(self, symptom_id):

        return self.format_message(
            "follow_up",
            symptom=self.symptom(symptom_id)
        )

    def localize_follow_up(self, question):

        result = dict(question)

        result["text"] = self.follow_up_question(
            question["symptom"]
        )

        result["answer_labels"] = {
            answer: self.ui(answer)
            for answer in question.get(
                "answers", ["yes", "no", "unsure"]
            )
        }

        return result

    def localize_disease_profile(self, profile):

        result = dict(profile)

        disease_id = profile.get(
            "id", profile.get("disease")
        )

        if disease_id:
            result["localized_name"] = self.disease(
                disease_id
            )

        if "crop" in profile:
            result["localized_crop"] = self.crop(
                profile["crop"]
            )

        pathogen = profile.get(
            "pathogen_type",
            profile.get("disease_type")
        )

        if pathogen:
            result["localized_pathogen"] = self.pathogen(
                pathogen
            )

        symptom_fields = (
            "symptoms",
            "required_symptoms",
            "matched_symptoms",
            "absent_symptoms",
            "uncertain_symptoms",
            "unreported_symptoms",
            "missing_required_symptoms",
            "contradicted_required_symptoms"
        )

        for field in symptom_fields:

            if field in profile:

                result[f"localized_{field}"] = (
                    self.translate_list(
                        "symptoms",
                        profile[field]
                    )
                )

        if "treatments" in profile:

            result["localized_treatments"] = (
                self.translate_list(
                    "treatments",
                    profile["treatments"]
                )
            )

        if "prevention" in profile:

            result["localized_prevention"] = (
                self.translate_list(
                    "prevention",
                    profile["prevention"]
                )
            )

        if "rule_status" in profile:

            result["localized_rule_status"] = (
                self.status(profile["rule_status"])
            )

        if "status" in profile:

            result["localized_status"] = (
                self.status(profile["status"])
            )

        return result

    def reasoning_explanation(self, explanation):

        messages = []

        disease_name = self.disease(
            explanation["disease"]
        )

        messages.append(
            self.format_message(
                "selected_crop",
                crop=self.crop(explanation["crop"])
            )
        )

        messages.append(
            self.format_message(
                "possible_diagnosis",
                disease=disease_name
            )
        )

        matched = explanation.get(
            "matched_symptoms", []
        )

        if matched:

            messages.append(
                self.format_message(
                    "matched_symptoms",
                    symptoms=", ".join(
                        self.translate_list(
                            "symptoms", matched
                        )
                    )
                )
            )

        if explanation.get("rule_satisfied") is True:

            messages.append(
                self.format_message(
                    "rule_satisfied",
                    disease=disease_name
                )
            )

        if "symptom_coverage" in explanation:

            messages.append(
                self.format_message(
                    "coverage",
                    score=explanation["symptom_coverage"]
                )
            )

        messages.append(
            self.ui("coverage_notice")
        )

        messages.append(
            self.ui("disclaimer")
        )

        return messages

    def get_missing_translations(self):

        return sorted(self.missing_translations)

    def get_language_report(self):

        counts = {
            category: len(
                self.translations[self.current_language]
                .get(category, {})
            )
            for category in self.CATEGORIES
        }

        return {
            "current_language": self.current_language,
            "language_name": self.SUPPORTED_LANGUAGES[
                self.current_language
            ],
            "available_languages": (
                self.get_available_languages()
            ),
            "translation_counts": counts,
            "total_entries": sum(counts.values()),
            "missing_translations": (
                self.get_missing_translations()
            )
        }
