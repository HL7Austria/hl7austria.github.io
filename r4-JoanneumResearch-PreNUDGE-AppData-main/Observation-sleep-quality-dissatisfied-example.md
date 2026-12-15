# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Sleep Quality O mapped from Q - Dissatisfied Example - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Sleep Quality O mapped from Q - Dissatisfied Example**

## Example Observation: Sleep Quality O mapped from Q - Dissatisfied Example

Profile: [AT PreNUDGE Observation Sleep Quality](StructureDefinition-at-prenudge-sleep-quality-observation.md)

**identifier**: `https://www.joanneum.at`/qr-slq-2026-03-11-001

**status**: Final

**code**: Satisfaction with sleep in last 2 weeks

**subject**: [James Pond Male, DoB: 1990-01-01 ( urn:oid:1.2.40.0.10.1.4.3.1#1234567890)](Patient-example.md)

**effective**: 2026-03-11 08:00:00+0000

**issued**: 2026-03-11 08:00:00+0000

**value**: Dissatisfied

**note**: 

> 

Schlafe schlecht wegen Stress.


**method**: Manual

**derivedFrom**: [Response to Questionnaire '->Schlafqualität – Selbsteinschätzung (WHOQOL-BREF Q16)' about '->James Pond Male, DoB: 1990-01-01 ( urn:oid:1.2.40.0.10.1.4.3.1#1234567890)'](QuestionnaireResponse-sleep-quality-response-dissatisfied-example.md)



## Resource Content

```json
{
  "resourceType" : "Observation",
  "id" : "sleep-quality-dissatisfied-example",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-sleep-quality-observation"]
  },
  "identifier" : [{
    "system" : "https://www.joanneum.at",
    "value" : "qr-slq-2026-03-11-001"
  }],
  "status" : "final",
  "code" : {
    "coding" : [{
      "system" : "http://loinc.org",
      "code" : "98933-5",
      "display" : "Satisfaction with sleep in last 2 weeks"
    }]
  },
  "subject" : {
    "reference" : "Patient/example"
  },
  "effectiveDateTime" : "2026-03-11T08:00:00Z",
  "issued" : "2026-03-11T08:00:00Z",
  "valueCodeableConcept" : {
    "coding" : [{
      "system" : "http://loinc.org",
      "code" : "LA29496-9",
      "display" : "Dissatisfied"
    }]
  },
  "note" : [{
    "text" : "Schlafe schlecht wegen Stress."
  }],
  "method" : {
    "coding" : [{
      "system" : "http://snomed.info/sct",
      "code" : "87982008",
      "display" : "Manual"
    }]
  },
  "derivedFrom" : [{
    "reference" : "QuestionnaireResponse/sleep-quality-response-dissatisfied-example"
  }]
}

```
