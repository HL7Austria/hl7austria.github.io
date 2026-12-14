# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE Health Profile Categories - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE Health Profile Categories**

## CodeSystem: AT PreNUDGE Health Profile Categories 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category | *Version*:0.1.0 | |
| Draft as of 2026-12-14 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeCodeSystemHpCategory |

 
Categories of the PreNUDGE Health Profile. The code is the health-profile key; colour, icon and texts are maintained in the health-profile metadata and joined by this key. 

Categories of the PreNUDGE Health Profile. Profiles and questionnaires refer to them in `useContext` (code `focus`), see [Health Profile categories and indicators](background.md#health-profile-categories-and-indicators) and the [overview on the home page](index.md).

 This Code system is referenced in the content logical definition of the following value sets: 

* This CodeSystem is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "prenudge-hp-category",
  "language" : "en",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
  "version" : "0.1.0",
  "name" : "AtPrenudgeCodeSystemHpCategory",
  "title" : "AT PreNUDGE Health Profile Categories",
  "status" : "draft",
  "experimental" : false,
  "date" : "2026-12-14T23:28:43+00:00",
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
  "description" : "Categories of the PreNUDGE Health Profile. The code is the health-profile key; colour, icon and texts are maintained in the health-profile metadata and joined by this key.",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 12,
  "concept" : [{
    "code" : "alcohol",
    "display" : "Alcohol",
    "designation" : [{
      "language" : "de",
      "value" : "Alkohol"
    }]
  },
  {
    "code" : "anthropometry",
    "display" : "Anthropometry",
    "designation" : [{
      "language" : "de",
      "value" : "Anthropometrie"
    }]
  },
  {
    "code" : "chronic-cough",
    "display" : "Chronic Cough",
    "designation" : [{
      "language" : "de",
      "value" : "Husten"
    }]
  },
  {
    "code" : "nutrition",
    "display" : "Nutrition",
    "designation" : [{
      "language" : "de",
      "value" : "Ernährung"
    }]
  },
  {
    "code" : "physical-activity",
    "display" : "Physical Activity",
    "designation" : [{
      "language" : "de",
      "value" : "Körperliche Aktivität"
    }]
  },
  {
    "code" : "psychosocial-factors",
    "display" : "Psychosocial Factors",
    "designation" : [{
      "language" : "de",
      "value" : "Psychosoziale Faktoren"
    }]
  },
  {
    "code" : "quality-of-life",
    "display" : "Quality of Life",
    "designation" : [{
      "language" : "de",
      "value" : "Lebensqualität"
    }]
  },
  {
    "code" : "self-management",
    "display" : "Self-management",
    "designation" : [{
      "language" : "de",
      "value" : "Selbstmanagement"
    }]
  },
  {
    "code" : "sleep",
    "display" : "Sleep",
    "designation" : [{
      "language" : "de",
      "value" : "Schlaf"
    }]
  },
  {
    "code" : "smoking",
    "display" : "Smoking",
    "designation" : [{
      "language" : "de",
      "value" : "Rauchen"
    }]
  },
  {
    "code" : "sociodemographic-data",
    "display" : "Sociodemographic Data",
    "designation" : [{
      "language" : "de",
      "value" : "Soziodemografische Daten"
    }]
  },
  {
    "code" : "work",
    "display" : "Workability",
    "designation" : [{
      "language" : "de",
      "value" : "Arbeit"
    }]
  }]
}

```
