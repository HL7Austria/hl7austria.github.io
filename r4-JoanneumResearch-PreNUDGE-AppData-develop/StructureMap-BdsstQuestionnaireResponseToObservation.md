# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\BDSST QuestionnaireResponse to score Observation - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **BDSST QuestionnaireResponse to score Observation**

## StructureMap: BDSST QuestionnaireResponse to score Observation 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/BdsstQuestionnaireResponseToObservation | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:BdsstQuestionnaireResponseToObservation |

 
BDSST QuestionnaireResponse to score Observation 



## Resource Content

```json
{
  "resourceType" : "StructureMap",
  "id" : "BdsstQuestionnaireResponseToObservation",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureMap/BdsstQuestionnaireResponseToObservation",
  "version" : "0.1.0",
  "name" : "BdsstQuestionnaireResponseToObservation",
  "title" : "BDSST QuestionnaireResponse to score Observation",
  "status" : "active",
  "date" : "2026-12-11T13:11:32+00:00",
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
  "description" : "BDSST QuestionnaireResponse to score Observation",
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
    "name" : "BdsstQuestionnaireResponseToObservation",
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
        "variable" : "meta"
      },
      {
        "context" : "meta",
        "contextType" : "variable",
        "element" : "profile",
        "transform" : "copy",
        "parameter" : [{
          "valueString" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-bdsst-score-observation"
        }]
      }]
    },
    {
      "name" : "SetCode",
      "source" : [{
        "context" : "src"
      }],
      "target" : [{
        "context" : "tgt",
        "contextType" : "variable",
        "element" : "code",
        "transform" : "cc",
        "parameter" : [{
          "valueString" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes"
        },
        {
          "valueString" : "bdsst-total-score"
        },
        {
          "valueString" : "BDSST total score"
        }]
      }]
    },
    {
      "name" : "SetEffective",
      "source" : [{
        "context" : "src",
        "element" : "authored",
        "variable" : "authored"
      }],
      "target" : [{
        "context" : "tgt",
        "contextType" : "variable",
        "element" : "effectiveDateTime",
        "variable" : "dt",
        "transform" : "create",
        "parameter" : [{
          "valueString" : "dateTime"
        }]
      },
      {
        "context" : "dt",
        "contextType" : "variable",
        "element" : "value",
        "transform" : "copy",
        "parameter" : [{
          "valueId" : "authored"
        }]
      }]
    },
    {
      "name" : "FindBdsst",
      "source" : [{
        "context" : "src",
        "element" : "item",
        "variable" : "groupItem",
        "condition" : "linkId = 'bdsst'"
      }],
      "rule" : [{
        "name" : "SetQuantity",
        "source" : [{
          "context" : "groupItem",
          "condition" : "%groupItem.item.where(linkId.startsWith('bdsst-q')).answer.valueCoding.count() = 10"
        }],
        "target" : [{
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
            "valueString" : "%groupItem.item.where(linkId.startsWith('bdsst-q')).answer.valueCoding.where(code = '1').count() + (%groupItem.item.where(linkId.startsWith('bdsst-q')).answer.valueCoding.where(code = '2').count() * 2) + (%groupItem.item.where(linkId.startsWith('bdsst-q')).answer.valueCoding.where(code = '3').count() * 3) + (%groupItem.item.where(linkId.startsWith('bdsst-q')).answer.valueCoding.where(code = '4').count() * 4)"
          }]
        },
        {
          "context" : "qty",
          "contextType" : "variable",
          "element" : "unit",
          "transform" : "copy",
          "parameter" : [{
            "valueString" : "score"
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
            "valueString" : "{score}"
          }]
        }]
      }],
      "documentation" : "The server calculates the total from the ten item answers (0-4 each);\r\na total sent by the client is ignored. Without exactly ten answers no value is set."
    }]
  }]
}

```
