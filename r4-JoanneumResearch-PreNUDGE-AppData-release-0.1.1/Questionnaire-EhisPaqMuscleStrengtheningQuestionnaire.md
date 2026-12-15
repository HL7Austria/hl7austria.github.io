# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\EHIS-PAQ Q8 / ATHIS PE8: Muskelkräftigungsübungen - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **EHIS-PAQ Q8 / ATHIS PE8: Muskelkräftigungsübungen**

## Questionnaire: EHIS-PAQ Q8 / ATHIS PE8: Muskelkräftigungsübungen 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EhisPaqMuscleStrengtheningQuestionnaire | *Version*:0.9.0 | |
| Active as of 2026-12-15 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:EhisPaqMuscleStrengtheningQuestionnaire |
| **Usage:**Clinical Focus: Physical Activity, Clinical Focus: Muscle-strengthening exercises (units/week) | | |

 
EHIS-PAQ Q8 / ATHIS PE8: number of days per week on which the respondent performs physical activities specifically aimed at building or strengthening muscles (e.g. weight training, resistance-band exercises, bodyweight exercises, squats, push-ups, sit-ups). Answer options use existing ATHIS CodeSystem codes activity-never-or-rarely and activity-1-day through activity-7-days. Two mapping paths to AtPrenudgeObservationMuscleStrengthening are available: (1) directly from this questionnaire via MuscleStrengtheningEhisPaqQuestionnaireResponseToObservation (translates never or less than once a week to 0 sessions/wk and 1–7 days to 1–7 sessions/wk); (2) via MuscleStrengtheningQuantityQuestionnaire and MuscleStrengtheningQuestionnaireResponseToObservation when a numeric quantity answer is preferred. 



## Resource Content

```json
{
  "resourceType" : "Questionnaire",
  "id" : "EhisPaqMuscleStrengtheningQuestionnaire",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-questionnaire"]
  },
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EhisPaqMuscleStrengtheningQuestionnaire",
  "version" : "0.9.0",
  "name" : "EhisPaqMuscleStrengtheningQuestionnaire",
  "title" : "EHIS-PAQ Q8 / ATHIS PE8: Muskelkräftigungsübungen",
  "status" : "active",
  "date" : "2026-12-15T11:44:22+00:00",
  "publisher" : "The PreNUDGE Consortium",
  "contact" : [{
    "name" : "The PreNUDGE Consortium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://prenudge.at"
    }]
  },
  {
    "name" : "The PreNUDGE Consortium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://prenudge.at",
      "use" : "work"
    }]
  }],
  "description" : "EHIS-PAQ Q8 / ATHIS PE8: number of\ndays per week on which the respondent performs physical activities specifically aimed at\nbuilding or strengthening muscles (e.g. weight training, resistance-band exercises,\nbodyweight exercises, squats, push-ups, sit-ups). Answer options use existing ATHIS\nCodeSystem codes activity-never-or-rarely and activity-1-day through activity-7-days. Two mapping paths to\nAtPrenudgeObservationMuscleStrengthening are available: (1) directly from this\nquestionnaire via MuscleStrengtheningEhisPaqQuestionnaireResponseToObservation\n(translates never or less than once a week to 0 sessions/wk and 1–7 days to 1–7\nsessions/wk); (2) via MuscleStrengtheningQuantityQuestionnaire and\nMuscleStrengtheningQuestionnaireResponseToObservation when a numeric quantity answer\nis preferred.",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "physical-activity"
      }]
    }
  },
  {
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-observation",
        "code" : "muscle-strengthening-exercises-units-week"
      }]
    }
  }],
  "item" : [{
    "linkId" : "Q8",
    "text" : "An wie vielen Tagen in einer typischen Woche üben Sie körperliche Aktivitäten aus, die speziell für den Aufbau oder die Kräftigung der Muskulatur gedacht sind? Zum Beispiel Krafttraining oder Kräftigungsübungen (mit Gewichten, Thera-Band, eigenem Körpergewicht), Kniebeugen, Liegestützen oder Sit-ups.",
    "type" : "choice",
    "required" : true,
    "answerOption" : [{
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "activity-never-or-rarely",
        "display" : "Nie oder seltener als einmal pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "activity-1-day",
        "display" : "1 Tag pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "activity-2-days",
        "display" : "2 Tage pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "activity-3-days",
        "display" : "3 Tage pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "activity-4-days",
        "display" : "4 Tage pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "activity-5-days",
        "display" : "5 Tage pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "activity-6-days",
        "display" : "6 Tage pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "activity-7-days",
        "display" : "7 Tage pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "meta-unknown",
        "display" : "Weiß nicht"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "meta-not-stated",
        "display" : "Keine Angabe"
      }
    }],
    "item" : [{
      "linkId" : "Q8-comment",
      "text" : "Haben Sie zu Ihrer Antwort noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string",
      "required" : false
    }]
  }]
}

```
