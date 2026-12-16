# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Körpergröße, Körpergewicht und Body Mass Index (BMI) - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Körpergröße, Körpergewicht und Body Mass Index (BMI)**

## Questionnaire: Körpergröße, Körpergewicht und Body Mass Index (BMI) 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/BmiQuestionnaire | *Version*:0.9.0 | |
| Active as of 2026-12-16 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:BmiQuestionnaire |
| **Usage:**Clinical Focus: Anthropometry, Clinical Focus: Body-Mass-Index (kg/m²) | | |

 
Questionnaire for self-reporting body height in cm and current body weight in kg. The server-side StructureMap extracts separate height and weight Observations and calculates the BMI Observation from these answers. 



## Resource Content

```json
{
  "resourceType" : "Questionnaire",
  "id" : "BmiQuestionnaire",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-questionnaire"]
  },
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/BmiQuestionnaire",
  "version" : "0.9.0",
  "name" : "BmiQuestionnaire",
  "title" : "Körpergröße, Körpergewicht und Body Mass Index (BMI)",
  "status" : "active",
  "experimental" : false,
  "subjectType" : ["Patient"],
  "date" : "2026-12-16T11:35:24+00:00",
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
  "description" : "Questionnaire for self-reporting body height in cm and current body weight in kg. The server-side StructureMap extracts separate height and weight Observations and calculates the BMI Observation from these answers.",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "anthropometry"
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
        "code" : "body-mass-index"
      }]
    }
  }],
  "item" : [{
    "linkId" : "bmi",
    "text" : "Body Mass Index (BMI)",
    "type" : "group",
    "item" : [{
      "extension" : [{
        "url" : "http://hl7.org/fhir/StructureDefinition/minValue",
        "valueDecimal" : 50
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/maxValue",
        "valueDecimal" : 250
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/maxDecimalPlaces",
        "valueInteger" : 1
      }],
      "linkId" : "height-cm",
      "code" : [{
        "system" : "http://loinc.org",
        "code" : "8302-2",
        "display" : "Body height"
      }],
      "text" : "Wie groß sind Sie in cm?",
      "type" : "decimal",
      "required" : true
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/StructureDefinition/minValue",
        "valueDecimal" : 20
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/maxValue",
        "valueDecimal" : 300
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/maxDecimalPlaces",
        "valueInteger" : 1
      }],
      "linkId" : "weight-kg",
      "code" : [{
        "system" : "http://loinc.org",
        "code" : "29463-7",
        "display" : "Body weight"
      }],
      "text" : "Welches Gewicht in kg haben Sie zurzeit?",
      "type" : "decimal",
      "required" : true
    },
    {
      "linkId" : "comment",
      "text" : "Haben Sie zu Ihren Angaben noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string"
    }]
  }]
}

```
