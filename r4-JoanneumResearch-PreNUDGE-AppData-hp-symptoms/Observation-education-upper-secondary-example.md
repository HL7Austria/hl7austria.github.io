# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Education O mapped from Q - ISCED 3 Example - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Education O mapped from Q - ISCED 3 Example**

## Example Observation: Education O mapped from Q - ISCED 3 Example

Profile: [AT PreNUDGE Observation Highest Completed Education](StructureDefinition-at-prenudge-education-observation.md)

**identifier**: `https://www.joanneum.at`/obs-education-2026-03-21-001

**status**: Final

**code**: Highest level of education

**subject**: [James Pond Male, DoB: 1990-01-01 ( urn:oid:1.2.40.0.10.1.4.3.1#1234567890)](Patient-example.md)

**effective**: 2026-03-21 10:30:00+0000

**issued**: 2026-03-21 10:30:00+0000

**value**: ISCED 3: AHS-Oberstufe (mit Matura), Polytechnische Schulen, Lehre ohne Matura, berufsbildende Pflichtschulen, berufs- und lehrerbildende mittlere Schulen, sonstige berufsbildende Schulen, Schulen für den medizinisch-technischen Fachdienst

**method**: Manual

**derivedFrom**: [Response to Questionnaire '->Höchster abgeschlossener Bildungsabschluss' about '->James Pond Male, DoB: 1990-01-01 ( urn:oid:1.2.40.0.10.1.4.3.1#1234567890)'](QuestionnaireResponse-education-response-upper-secondary-example.md)



## Resource Content

```json
{
  "resourceType" : "Observation",
  "id" : "education-upper-secondary-example",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-education-observation"]
  },
  "identifier" : [{
    "system" : "https://www.joanneum.at",
    "value" : "obs-education-2026-03-21-001"
  }],
  "status" : "final",
  "code" : {
    "coding" : [{
      "system" : "http://loinc.org",
      "code" : "82589-3",
      "display" : "Highest level of education"
    }]
  },
  "subject" : {
    "reference" : "Patient/example"
  },
  "effectiveDateTime" : "2026-03-21T10:30:00Z",
  "issued" : "2026-03-21T10:30:00Z",
  "valueCodeableConcept" : {
    "coding" : [{
      "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level",
      "code" : "isced-3",
      "display" : "ISCED 3: AHS-Oberstufe (mit Matura), Polytechnische Schulen, Lehre ohne Matura, berufsbildende Pflichtschulen, berufs- und lehrerbildende mittlere Schulen, sonstige berufsbildende Schulen, Schulen für den medizinisch-technischen Fachdienst"
    }]
  },
  "method" : {
    "coding" : [{
      "system" : "http://snomed.info/sct",
      "code" : "87982008",
      "display" : "Manual"
    }]
  },
  "derivedFrom" : [{
    "reference" : "QuestionnaireResponse/education-response-upper-secondary-example"
  }]
}

```
