# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\BDSST Score Observation Example - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **BDSST Score Observation Example**

## Example Observation: BDSST Score Observation Example

Profile: [AT PreNUDGE Observation BDSST Score](StructureDefinition-at-prenudge-bdsst-score-observation.md)

**identifier**: `https://www.joanneum.at`/qr-bdsst-2026-06-20-001

**status**: Final

**code**: BDSST total score

**subject**: [James Pond Male, DoB: 1990-01-01 ( urn:oid:1.2.40.0.10.1.4.3.1#1234567890)](Patient-example.md)

**effective**: 2026-06-20 09:00:00+0000

**issued**: 2026-06-20 09:00:00+0000

**value**: 20 score (Details: UCUM code{score} = '{score}')

**method**: Manual

**derivedFrom**: [Response to Questionnaire '->Brief Daily Stressors Screening Tool (BDSST)' about '->James Pond Male, DoB: 1990-01-01 ( urn:oid:1.2.40.0.10.1.4.3.1#1234567890)'](QuestionnaireResponse-bdsst-response-example.md)



## Resource Content

```json
{
  "resourceType" : "Observation",
  "id" : "bdsst-score-example",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-bdsst-score-observation"]
  },
  "identifier" : [{
    "system" : "https://www.joanneum.at",
    "value" : "qr-bdsst-2026-06-20-001"
  }],
  "status" : "final",
  "code" : {
    "coding" : [{
      "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
      "code" : "bdsst-total-score",
      "display" : "BDSST total score"
    }]
  },
  "subject" : {
    "reference" : "Patient/example"
  },
  "effectiveDateTime" : "2026-06-20T09:00:00Z",
  "issued" : "2026-06-20T09:00:00Z",
  "valueQuantity" : {
    "value" : 20,
    "unit" : "score",
    "system" : "http://unitsofmeasure.org",
    "code" : "{score}"
  },
  "method" : {
    "coding" : [{
      "system" : "http://snomed.info/sct",
      "code" : "87982008",
      "display" : "Manual"
    }]
  },
  "derivedFrom" : [{
    "reference" : "QuestionnaireResponse/bdsst-response-example"
  }]
}

```
