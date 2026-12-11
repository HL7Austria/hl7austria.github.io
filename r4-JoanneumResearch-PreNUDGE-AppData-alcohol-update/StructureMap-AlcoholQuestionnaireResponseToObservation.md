# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Alcohol Use QuestionnaireResponse to APS-based Observation - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Alcohol Use QuestionnaireResponse to APS-based Observation**

## StructureMap: Alcohol Use QuestionnaireResponse to APS-based Observation 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/AlcoholQuestionnaireResponseToObservation | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AlcoholQuestionnaireResponseToObservation |

 
Alcohol Use QuestionnaireResponse to APS-based Observation 



## Resource Content

```json
{
  "resourceType" : "StructureMap",
  "id" : "AlcoholQuestionnaireResponseToObservation",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/AlcoholQuestionnaireResponseToObservation",
  "version" : "0.1.0",
  "name" : "AlcoholQuestionnaireResponseToObservation",
  "title" : "Alcohol Use QuestionnaireResponse to APS-based Observation",
  "status" : "active",
  "date" : "2026-12-11T18:34:40+00:00",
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
  "description" : "Alcohol Use QuestionnaireResponse to APS-based Observation",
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
  "import" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/QuestionnaireResponseToObservationBase"],
  "group" : [{
    "name" : "AlcoholQuestionnaireResponseToObservation",
    "typeMode" : "none",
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
      "name" : "SetProfile",
      "source" : [{
        "context" : "src"
      }],
      "target" : [{
        "context" : "tgt",
        "contextType" : "variable",
        "element" : "meta",
        "variable" : "meta",
        "transform" : "create",
        "parameter" : [{
          "valueString" : "Meta"
        }]
      },
      {
        "context" : "meta",
        "contextType" : "variable",
        "element" : "profile",
        "transform" : "copy",
        "parameter" : [{
          "valueString" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-alcoholuse-observation"
        }]
      }]
    },
    {
      "name" : "SetEffective",
      "source" : [{
        "context" : "src",
        "variable" : "response",
        "condition" : "authored.exists()"
      }],
      "target" : [{
        "context" : "tgt",
        "contextType" : "variable",
        "element" : "effective",
        "variable" : "effective",
        "transform" : "create",
        "parameter" : [{
          "valueString" : "dateTime"
        }]
      },
      {
        "context" : "effective",
        "contextType" : "variable",
        "element" : "value",
        "transform" : "evaluate",
        "parameter" : [{
          "valueString" : "%response.authored.toString()"
        }]
      }],
      "documentation" : "Preserve the supplied precision. A date without a time cannot be copied to issued (instant)."
    },
    {
      "name" : "SetIssuedForDateOnly",
      "source" : [{
        "context" : "src",
        "variable" : "response",
        "condition" : "authored.toString().length() <= 10"
      }],
      "target" : [{
        "context" : "tgt",
        "contextType" : "variable",
        "element" : "issued",
        "transform" : "evaluate",
        "parameter" : [{
          "valueString" : "now()"
        }]
      }]
    },
    {
      "name" : "EstimateDailyAverage",
      "source" : [{
        "context" : "src",
        "variable" : "response"
      }],
      "target" : [{
        "context" : "tgt",
        "contextType" : "variable",
        "element" : "code",
        "variable" : "measure",
        "transform" : "cc",
        "parameter" : [{
          "valueString" : "http://loinc.org"
        },
        {
          "valueString" : "74013-4"
        },
        {
          "valueString" : "Alcoholic drinks per day"
        }]
      },
      {
        "variable" : "drinkingDayRate",
        "transform" : "evaluate",
        "parameter" : [{
          "valueString" : "%response.item.where(linkId = 'alcohol-frequency').answer.value.ofType(Coding).where(system = 'http://snomed.info/sct').code.select(iif($this = '69620002', 13 / 14, iif($this = '307447001', 11 / 14, iif($this = '396113003', 7 / 14, iif($this = '229800002', 3 / 14, iif($this = '307452006', 30 / 365, iif($this = '307450003', 12 / 365, iif($this = '445547001', 6 / 365, iif(($this = '105542008') or ($this = '783261004'), 0, {}))))))))).toDecimal()"
        }]
      },
      {
        "variable" : "drinksOnDrinkingDay",
        "transform" : "evaluate",
        "parameter" : [{
          "valueString" : "%response.item.where(linkId = 'alcohol-drinks-per-drinking-day').answer.value.ofType(Coding).where(system = 'https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day').code.select(iif($this = '16-or-more', 16, iif($this = '10-15', 25 / 2, iif($this = '6-9', 15 / 2, iif($this = '4-5', 9 / 2, iif($this = '3', 3, iif($this = '2', 2, iif($this = '1', 1, iif($this = '0', 0, {}))))))))).toDecimal()"
        }]
      }],
      "rule" : [{
        "name" : "SetEstimatedDailyAverage",
        "source" : [{
          "context" : "response",
          "variable" : "answers",
          "condition" : "(%drinkingDayRate > 0) and (%drinksOnDrinkingDay > 0)"
        }],
        "target" : [{
          "context" : "measure",
          "contextType" : "variable",
          "element" : "text",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "Estimated average alcoholic drinks per calendar day over the previous 12 months"
          }]
        },
        {
          "context" : "tgt",
          "contextType" : "variable",
          "element" : "value",
          "variable" : "qty",
          "transform" : "create",
          "parameter" : [{
            "valueString" : "Quantity"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "value",
          "transform" : "evaluate",
          "parameter" : [{
            "valueString" : "(%drinkingDayRate * %drinksOnDrinkingDay).round(2)"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "unit",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "drinks/day"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "system",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "http://unitsofmeasure.org"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "code",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "{drinks}/d"
          }]
        },
        {
          "context" : "tgt",
          "contextType" : "variable",
          "element" : "note",
          "variable" : "estimate",
          "transform" : "create",
          "parameter" : [{
            "valueString" : "Annotation"
          }]
        },
        {
          "context" : "estimate",
          "contextType" : "variable",
          "element" : "text",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "Estimated average per calendar day over the 12 months before assessment, based on self-reported frequency and quantity categories."
          }]
        }],
        "documentation" : "The note uses a fixed literal. See MaLaC-HD issue #128 for mapping a FHIR string to Annotation.text.\r\nhttps://gitlab.com/cdehealth/malac-hd/-/issues/128\r\nDrinkers: frequency x quantity."
      },
      {
        "name" : "SetNonDrinker",
        "source" : [{
          "context" : "response",
          "variable" : "answers",
          "condition" : "%drinkingDayRate = 0"
        }],
        "target" : [{
          "context" : "measure",
          "contextType" : "variable",
          "element" : "text",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "Estimated average alcoholic drinks per calendar day over the previous 12 months"
          }]
        },
        {
          "context" : "tgt",
          "contextType" : "variable",
          "element" : "value",
          "variable" : "qty",
          "transform" : "create",
          "parameter" : [{
            "valueString" : "Quantity"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "value",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "0"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "unit",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "drinks/day"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "system",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "http://unitsofmeasure.org"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "code",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "{drinks}/d"
          }]
        },
        {
          "context" : "tgt",
          "contextType" : "variable",
          "element" : "note",
          "variable" : "estimate",
          "transform" : "create",
          "parameter" : [{
            "valueString" : "Annotation"
          }]
        },
        {
          "context" : "estimate",
          "contextType" : "variable",
          "element" : "text",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "Estimated average per calendar day over the 12 months before assessment, based on self-reported frequency and quantity categories."
          }]
        }],
        "documentation" : "Non-drinkers (never, or not in the last 12 months): 0, whether or not the quantity item was answered.\r\nThe quantity item is only enabled for drinkers."
      },
      {
        "name" : "SetAbsentDailyAverage",
        "source" : [{
          "context" : "response",
          "variable" : "answers",
          "condition" : "%drinkingDayRate.empty() or ((%drinkingDayRate > 0) and (%drinksOnDrinkingDay.empty() or (%drinksOnDrinkingDay = 0)))"
        }],
        "target" : [{
          "context" : "tgt",
          "contextType" : "variable",
          "element" : "dataAbsentReason",
          "transform" : "cc",
          "parameter" : [{
            "valueString" : "http://terminology.hl7.org/CodeSystem/data-absent-reason"
          },
          {
            "valueString" : "unknown"
          },
          {
            "valueString" : "Unknown"
          }]
        }]
      }],
      "documentation" : "Use category midpoints. The two open frequency categories are represented by\r\n6.5 days/week (daily or almost daily) and 6 days/year (less than monthly).\r\nThe open quantity category 16 or more is represented by 16.\r\nKeep eight decimal places on the frequency numerators so the HL7 engine\r\nretains enough precision during division. Round the estimate after multiplication."
    }]
  }]
}

```
