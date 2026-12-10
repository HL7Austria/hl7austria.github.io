# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE BDSST Codes - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE BDSST Codes**

## CodeSystem: AT PreNUDGE BDSST Codes 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes | *Version*:0.1.0 | |
| Active as of 2026-12-10 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeBdsstCodes |

 
Local codes for the BDSST questionnaire, its total score and its five response options. 

 This Code system is referenced in the content logical definition of the following value sets: 

* This CodeSystem is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "at-prenudge-bdsst-codes",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
  "version" : "0.1.0",
  "name" : "AtPrenudgeBdsstCodes",
  "title" : "AT PreNUDGE BDSST Codes",
  "status" : "active",
  "date" : "2026-12-10T11:17:31+00:00",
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
  "description" : "Local codes for the BDSST questionnaire, its total score and its five response options.",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 7,
  "concept" : [{
    "code" : "bdsst",
    "display" : "Brief Daily Stressors Screening Tool (BDSST)"
  },
  {
    "code" : "bdsst-total-score",
    "display" : "BDSST total score"
  },
  {
    "code" : "0",
    "display" : "0 – Gar nicht"
  },
  {
    "code" : "1",
    "display" : "1"
  },
  {
    "code" : "2",
    "display" : "2"
  },
  {
    "code" : "3",
    "display" : "3"
  },
  {
    "code" : "4",
    "display" : "4 – Sehr stark"
  }]
}

```
