# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE WHOQOL-BREF Scores - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE WHOQOL-BREF Scores**

## CodeSystem: AT PreNUDGE WHOQOL-BREF Scores 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/whoqol-bref-score | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:WHOQOLBrefScore |

 
PreNUDGE codes for WHOQOL-BREF scores that have no standard code. Q1 and Q2 transformed to 0–100 correspond to the variables f1b and f2b of the WHO scoring syntax (https://www.who.int/tools/whoqol/whoqol-bref). The property loinc-item names the LOINC code of the underlying item. That LOINC code covers the ordinal answer (1–5), not the transformed score, and is therefore not used as the score code. 

 This Code system is referenced in the content logical definition of the following value sets: 

* [AT PreNUDGE WHOQOL-BREF Score Type ValueSet](ValueSet-prenudge-whoqol-bref-score-type.md)



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "whoqol-bref-score",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/whoqol-bref-score",
  "version" : "0.1.0",
  "name" : "WHOQOLBrefScore",
  "title" : "AT PreNUDGE WHOQOL-BREF Scores",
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
  "description" : "PreNUDGE codes for WHOQOL-BREF scores that have no standard code. Q1 and Q2 transformed to 0–100 correspond to the variables f1b and f2b of the WHO scoring syntax (https://www.who.int/tools/whoqol/whoqol-bref). The property loinc-item names the LOINC code of the underlying item. That LOINC code covers the ordinal answer (1–5), not the transformed score, and is therefore not used as the score code.",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 2,
  "property" : [{
    "code" : "loinc-item",
    "description" : "LOINC code of the WHOQOL-BREF item the score is derived from (codes the ordinal answer 1–5).",
    "type" : "Coding"
  }],
  "concept" : [{
    "code" : "q1-score",
    "display" : "Q1 overall quality of life (0–100)",
    "definition" : "WHOQOL-BREF Q1 (G1) transformed to 0–100: (Q1 − 1) × 25. WHO scoring syntax variable f1b. Derived from LOINC 98918-6 \"Quality of life in last 2 weeks\".",
    "property" : [{
      "code" : "loinc-item",
      "valueCoding" : {
        "system" : "http://loinc.org",
        "code" : "98918-6",
        "display" : "Quality of life in last 2 weeks"
      }
    }]
  },
  {
    "code" : "q2-score",
    "display" : "Q2 satisfaction with health (0–100)",
    "definition" : "WHOQOL-BREF Q2 (G4) transformed to 0–100: (Q2 − 1) × 25. WHO scoring syntax variable f2b. Derived from LOINC 98919-4 \"Satisfaction with health in last 2 weeks\".",
    "property" : [{
      "code" : "loinc-item",
      "valueCoding" : {
        "system" : "http://loinc.org",
        "code" : "98919-4",
        "display" : "Satisfaction with health in last 2 weeks"
      }
    }]
  }]
}

```
