# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE ISCED-based Education Category Codes - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE ISCED-based Education Category Codes**

## CodeSystem: AT PreNUDGE ISCED-based Education Category Codes 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeCodeSystemIsced2011EducationLevel |

 
Local representation of the six ISCED-based answer groups for the highest completed education level used in PreNUDGE. 

 This Code system is referenced in the content logical definition of the following value sets: 

* [AT PreNUDGE ISCED-based Education Category ValueSet](ValueSet-prenudge-isced-2011-education-level.md)



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "prenudge-isced-2011-education-level",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level",
  "version" : "0.1.0",
  "name" : "AtPrenudgeCodeSystemIsced2011EducationLevel",
  "title" : "AT PreNUDGE ISCED-based Education Category Codes",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-11T16:53:29+00:00",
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
  "description" : "Local representation of the six ISCED-based answer groups for the highest completed education level used in PreNUDGE.",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 6,
  "concept" : [{
    "code" : "isced-1",
    "display" : "ISCED 1: Volksschule, Sonderschule"
  },
  {
    "code" : "isced-2",
    "display" : "ISCED 2: Hauptschule, Neue Mittelschule, AHS-Unterstufe"
  },
  {
    "code" : "isced-3",
    "display" : "ISCED 3: AHS-Oberstufe (mit Matura), Polytechnische Schulen, Lehre ohne Matura, berufsbildende Pflichtschulen, berufs- und lehrerbildende mittlere Schulen, sonstige berufsbildende Schulen, Schulen für den medizinisch-technischen Fachdienst"
  },
  {
    "code" : "isced-4",
    "display" : "ISCED 4: Berufsreifeprüfung (Lehre mit Matura), Gesundheits- und Krankenpflegeschule, mittlere und höhere Speziallehrgänge"
  },
  {
    "code" : "isced-5",
    "display" : "ISCED 5: BHS-Abschluss (HAK, HLW, HTL), Meister-, Werkmeister- und Bauhandwerkerschule, Aufbaulehrgänge, Kollegs, berufsbildende Akademie, Universitätslehrgang (unter 2 Jahren)"
  },
  {
    "code" : "isced-6-8",
    "display" : "ISCED 6–8: Bachelor-, Master-, Diplom- und Doktoratstudium"
  }]
}

```
