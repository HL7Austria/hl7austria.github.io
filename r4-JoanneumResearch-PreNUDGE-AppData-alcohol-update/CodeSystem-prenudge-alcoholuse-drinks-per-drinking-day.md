# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE Alcoholic Drinks per Typical Drinking Day Categories - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE Alcoholic Drinks per Typical Drinking Day Categories**

## CodeSystem: AT PreNUDGE Alcoholic Drinks per Typical Drinking Day Categories 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeAlcoholDrinksPerDrinkingDayCS |

 
Answer categories for the typical drinking day quantity question in the PreNUDGE Health Profile. 

 This Code system is referenced in the content logical definition of the following value sets: 

* This CodeSystem is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "prenudge-alcoholuse-drinks-per-drinking-day",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-alcoholuse-drinks-per-drinking-day",
  "version" : "0.1.0",
  "name" : "AtPrenudgeAlcoholDrinksPerDrinkingDayCS",
  "title" : "AT PreNUDGE Alcoholic Drinks per Typical Drinking Day Categories",
  "status" : "active",
  "experimental" : false,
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
  "description" : "Answer categories for the typical drinking day quantity question in the PreNUDGE Health Profile.",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 8,
  "concept" : [{
    "code" : "16-or-more",
    "display" : "16 oder mehr Getränke/Gläser pro Tag"
  },
  {
    "code" : "10-15",
    "display" : "10–15 Getränke/Gläser pro Tag"
  },
  {
    "code" : "6-9",
    "display" : "6–9 Getränke/Gläser pro Tag"
  },
  {
    "code" : "4-5",
    "display" : "4–5 Getränke/Gläser pro Tag"
  },
  {
    "code" : "3",
    "display" : "3 Getränke/Gläser pro Tag"
  },
  {
    "code" : "2",
    "display" : "2 Getränke/Gläser pro Tag"
  },
  {
    "code" : "1",
    "display" : "1 Getränk/Glas pro Tag"
  },
  {
    "code" : "0",
    "display" : "0 Getränk/Glas pro Tag"
  }]
}

```
