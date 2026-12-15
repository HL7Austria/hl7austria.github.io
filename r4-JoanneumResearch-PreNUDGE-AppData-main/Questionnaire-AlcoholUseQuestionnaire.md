# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Alkoholkonsum im letzten Jahr - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Alkoholkonsum im letzten Jahr**

## Questionnaire: Alkoholkonsum im letzten Jahr 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/AlcoholUseQuestionnaire | *Version*:0.9.0 | |
| Active as of 2026-12-15 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AlcoholUseQuestionnaire |
| **Usage:**Clinical Focus: Alcohol, Clinical Focus: Alcohol consumption frequency (days/week or drinks/day) | | |

 
PreNUDGE Health Profile questionnaire for drinking frequency in the last 12 months (ATHIS AL1) and the consumption category on a typical drinking day. 



## Resource Content

```json
{
  "resourceType" : "Questionnaire",
  "id" : "AlcoholUseQuestionnaire",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-questionnaire"]
  },
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/AlcoholUseQuestionnaire",
  "version" : "0.9.0",
  "name" : "AlcoholUseQuestionnaire",
  "title" : "Alkoholkonsum im letzten Jahr",
  "status" : "active",
  "subjectType" : ["Patient"],
  "date" : "2026-12-15T11:55:22+00:00",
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
  "description" : "PreNUDGE Health Profile questionnaire for drinking frequency in the last 12 months (ATHIS AL1) and the consumption category on a typical drinking day.",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "alcohol"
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
        "code" : "alcohol-consumption-frequency-and-amount"
      }]
    }
  }],
  "item" : [{
    "linkId" : "alcohol-frequency",
    "text" : "Wie oft haben Sie in den letzten zwölf Monaten Alkohol getrunken?",
    "type" : "choice",
    "required" : true,
    "answerValueSet" : "https://fhir.hl7.at/prenudge/appdata/r4/ValueSet/prenudge-alcoholuse-frequency",
    "item" : [{
      "linkId" : "comment",
      "text" : "Haben Sie zu Ihrer Antwort noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string"
    }]
  },
  {
    "linkId" : "alcohol-drinks-per-drinking-day",
    "text" : "Wie viele Getränke trinken Sie im Durchschnitt an einem solchen Tag, wenn Sie Alkohol trinken? 1 Glas = 0,3 l Bier, 1/8 l Wein, 4 cl Spirituosen",
    "type" : "choice",
    "enableWhen" : [{
      "question" : "alcohol-frequency",
      "operator" : "!=",
      "answerCoding" : {
        "system" : "http://snomed.info/sct",
        "code" : "105542008"
      }
    },
    {
      "question" : "alcohol-frequency",
      "operator" : "!=",
      "answerCoding" : {
        "system" : "http://snomed.info/sct",
        "code" : "783261004"
      }
    }],
    "enableBehavior" : "all",
    "required" : true,
    "answerOption" : [{
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
        "code" : "16-or-more",
        "display" : "16 oder mehr Getränke/Gläser pro Tag"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
        "code" : "10-15",
        "display" : "10–15 Getränke/Gläser pro Tag"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
        "code" : "6-9",
        "display" : "6–9 Getränke/Gläser pro Tag"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
        "code" : "4-5",
        "display" : "4–5 Getränke/Gläser pro Tag"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
        "code" : "3",
        "display" : "3 Getränke/Gläser pro Tag"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
        "code" : "2",
        "display" : "2 Getränke/Gläser pro Tag"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
        "code" : "1",
        "display" : "1 Getränk/Glas pro Tag"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
        "code" : "0",
        "display" : "0 Getränk/Glas pro Tag"
      }
    }],
    "item" : [{
      "linkId" : "alcohol-quantity-comment",
      "text" : "Haben Sie zu Ihrer Antwort noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string"
    }]
  }]
}

```
