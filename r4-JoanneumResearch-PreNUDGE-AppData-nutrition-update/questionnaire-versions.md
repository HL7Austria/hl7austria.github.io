# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Questionnaire Versions - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* **Questionnaire Versions**

## Questionnaire Versions

Every questionnaire of this IG carries its **own version**, independent of the IG version. A QuestionnaireResponse references the answered questionnaire **with its version**:

```
"questionnaire": "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/WhoQolBrefQuestionnaire|0.9.0"

```

The profile [AT PreNUDGE Questionnaire Response](StructureDefinition-at-prenudge-questionnaireresponse.md) checks this with the invariant `at-prenudge-qr-versioned`. For now it is a warning. It becomes an error once all data providers send `url|version`. Responses without a version are treated as "version unknown".

### Current versions

| | | | |
| :--- | :--- | :--- | :--- |
| [AlcoholUseQuestionnaire](Questionnaire-AlcoholUseQuestionnaire.md) | Alkoholkonsum im letzten Jahr | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/AlcoholUseQuestionnaire|0.9.0` |
| [WorkAbilityIndexQuestionnaire](Questionnaire-WorkAbilityIndexQuestionnaire.md) | Arbeitsfähigkeit (WAI Kurzmodul) | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/WorkAbilityIndexQuestionnaire|0.9.0` |
| [BloodGlucoseQuestionnaire](Questionnaire-BloodGlucoseQuestionnaire.md) | Blutzucker bei der letzten Messung | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/BloodGlucoseQuestionnaire|0.9.0` |
| [BdsstQuestionnaire](Questionnaire-BdsstQuestionnaire.md) | Brief Daily Stressors Screening Tool (BDSST) | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/BdsstQuestionnaire|0.9.0` |
| [SleepDurationQuestionnaire](Questionnaire-SleepDurationQuestionnaire.md) | Durchschnittliche Schlafdauer pro Nacht | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/SleepDurationQuestionnaire|0.9.0` |
| [EhisPaqMuscleStrengtheningQuestionnaire](Questionnaire-EhisPaqMuscleStrengtheningQuestionnaire.md) | EHIS-PAQ Q8 / ATHIS PE8: Muskelkräftigungsübungen | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EhisPaqMuscleStrengtheningQuestionnaire|0.9.0` |
| [EhisPaqSittingHoursQuestionnaire](Questionnaire-EhisPaqSittingHoursQuestionnaire.md) | EHIS-PAQ Q9 / ATHIS PE9: Sitzen und Ruhen | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EhisPaqSittingHoursQuestionnaire|0.9.0` |
| [EhisPaqPhysicalActivityQuestionnaire](Questionnaire-EhisPaqPhysicalActivityQuestionnaire.md) | EHIS-PAQ/ATHIS: Körperliche Aktivität | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EhisPaqPhysicalActivityQuestionnaire|0.9.0` |
| [StepCountEhisPaqQuestionnaire](Questionnaire-StepCountEhisPaqQuestionnaire.md) | EHIS-PAQ/ATHIS: Zu-Fuß-Gehen | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/StepCountEhisPaqQuestionnaire|0.9.0` |
| [EducationQuestionnaire](Questionnaire-EducationQuestionnaire.md) | Höchster abgeschlossener Bildungsabschluss | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EducationQuestionnaire|0.9.0` |
| [NutritionSugarSaltyQuestionnaire](Questionnaire-NutritionSugarSaltyQuestionnaire.md) | Konsumhäufigkeit fett-, zucker- und salzreicher Lebensmittel und energiereicher Getränke | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/NutritionSugarSaltyQuestionnaire|0.9.0` |
| [BmiQuestionnaire](Questionnaire-BmiQuestionnaire.md) | Körpergröße, Körpergewicht und Body Mass Index (BMI) | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/BmiQuestionnaire|0.9.0` |
| [MuscleStrengtheningQuantityQuestionnaire](Questionnaire-MuscleStrengtheningQuantityQuestionnaire.md) | Muskelkräftigungs-Trainingseinheiten pro Woche (numerisch) | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/MuscleStrengtheningQuantityQuestionnaire|0.9.0` |
| [NutritionFruitVegetableQuestionnaire](Questionnaire-NutritionFruitVegetableQuestionnaire.md) | Portionen Obst und Gemüse pro Tag | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/NutritionFruitVegetableQuestionnaire|0.9.0` |
| [SmokingStatusQuestionnaire](Questionnaire-SmokingStatusQuestionnaire.md) | Rauchstatus und Nikotinkonsum | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/SmokingStatusQuestionnaire|0.9.0` |
| [SleepQualityQuestionnaire](Questionnaire-SleepQualityQuestionnaire.md) | Schlafqualität – Selbsteinschätzung (WHOQOL-BREF Q16) | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/SleepQualityQuestionnaire|0.9.0` |
| [StepCountQuantityQuestionnaire](Questionnaire-StepCountQuantityQuestionnaire.md) | Schrittzahl am heutigen Tag | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/StepCountQuantityQuestionnaire|0.9.0` |
| [WhooleyQuestionnaire](Questionnaire-WhooleyQuestionnaire.md) | Whooley Questions | 0.9.0 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/WhooleyQuestionnaire|0.9.0` |
| [WhoQolBrefQuestionnaire](Questionnaire-WhoQolBrefQuestionnaire.md) | WHOQOL-BREF Lebensstil Selbsteinschätzung | 0.9.1 | `https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/WhoQolBrefQuestionnaire|0.9.1` |

### Versioning rules

A questionnaire keeps its canonical URL. Its version follows [semantic versioning](https://semver.org/):

* **Patch** (0.9.0 → 0.9.1): typos and wording without a change of meaning.
* **Minor** (0.9.0 → 0.10.0): new optional questions, additional answer options, changed help texts. Any change that requires a change of the StructureMap is at least minor.
* **Major** (0.9.0 → 1.0.0): changed or removed `linkId`s, changed item types, new required questions, removed answer codes, changed meaning, scale or scoring, changed `enableWhen` logic that alters which questions are asked.

A new canonical URL is used only for a different instrument.

All questionnaires start at **0.9.0**. Version 1.0.0 follows once the content is agreed with the medical partners.

Older versions are not kept as separate files in this IG. They remain available in the published IG packages, in the Git history and on the PreNUDGE FHIR server, which keeps every installed version of a questionnaire.

The build checks that a questionnaire whose content changed has a higher version and that the examples reference the current version (`scripts/questionnaire_versions.py`).

### History

| | | | |
| :--- | :--- | :--- | :--- |
| 2026-12-15 | WhoQolBrefQuestionnaire | 0.9.1 | Description: deviation from the WHO scoring, all 26 items required, no minimum-items rules ([#89](https://github.com/HL7Austria/JoanneumResearch-PreNUDGE-AppData-R4/issues/89)). |
| 2026-12-15 | all | 0.9.0 | Start of questionnaire versioning ([#72](https://github.com/HL7Austria/JoanneumResearch-PreNUDGE-AppData-R4/issues/72)). WHOQOL-BREF was previously labelled 1.0.0 but published as 0.1.0. |
| 2026-12-15 | [NutritionSugarSaltyQuestionnaire](Questionnaire-NutritionSugarSaltyQuestionnaire.md) | 0.9.1 | Update the display text for the combined food and drink frequency question ([Health Profile #9](https://github.com/jr-health/prenudge-health-profile/issues/9)). |
| 2026-12-15 | [NutritionFruitVegetableQuestionnaire](Questionnaire-NutritionFruitVegetableQuestionnaire.md) | 0.10.0 | Allow 0 portions in DH2 and DH4 ([Health Profile #10](https://github.com/jr-health/prenudge-health-profile/issues/10)). |

