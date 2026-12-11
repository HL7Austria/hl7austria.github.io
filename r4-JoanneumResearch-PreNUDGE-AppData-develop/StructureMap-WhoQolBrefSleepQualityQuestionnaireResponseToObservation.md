# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\WHOQOL-BREF Q to Sleep Quality O - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **WHOQOL-BREF Q to Sleep Quality O**

## StructureMap: WHOQOL-BREF Q to Sleep Quality O 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/WhoQolBrefSleepQualityQuestionnaireResponseToObservation | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:WhoQolBrefSleepQualityQuestionnaireResponseToObservation |

 
WHOQOL-BREF Q to Sleep Quality O 



## Resource Content

```json
{
  "resourceType" : "StructureMap",
  "id" : "WhoQolBrefSleepQualityQuestionnaireResponseToObservation",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/WhoQolBrefSleepQualityQuestionnaireResponseToObservation",
  "version" : "0.1.0",
  "name" : "WhoQolBrefSleepQualityQuestionnaireResponseToObservation",
  "title" : "WHOQOL-BREF Q to Sleep Quality O",
  "status" : "active",
  "date" : "2026-12-11T07:57:03+00:00",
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
  "description" : "WHOQOL-BREF Q to Sleep Quality O",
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
    "name" : "WhoQolBrefSleepQualityQuestionnaireResponseToObservation",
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
      "name" : "ProcessSection3",
      "source" : [{
        "context" : "src",
        "element" : "item",
        "variable" : "sec3",
        "condition" : "linkId = 'section-3'"
      }],
      "rule" : [{
        "name" : "ProcessQ16",
        "source" : [{
          "context" : "sec3",
          "element" : "item",
          "variable" : "q16Item",
          "condition" : "linkId = 'Q16'"
        }],
        "rule" : [{
          "name" : "ProcessAnswer",
          "source" : [{
            "context" : "q16Item",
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
  }]
}

```
