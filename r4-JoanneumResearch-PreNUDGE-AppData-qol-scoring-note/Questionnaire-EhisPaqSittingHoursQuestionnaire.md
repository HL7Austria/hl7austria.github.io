# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\EHIS-PAQ Q9 / ATHIS PE9: Sitzen und Ruhen - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **EHIS-PAQ Q9 / ATHIS PE9: Sitzen und Ruhen**

## Questionnaire: EHIS-PAQ Q9 / ATHIS PE9: Sitzen und Ruhen 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EhisPaqSittingHoursQuestionnaire | *Version*:0.9.0 | |
| Active as of 2026-12-15 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:EhisPaqSittingHoursQuestionnaire |
| **Usage:**Clinical Focus: Physical Activity, Clinical Focus: Sitting time (hours/day) | | |

 
EHIS-PAQ Q9 / ATHIS PE9: total time spent sitting or resting on a typical day (excluding sleep), captured as two integer sub-items (hours 0–23, minutes 0–60). Mapped to AtPrenudgeObservationSittingHours via SittingHoursQuestionnaireResponseToObservation (hours + minutes/60 → valueQuantity in h). 



## Resource Content

```json
{
  "resourceType" : "Questionnaire",
  "id" : "EhisPaqSittingHoursQuestionnaire",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-questionnaire"]
  },
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EhisPaqSittingHoursQuestionnaire",
  "version" : "0.9.0",
  "name" : "EhisPaqSittingHoursQuestionnaire",
  "title" : "EHIS-PAQ Q9 / ATHIS PE9: Sitzen und Ruhen",
  "status" : "active",
  "date" : "2026-12-15T16:03:39+00:00",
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
  "description" : "EHIS-PAQ Q9 / ATHIS PE9: total time spent sitting or resting on a\ntypical day (excluding sleep), captured as two integer sub-items (hours 0–23,\nminutes 0–60). Mapped to AtPrenudgeObservationSittingHours via\nSittingHoursQuestionnaireResponseToObservation (hours + minutes/60 → valueQuantity\nin h).",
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
        "code" : "sitting-hours-per-day"
      }]
    }
  }],
  "item" : [{
    "linkId" : "Intro_Q9",
    "text" : "Bei der nächsten Frage geht es um die Zeit, die Sie mit Sitzen oder Ruhen verbringen, bei der Arbeit, zu Hause, zur Fortbewegung oder mit Freund:innen, zum Beispiel am Schreibtisch sitzen, mit Freund:innen zusammensitzen.",
    "type" : "display"
  },
  {
    "linkId" : "Q9",
    "code" : [{
      "system" : "http://loinc.org",
      "code" : "87705-0",
      "display" : "Sedentary activity 24 hour"
    }],
    "text" : "Wie viel Zeit verbringen Sie insgesamt an einem typischen Tag mit Sitzen oder Ruhen? Die Zeit, die Sie mit Schlafen verbringen, soll ausgeschlossen werden.",
    "type" : "group",
    "item" : [{
      "linkId" : "Q9-help",
      "text" : "Angabe von Stunden und Minuten pro Tag",
      "type" : "display"
    },
    {
      "linkId" : "Q9-examples",
      "text" : "Beispiele für „Sitzen und Ruhen\" sind: Am Schreibtisch sitzen, Mit der Familie oder mit Freund:innen zusammensitzen, Auto, Bus, Zug fahren, Lesen, Fernsehen",
      "type" : "display"
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/StructureDefinition/minValue",
        "valueInteger" : 0
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/maxValue",
        "valueInteger" : 23
      }],
      "linkId" : "Q9-hours",
      "text" : "Stunden",
      "type" : "integer",
      "required" : true
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/StructureDefinition/minValue",
        "valueInteger" : 0
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/maxValue",
        "valueInteger" : 60
      }],
      "linkId" : "Q9-minutes",
      "text" : "Minuten",
      "type" : "integer",
      "required" : true
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/uv/sdc/StructureDefinition/sdc-questionnaire-calculatedExpression",
        "valueExpression" : {
          "language" : "text/fhirpath",
          "expression" : "(%resource.item.where(linkId='Q9').item.where(linkId='Q9-hours').answer.valueInteger) + (%resource.item.where(linkId='Q9').item.where(linkId='Q9-minutes').answer.valueInteger / 60)"
        }
      }],
      "linkId" : "Q9-total-hours",
      "text" : "Gesamtstunden pro Tag (berechnet)",
      "type" : "decimal",
      "readOnly" : true
    },
    {
      "linkId" : "Q9-comment",
      "text" : "Haben Sie zu Ihrer Antwort noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string",
      "required" : false
    }]
  }]
}

```
