# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE Observation WHOQOL-BREF Score - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE Observation WHOQOL-BREF Score**

## Resource Profile: AT PreNUDGE Observation WHOQOL-BREF Score 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-whoqol-bref-score-observation | *Version*:0.1.0 | |
| Draft as of 2026-12-14 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeObservationWHOQOLBrefScore |
| **Usage:**Clinical Focus: Quality of Life, Clinical Focus: Quality of Life (0-100 Score) | | |

 
Observation profile for recording WHOQOL-BREF scores. All scores are recorded as components on a 0–100 scale; Observation.value is not used. 
The four domain scores and the single items Q1 and Q2 follow the WHO scoring syntax (WHOQOL-BREF.SPS, variables dom1b–dom4b, f1b and f2b). 
**PreNUDGE extension:** the component `generalized` is not part of the WHO 0–100 output. The WHO syntax computes `overall` = mean(Q1, Q2) × 4 on a 4–20 scale only. PreNUDGE transforms it to 0–100 with the same formula used for the domains: (overall − 4) × 100/16, which equals (mean(Q1, Q2) − 1) × 25. 
LOINC 98944-2 "Total score [WHOQOL_BREF]" is not used: the WHO scoring defines no total score across all items. 

**Usages:**

* Examples for this Profile: [Observation/whoqol-bref-score-example](Observation-whoqol-bref-score-example.md)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.at.fhir.prenudge.appdata.r4|current/StructureDefinition/StructureDefinition-at-prenudge-whoqol-bref-score-observation.json)

### Formal Views of Profile Content

 [Description of Profiles, Differentials, Snapshots and how the different presentations work](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](StructureDefinition-at-prenudge-whoqol-bref-score-observation.csv), [Excel](StructureDefinition-at-prenudge-whoqol-bref-score-observation.xlsx), [Schematron](StructureDefinition-at-prenudge-whoqol-bref-score-observation.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "at-prenudge-whoqol-bref-score-observation",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-whoqol-bref-score-observation",
  "version" : "0.1.0",
  "name" : "AtPrenudgeObservationWHOQOLBrefScore",
  "title" : "AT PreNUDGE Observation WHOQOL-BREF Score",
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
  "description" : "Observation profile for recording WHOQOL-BREF scores. All scores are recorded as components on a 0–100 scale; Observation.value is not used.\n\nThe four domain scores and the single items Q1 and Q2 follow the WHO scoring syntax (WHOQOL-BREF.SPS, variables dom1b–dom4b, f1b and f2b).\n\n**PreNUDGE extension:** the component `generalized` is not part of the WHO 0–100 output. The WHO syntax computes `overall` = mean(Q1, Q2) × 4 on a 4–20 scale only. PreNUDGE transforms it to 0–100 with the same formula used for the domains: (overall − 4) × 100/16, which equals (mean(Q1, Q2) − 1) × 25.\n\nLOINC 98944-2 \"Total score [WHOQOL_BREF]\" is not used: the WHO scoring defines no total score across all items.",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "quality-of-life",
        "display" : "Quality of Life"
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
        "code" : "quality-of-life-score",
        "display" : "Quality of Life (0-100 Score)"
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
        "key" : "whoqol-score-range",
        "severity" : "error",
        "human" : "All WHOQOL-BREF component score values must be between 0 and 100.",
        "expression" : "component.value.ofType(Quantity).value.all($this >= 0 and $this <= 100)",
        "source" : "https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-whoqol-bref-score-observation"
      }]
    },
    {
      "id" : "Observation.code",
      "path" : "Observation.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "http://loinc.org",
          "code" : "98917-8",
          "display" : "WHO Quality of life-BREF [WHOQOL_BREF]"
        }]
      }
    },
    {
      "id" : "Observation.value[x]",
      "path" : "Observation.value[x]",
      "short" : "Not used. All scores are represented as components.",
      "max" : "0"
    },
    {
      "id" : "Observation.derivedFrom",
      "path" : "Observation.derivedFrom",
      "short" : "Reference to the QuestionnaireResponse from which this score was calculated",
      "type" : [{
        "code" : "Reference",
        "targetProfile" : ["http://hl7.org/fhir/StructureDefinition/QuestionnaireResponse"]
      }],
      "mustSupport" : true
    },
    {
      "id" : "Observation.component",
      "path" : "Observation.component",
      "slicing" : {
        "discriminator" : [{
          "type" : "pattern",
          "path" : "code"
        }],
        "rules" : "closed"
      },
      "short" : "WHOQOL-BREF scores: general score (PreNUDGE extension), Q1, Q2 and four domain scores",
      "min" : 7,
      "max" : "7"
    },
    {
      "id" : "Observation.component:generalized",
      "path" : "Observation.component",
      "sliceName" : "generalized",
      "short" : "PreNUDGE extension: WHO overall (Q1 and Q2) transformed to 0–100",
      "definition" : "Not part of the WHO 0–100 output. WHO overall = mean(Q1, Q2) × 4 (4–20), transformed by PreNUDGE to 0–100: (overall − 4) × 100/16.",
      "min" : 1,
      "max" : "1"
    },
    {
      "id" : "Observation.component:generalized.code",
      "path" : "Observation.component.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "http://snomed.info/sct",
          "code" : "60132005",
          "display" : "Generalized"
        }]
      }
    },
    {
      "id" : "Observation.component:generalized.value[x]",
      "path" : "Observation.component.value[x]",
      "type" : [{
        "code" : "Quantity"
      }]
    },
    {
      "id" : "Observation.component:generalized.value[x].value",
      "path" : "Observation.component.value[x].value",
      "min" : 1
    },
    {
      "id" : "Observation.component:generalized.value[x].unit",
      "path" : "Observation.component.value[x].unit",
      "patternString" : "score"
    },
    {
      "id" : "Observation.component:generalized.value[x].system",
      "path" : "Observation.component.value[x].system",
      "patternUri" : "http://unitsofmeasure.org"
    },
    {
      "id" : "Observation.component:generalized.value[x].code",
      "path" : "Observation.component.value[x].code",
      "patternCode" : "{score}"
    },
    {
      "id" : "Observation.component:q1",
      "path" : "Observation.component",
      "sliceName" : "q1",
      "short" : "Q1 overall quality of life, 0–100 (WHO f1b)",
      "min" : 1,
      "max" : "1"
    },
    {
      "id" : "Observation.component:q1.code",
      "path" : "Observation.component.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/whoqol-bref-score",
          "code" : "q1-score",
          "display" : "Q1 overall quality of life (0–100)"
        }]
      }
    },
    {
      "id" : "Observation.component:q1.value[x]",
      "path" : "Observation.component.value[x]",
      "type" : [{
        "code" : "Quantity"
      }]
    },
    {
      "id" : "Observation.component:q1.value[x].value",
      "path" : "Observation.component.value[x].value",
      "min" : 1
    },
    {
      "id" : "Observation.component:q1.value[x].unit",
      "path" : "Observation.component.value[x].unit",
      "patternString" : "score"
    },
    {
      "id" : "Observation.component:q1.value[x].system",
      "path" : "Observation.component.value[x].system",
      "patternUri" : "http://unitsofmeasure.org"
    },
    {
      "id" : "Observation.component:q1.value[x].code",
      "path" : "Observation.component.value[x].code",
      "patternCode" : "{score}"
    },
    {
      "id" : "Observation.component:q2",
      "path" : "Observation.component",
      "sliceName" : "q2",
      "short" : "Q2 satisfaction with health, 0–100 (WHO f2b)",
      "min" : 1,
      "max" : "1"
    },
    {
      "id" : "Observation.component:q2.code",
      "path" : "Observation.component.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/whoqol-bref-score",
          "code" : "q2-score",
          "display" : "Q2 satisfaction with health (0–100)"
        }]
      }
    },
    {
      "id" : "Observation.component:q2.value[x]",
      "path" : "Observation.component.value[x]",
      "type" : [{
        "code" : "Quantity"
      }]
    },
    {
      "id" : "Observation.component:q2.value[x].value",
      "path" : "Observation.component.value[x].value",
      "min" : 1
    },
    {
      "id" : "Observation.component:q2.value[x].unit",
      "path" : "Observation.component.value[x].unit",
      "patternString" : "score"
    },
    {
      "id" : "Observation.component:q2.value[x].system",
      "path" : "Observation.component.value[x].system",
      "patternUri" : "http://unitsofmeasure.org"
    },
    {
      "id" : "Observation.component:q2.value[x].code",
      "path" : "Observation.component.value[x].code",
      "patternCode" : "{score}"
    },
    {
      "id" : "Observation.component:physical",
      "path" : "Observation.component",
      "sliceName" : "physical",
      "min" : 1,
      "max" : "1"
    },
    {
      "id" : "Observation.component:physical.code",
      "path" : "Observation.component.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "http://snomed.info/sct",
          "code" : "19388002",
          "display" : "Physical"
        }]
      }
    },
    {
      "id" : "Observation.component:physical.value[x]",
      "path" : "Observation.component.value[x]",
      "type" : [{
        "code" : "Quantity"
      }]
    },
    {
      "id" : "Observation.component:physical.value[x].value",
      "path" : "Observation.component.value[x].value",
      "min" : 1
    },
    {
      "id" : "Observation.component:physical.value[x].unit",
      "path" : "Observation.component.value[x].unit",
      "patternString" : "score"
    },
    {
      "id" : "Observation.component:physical.value[x].system",
      "path" : "Observation.component.value[x].system",
      "patternUri" : "http://unitsofmeasure.org"
    },
    {
      "id" : "Observation.component:physical.value[x].code",
      "path" : "Observation.component.value[x].code",
      "patternCode" : "{score}"
    },
    {
      "id" : "Observation.component:psychological",
      "path" : "Observation.component",
      "sliceName" : "psychological",
      "min" : 1,
      "max" : "1"
    },
    {
      "id" : "Observation.component:psychological.code",
      "path" : "Observation.component.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "http://snomed.info/sct",
          "code" : "60224009",
          "display" : "Psychologic"
        }]
      }
    },
    {
      "id" : "Observation.component:psychological.value[x]",
      "path" : "Observation.component.value[x]",
      "type" : [{
        "code" : "Quantity"
      }]
    },
    {
      "id" : "Observation.component:psychological.value[x].value",
      "path" : "Observation.component.value[x].value",
      "min" : 1
    },
    {
      "id" : "Observation.component:psychological.value[x].unit",
      "path" : "Observation.component.value[x].unit",
      "patternString" : "score"
    },
    {
      "id" : "Observation.component:psychological.value[x].system",
      "path" : "Observation.component.value[x].system",
      "patternUri" : "http://unitsofmeasure.org"
    },
    {
      "id" : "Observation.component:psychological.value[x].code",
      "path" : "Observation.component.value[x].code",
      "patternCode" : "{score}"
    },
    {
      "id" : "Observation.component:relationships",
      "path" : "Observation.component",
      "sliceName" : "relationships",
      "min" : 1,
      "max" : "1"
    },
    {
      "id" : "Observation.component:relationships.code",
      "path" : "Observation.component.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "http://snomed.info/sct",
          "code" : "272151006",
          "display" : "Relationships"
        }]
      }
    },
    {
      "id" : "Observation.component:relationships.value[x]",
      "path" : "Observation.component.value[x]",
      "type" : [{
        "code" : "Quantity"
      }]
    },
    {
      "id" : "Observation.component:relationships.value[x].value",
      "path" : "Observation.component.value[x].value",
      "min" : 1
    },
    {
      "id" : "Observation.component:relationships.value[x].unit",
      "path" : "Observation.component.value[x].unit",
      "patternString" : "score"
    },
    {
      "id" : "Observation.component:relationships.value[x].system",
      "path" : "Observation.component.value[x].system",
      "patternUri" : "http://unitsofmeasure.org"
    },
    {
      "id" : "Observation.component:relationships.value[x].code",
      "path" : "Observation.component.value[x].code",
      "patternCode" : "{score}"
    },
    {
      "id" : "Observation.component:environment",
      "path" : "Observation.component",
      "sliceName" : "environment",
      "min" : 1,
      "max" : "1"
    },
    {
      "id" : "Observation.component:environment.code",
      "path" : "Observation.component.code",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "http://snomed.info/sct",
          "code" : "276339004",
          "display" : "Environment"
        }]
      }
    },
    {
      "id" : "Observation.component:environment.value[x]",
      "path" : "Observation.component.value[x]",
      "type" : [{
        "code" : "Quantity"
      }]
    },
    {
      "id" : "Observation.component:environment.value[x].value",
      "path" : "Observation.component.value[x].value",
      "min" : 1
    },
    {
      "id" : "Observation.component:environment.value[x].unit",
      "path" : "Observation.component.value[x].unit",
      "patternString" : "score"
    },
    {
      "id" : "Observation.component:environment.value[x].system",
      "path" : "Observation.component.value[x].system",
      "patternUri" : "http://unitsofmeasure.org"
    },
    {
      "id" : "Observation.component:environment.value[x].code",
      "path" : "Observation.component.value[x].code",
      "patternCode" : "{score}"
    }]
  }
}

```
