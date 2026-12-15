# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Sleep Quality Q to O - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Sleep Quality Q to O**

## StructureMap: Sleep Quality Q to O 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/SleepQualityQuestionnaireResponseToObservation | *Version*:0.1.0 | |
| Active as of 2026-12-15 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:SleepQualityQuestionnaireResponseToObservation |

 
Sleep Quality Q to O 



## Resource Content

```json
{
  "resourceType" : "StructureMap",
  "id" : "SleepQualityQuestionnaireResponseToObservation",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/SleepQualityQuestionnaireResponseToObservation",
  "version" : "0.1.0",
  "name" : "SleepQualityQuestionnaireResponseToObservation",
  "title" : "Sleep Quality Q to O",
  "status" : "active",
  "date" : "2026-12-15T10:50:18+00:00",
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
  "description" : "Sleep Quality Q to O",
  "structure" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/QuestionnaireResponse",
    "mode" : "source",
    "alias" : "QR"
  },
  {
    "url" : "http://hl7.org/fhir/StructureDefinition/Observation",
    "mode" : "target",
    "alias" : "Obs"
  }],
  "import" : ["http://hl7.org/fhir/StructureMap/*",
  "https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/QuestionnaireResponseToObservationBase",
  "https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/SleepQualityBase"],
  "group" : [{
    "name" : "SleepQualityQuestionnaireResponseToObservation",
    "typeMode" : "none",
    "documentation" : "TODO: WAECHTER-FUNKTION Obs nur erstellen, wenn Q16 Antwort existiert",
    "input" : [{
      "name" : "src",
      "type" : "QR",
      "mode" : "source"
    },
    {
      "name" : "tgt",
      "type" : "Obs",
      "mode" : "target"
    }],
    "rule" : [{
      "name" : "Base",
      "source" : [{
        "context" : "src"
      }],
      "dependent" : [{
        "name" : "SetObservationBase",
        "variable" : ["src", "tgt"]
      }]
    },
    {
      "name" : "SleepQualityDetails",
      "source" : [{
        "context" : "src"
      }],
      "dependent" : [{
        "name" : "SetSleepQualityObservation",
        "variable" : ["src", "tgt"]
      }]
    },
    {
      "name" : "ProcessQ16",
      "source" : [{
        "context" : "src",
        "element" : "item",
        "variable" : "item",
        "condition" : "linkId = 'Q16'"
      }],
      "rule" : [{
        "name" : "ProcessAnswer",
        "source" : [{
          "context" : "item",
          "element" : "answer",
          "variable" : "answer"
        }],
        "rule" : [{
          "name" : "MapValueCoding",
          "source" : [{
            "context" : "answer",
            "element" : "valueCoding",
            "variable" : "coding"
          }],
          "dependent" : [{
            "name" : "MapWhoQolToLoinc",
            "variable" : ["coding", "tgt"]
          }]
        }]
      }]
    }]
  }]
}

```
