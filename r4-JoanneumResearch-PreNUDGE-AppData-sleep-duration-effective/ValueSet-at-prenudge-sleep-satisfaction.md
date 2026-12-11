# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE Sleep Satisfaction Answers - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE Sleep Satisfaction Answers**

## ValueSet: AT PreNUDGE Sleep Satisfaction Answers 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/ValueSet/at-prenudge-sleep-satisfaction | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeValueSetSleepSatisfaction |

 
The five answers from the WHOQOL-BREF Q16 LOINC answer list LL6072-4. 

 **References** 

* [AT PreNUDGE Observation Sleep Quality](StructureDefinition-at-prenudge-sleep-quality-observation.md)

### Logical Definition (CLD)

 

### Expansion

-------

 Explanation of the columns that may appear on this page: 

| | |
| :--- | :--- |
| Level | A few code lists that FHIR defines are hierarchical - each code is assigned a level. In this scheme, some codes are under other codes, and imply that the code they are under also applies |
| System | The source of the definition of the code (when the value set draws in codes defined elsewhere) |
| Code | The code (used as the code in the resource instance) |
| Display | The display (used in the*display*element of a[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)). If there is no display, implementers should not simply display the code, but map the concept into their application |
| Definition | An explanation of the meaning of the concept |
| Comments | Additional notes about how to use the code |



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "at-prenudge-sleep-satisfaction",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/ValueSet/at-prenudge-sleep-satisfaction",
  "version" : "0.1.0",
  "name" : "AtPrenudgeValueSetSleepSatisfaction",
  "title" : "AT PreNUDGE Sleep Satisfaction Answers",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-11T19:49:54+00:00",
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
  "description" : "The five answers from the WHOQOL-BREF Q16 LOINC answer list LL6072-4.",
  "compose" : {
    "include" : [{
      "system" : "http://loinc.org",
      "concept" : [{
        "code" : "LA14638-3",
        "display" : "Very dissatisfied"
      },
      {
        "code" : "LA29496-9",
        "display" : "Dissatisfied"
      },
      {
        "code" : "LA31733-1",
        "display" : "Neither satisfied nor dissatisfied"
      },
      {
        "code" : "LA29495-1",
        "display" : "Satisfied"
      },
      {
        "code" : "LA14642-5",
        "display" : "Very satisfied"
      }]
    }]
  }
}

```
