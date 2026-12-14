# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE Observation Nutrition Vegetable Portions - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE Observation Nutrition Vegetable Portions**

## Resource Profile: AT PreNUDGE Observation Nutrition Vegetable Portions 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-nutrition-vegetableportions-observation | *Version*:0.1.0 | |
| Draft as of 2026-12-14 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeObservationNutritionVegetablePortions |
| **Usage:**Clinical Focus: Nutrition, Clinical Focus: Vegetable consumption (portions/day) | | |

 
Records self-reported portions of vegetables or salad on a typical day, from item DH4 of the PreNUDGE minimal-set questionnaire adapted from ATHIS 2025. The questionnaire records this value for both daily and occasional consumers. Observation code: LOINC 80459-1 'Vegetable servings 24 hour Estimated'. 

**Usages:**

* Examples for this Profile: [Observation/nutrition-vegetableportions-high-example](Observation-nutrition-vegetableportions-high-example.md), [Observation/nutrition-vegetableportions-normal-example](Observation-nutrition-vegetableportions-normal-example.md) and [Observation/nutrition-vegetableportions-not-stated-example](Observation-nutrition-vegetableportions-not-stated-example.md)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.at.fhir.prenudge.appdata.r4|current/StructureDefinition/StructureDefinition-at-prenudge-nutrition-vegetableportions-observation.json)

### Formal Views of Profile Content

 [Description of Profiles, Differentials, Snapshots and how the different presentations work](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](StructureDefinition-at-prenudge-nutrition-vegetableportions-observation.csv), [Excel](StructureDefinition-at-prenudge-nutrition-vegetableportions-observation.xlsx), [Schematron](StructureDefinition-at-prenudge-nutrition-vegetableportions-observation.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "at-prenudge-nutrition-vegetableportions-observation",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-nutrition-vegetableportions-observation",
  "version" : "0.1.0",
  "name" : "AtPrenudgeObservationNutritionVegetablePortions",
  "title" : "AT PreNUDGE Observation Nutrition Vegetable Portions",
  "status" : "draft",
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
  "description" : "Records self-reported portions of vegetables or salad on a typical day, from item DH4 of the PreNUDGE minimal-set questionnaire adapted from ATHIS 2025. The questionnaire records this value for both daily and occasional consumers. Observation code: LOINC 80459-1 'Vegetable servings 24 hour Estimated'.",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition",
        "display" : "Nutrition"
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
        "code" : "vegetable-consumption",
        "display" : "Vegetable consumption (portions/day)"
      }]
    }
  }],
  "fhirVersion" : "4.0.1",
  "mapping" : [{
    "identity" : "workflow",
    "uri" : "http://hl7.org/fhir/workflow",
    "name" : "Workflow Pattern"
  },
  {
    "identity" : "sct-concept",
    "uri" : "http://snomed.info/conceptdomain",
    "name" : "SNOMED CT Concept Domain Binding"
  },
  {
    "identity" : "v2",
    "uri" : "http://hl7.org/v2",
    "name" : "HL7 v2 Mapping"
  },
  {
    "identity" : "rim",
    "uri" : "http://hl7.org/v3",
    "name" : "RIM Mapping"
  },
  {
    "identity" : "w5",
    "uri" : "http://hl7.org/fhir/fivews",
    "name" : "FiveWs Pattern Mapping"
  },
  {
    "identity" : "sct-attr",
    "uri" : "http://snomed.org/attributebinding",
    "name" : "SNOMED CT Attribute Binding"
  }],
  "kind" : "resource",
  "abstract" : false,
  "type" : "Observation",
  "baseDefinition" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-observation",
  "derivation" : "constraint",
  "differential" : {
    "element" : [{
      "id" : "Observation",
      "path" : "Observation",
      "constraint" : [{
        "key" : "nutrition-vegetable-portions-range",
        "severity" : "error",
        "human" : "Vegetable portions per day must be between 1 and 99.",
        "expression" : "value.empty() or (value.ofType(Quantity).value >= 1 and value.ofType(Quantity).value <= 99)",
        "source" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-nutrition-vegetableportions-observation"
      }]
    },
    {
      "id" : "Observation.code",
      "path" : "Observation.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "http://loinc.org",
          "code" : "80459-1",
          "display" : "Vegetable servings 24 hour Estimated"
        }]
      }
    },
    {
      "id" : "Observation.value[x]",
      "path" : "Observation.value[x]",
      "type" : [{
        "code" : "Quantity"
      }]
    },
    {
      "id" : "Observation.value[x].value",
      "path" : "Observation.value[x].value",
      "min" : 1
    },
    {
      "id" : "Observation.value[x].unit",
      "path" : "Observation.value[x].unit",
      "patternString" : "Portionen"
    },
    {
      "id" : "Observation.value[x].system",
      "path" : "Observation.value[x].system",
      "patternUri" : "http://unitsofmeasure.org"
    },
    {
      "id" : "Observation.value[x].code",
      "path" : "Observation.value[x].code",
      "patternCode" : "{serving}"
    },
    {
      "id" : "Observation.derivedFrom",
      "path" : "Observation.derivedFrom",
      "short" : "Reference to the QuestionnaireResponse from which this observation was derived",
      "type" : [{
        "code" : "Reference",
        "targetProfile" : ["http://hl7.org/fhir/StructureDefinition/QuestionnaireResponse"]
      }],
      "mustSupport" : true
    }]
  }
}

```
