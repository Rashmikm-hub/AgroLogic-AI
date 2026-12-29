# AgroLogic AI - Bilingual Visual Symptom Guide

## 1. Overview

The Visual Symptom Guide provides educational
crop disease reference photographs and bilingual
symptom descriptions for farmers.

It extends the existing symbolic expert system
without replacing the Prolog inference engine.

## 2. Knowledge Coverage

| Category | Total |
|---|---:|
| Crops | 4 |
| Diseases | 12 |
| Unique symptoms | 42 |
| English symptom descriptions | 42 |
| Sinhala symptom descriptions | 42 |
| Image registry slots | 58 |
| Available crop photographs | 4 |
| Available disease photographs | 12 |
| Total available photographs | 16 |
| Pending individual symptom photographs | 42 |

## 3. Core Capabilities

- Crop-specific disease browsing.
- Bilingual disease profiles.
- Bilingual symptom descriptions.
- Local JPEG reference photographs.
- English and Sinhala search.
- Case-insensitive search.
- Crop-specific search filtering.
- Shared symptom discovery.
- Related disease photograph retrieval.
- Image attribution and licensing information.
- Offline image availability.

## 4. Architecture

The Visual Guide combines information from:

- Prolog knowledge base export.
- English localization dictionary.
- Sinhala localization dictionary.
- Symptom description dataset.
- Local image registry.
- Image attribution metadata.

The data builder generates a structured guide
dataset for consumption by the Visual Guide Engine
and future graphical interfaces.

## 5. Integration Workflow

1. Export agricultural knowledge from Prolog.
2. Load bilingual translations.
3. Load symptom descriptions.
4. Validate local photographic assets.
5. Associate photographs with knowledge identifiers.
6. Generate structured visual guide data.
7. Retrieve and search localized guide profiles.
8. Display profiles through the user interface.

## 6. Image Sources and Licensing

The photographs originate from openly licensed
or identified public-domain sources, including:

- Wikimedia Commons.
- USDA Agricultural Research Service.
- Bugwood Network.
- PlantVillage.
- Scientific Reports.

The 16 JPEG files are stored locally and their
source image bytes are preserved.

Third-party images retain their respective licenses.

Copyright ownership is not claimed by AgroLogic AI.

Attribution and license conditions must be preserved
when redistributing the project or displaying images.

Detailed information is available in:

- assets/images/IMAGE_CREDITS.md
- assets/images/IMAGE_MANIFEST.json
- assets/images/IMAGE_SOURCES.md

## 7. Image Integrity

Each included image has a SHA-256 checksum.

The registration and validation processes check:

- Local file existence.
- JPEG file format.
- Image checksum.
- Knowledge identifier associations.
- Author and license metadata.

The generated guide uses local file paths rather
than remote images for application display.

## 8. Evidence and Image Limitations

An associated disease photograph is not necessarily
an exact illustration of every known symptom.

If an individual symptom photograph is unavailable,
the system may retrieve related disease photographs.

Related photographs are explicitly identified as
disease references, not exact symptom photographs.

Agricultural expert verification remains pending.

## 9. Bilingual Support

The guide supports two languages:

- English (en).
- Sinhala (si).

Changing the display language does not alter
the underlying knowledge identifiers or logical rules.

## 10. Academic Significance

The Visual Symptom Guide demonstrates:

- Structured knowledge representation.
- Knowledge integration.
- Entity relationship discovery.
- Symbolic knowledge retrieval.
- Multilingual knowledge presentation.
- Reuse of existing domain knowledge.

The component uses explicit knowledge relationships,
not image classification or computer vision inference.

## 11. Automated Testing

The Visual Guide test suite contains 30 tests
covering:

- Data coverage.
- Crop and disease retrieval.
- Symptom retrieval.
- Shared symptom relationships.
- English and Sinhala search.
- Language switching.
- Invalid input handling.
- Image integrity.
- Source attribution.
- Related photograph fallback behavior.
- Data mutation protection.

Result: 30/30 automated tests passed.

## 12. Execution Commands

Build the visual guide:

    python -m visual_guide.build_guide

Run the demonstration:

    python -m visual_guide.guide_engine

Run automated tests:

    python -m unittest discover -s tests -p "test_visual_guide.py" -v

## 13. Implementation Files

- visual_guide/__init__.py
- visual_guide/build_guide.py
- visual_guide/guide_engine.py
- visual_guide/register_photos.py
- visual_guide/image_registry.json
- visual_guide/symptom_descriptions.json
- visual_guide/guide_data.json
- tests/test_visual_guide.py
- assets/images/IMAGE_CREDITS.md
- assets/images/IMAGE_MANIFEST.json

## 14. Limitations and Future Development

- The current release contains 16 photographs.
- Individual symptom photographs remain pending.
- Future photographs require source and license review.
- Agricultural domain expert validation is required.
- The engine does not diagnose diseases from images.
- Graphical interface integration remains pending.

This component is intended for educational advisory
purposes and is not a substitute for professional
agricultural diagnosis.

