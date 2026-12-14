# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Alcohol Use O mapped from Q - Estimated Daily Average Over 12 Months - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Alcohol Use O mapped from Q - Estimated Daily Average Over 12 Months**

## Example Observation: Alcohol Use O mapped from Q - Estimated Daily Average Over 12 Months

Profile: [AT PreNUDGE Observation Alcohol Use](StructureDefinition-at-prenudge-alcoholuse-observation.md)

**identifier**: `https://www.joanneum.at`/qr-alc-2026-02-20-001

**status**: Final

**code**: Estimated average alcoholic drinks per calendar day over the previous 12 months

**subject**: [James Pond Male, DoB: 1990-01-01 ( urn:oid:1.2.40.0.10.1.4.3.1#1234567890)](Patient-example.md)

**effective**: 2026-02-20 00:00:00+0000

**issued**: 2026-02-20 00:00:00+0000

**value**: 4.18 drinks/day (Details: UCUM code{drinks}/d = '{drinks}/d')

**note**: 

> 

Estimated average per calendar day over the 12 months before assessment, based on self-reported frequency and quantity categories.


**method**: Manual

**derivedFrom**: [Response to Questionnaire '->Alkoholkonsum im letzten Jahr' about '->James Pond Male, DoB: 1990-01-01 ( urn:oid:1.2.40.0.10.1.4.3.1#1234567890)'](QuestionnaireResponse-AlcoholResponseDaily.md)



## Resource Content

```json
{
  "resourceType" : "Observation",
  "id" : "alcoholuse-occasional-example",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-alcoholuse-observation"]
  },
  "identifier" : [{
    "system" : "https://www.joanneum.at",
    "value" : "qr-alc-2026-02-20-001"
  }],
  "status" : "final",
  "code" : {
    "coding" : [{
      "system" : "http://loinc.org",
      "code" : "74013-4",
      "display" : "Alcoholic drinks per day"
    }],
    "text" : "Estimated average alcoholic drinks per calendar day over the previous 12 months"
  },
  "subject" : {
    "reference" : "Patient/example"
  },
  "effectiveDateTime" : "2026-02-20T00:00:00Z",
  "issued" : "2026-02-20T00:00:00Z",
  "valueQuantity" : {
    "value" : 4.18,
    "unit" : "drinks/day",
    "system" : "http://unitsofmeasure.org",
    "code" : "{drinks}/d"
  },
  "note" : [{
    "text" : "Estimated average per calendar day over the 12 months before assessment, based on self-reported frequency and quantity categories."
  }],
  "method" : {
    "coding" : [{
      "system" : "http://snomed.info/sct",
      "code" : "87982008",
      "display" : "Manual"
    }]
  },
  "derivedFrom" : [{
    "reference" : "QuestionnaireResponse/AlcoholResponseDaily"
  }]
}

```
