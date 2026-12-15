# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Whooley Questions - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Whooley Questions**

## Questionnaire: Whooley Questions 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/WhooleyQuestionnaire | *Version*:0.9.0 | |
| Active as of 2026-12-15 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:WhooleyQuestionnaire |
| **Usage:**Clinical Focus: Psychosocial Factors, Clinical Focus: Self-reported emotional burden | | |
| **Copyright/Legal**: Based on the Nationale VersorgungsLeitlinie (NVL) Depression, AWMF nvl-005. https://register.awmf.org/de/leitlinien/detail/nvl-005 | | |

 
Short screening for emotional burden and depressive disorders (Whooley Questions, yes/no) as referenced in the Nationale VersorgungsLeitlinie (NVL) Depression (AWMF nvl-005, https://register.awmf.org/de/leitlinien/detail/nvl-005). Reference period: last month. When both questions are answered 'Yes', the instrument identifies depressive disorders with a sensitivity of 96% and a specificity of 57%. 



## Resource Content

```json
{
  "resourceType" : "Questionnaire",
  "id" : "WhooleyQuestionnaire",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-questionnaire"]
  },
  "language" : "de-AT",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/WhooleyQuestionnaire",
  "version" : "0.9.0",
  "name" : "WhooleyQuestionnaire",
  "title" : "Whooley Questions",
  "status" : "active",
  "subjectType" : ["Patient"],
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
  "description" : "Short screening for emotional burden and depressive disorders (Whooley Questions, yes/no) as referenced in the Nationale VersorgungsLeitlinie (NVL) Depression (AWMF nvl-005, https://register.awmf.org/de/leitlinien/detail/nvl-005). Reference period: last month. When both questions are answered 'Yes', the instrument identifies depressive disorders with a sensitivity of 96% and a specificity of 57%.",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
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
        "code" : "self-reported-emotional-burden"
      }]
    }
  }],
  "copyright" : "Based on the Nationale VersorgungsLeitlinie (NVL) Depression, AWMF nvl-005. https://register.awmf.org/de/leitlinien/detail/nvl-005",
  "item" : [{
    "linkId" : "whooley",
    "text" : "Whooley Questions",
    "type" : "group",
    "item" : [{
      "linkId" : "whooley-q1",
      "text" : "Fühlten Sie sich im letzten Monat häufig niedergeschlagen, traurig, bedrückt oder hoffnungslos?",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "http://snomed.info/sct",
          "code" : "373066001",
          "display" : "Ja"
        }
      },
      {
        "valueCoding" : {
          "system" : "http://snomed.info/sct",
          "code" : "373067005",
          "display" : "Nein"
        }
      }]
    },
    {
      "linkId" : "whooley-q2",
      "text" : "Hatten Sie im letzten Monat deutlich weniger Lust und Freude an Dingen, die Sie sonst gerne tun?",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "http://snomed.info/sct",
          "code" : "373066001",
          "display" : "Ja"
        }
      },
      {
        "valueCoding" : {
          "system" : "http://snomed.info/sct",
          "code" : "373067005",
          "display" : "Nein"
        }
      }]
    },
    {
      "linkId" : "whooley-comment",
      "text" : "Haben Sie zu Ihren Antworten noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string"
    }]
  }]
}

```
