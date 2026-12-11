# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE Workability Codes - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE Workability Codes**

## CodeSystem: AT PreNUDGE Workability Codes 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-workability | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeCodeSystemWorkability |

 
Local PreNUDGE codes for the Work Ability Index questionnaire and its items. 

 This Code system is referenced in the content logical definition of the following value sets: 

* This CodeSystem is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "prenudge-workability",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-workability",
  "version" : "0.1.0",
  "name" : "AtPrenudgeCodeSystemWorkability",
  "title" : "AT PreNUDGE Workability Codes",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-11T12:39:56+00:00",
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
  "description" : "Local PreNUDGE codes for the Work Ability Index questionnaire and its items.",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 3,
  "concept" : [{
    "code" : "wai-questionnaire",
    "display" : "Work Ability Index short questionnaire"
  },
  {
    "code" : "wai-current-work-ability",
    "display" : "Current work ability compared with lifetime best"
  },
  {
    "code" : "wai-physical-demands-work-ability",
    "display" : "Current work ability in relation to physical work demands"
  }]
}

```
