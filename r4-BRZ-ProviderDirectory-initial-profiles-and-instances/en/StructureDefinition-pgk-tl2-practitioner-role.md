# PGK TL2 Practitioner Role - v0.1.0

## Resource Profile: PGK TL2 Practitioner Role 

**Usages:**

* This Profile is not used by any profiles in this Specification

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.at.fhir.brz.providerdirectory.r4|current/StructureDefinition/StructureDefinition-pgk-tl2-practitioner-role.json)

### Formal Views of Profile Content

 [Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](../StructureDefinition-pgk-tl2-practitioner-role.csv), [Excel](../StructureDefinition-pgk-tl2-practitioner-role.xlsx), [Schematron](../StructureDefinition-pgk-tl2-practitioner-role.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "pgk-tl2-practitioner-role",
  "url" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-tl2-practitioner-role",
  "version" : "0.1.0",
  "name" : "PGKTL2PractitionerRole",
  "title" : "PGK TL2 Practitioner Role",
  "status" : "draft",
  "date" : "2026-12-04T10:26:52+00:00",
  "publisher" : "BRZ - Bundesrechenzentrum",
  "contact" : [{
    "name" : "BRZ - Bundesrechenzentrum",
    "telecom" : [{
      "system" : "url",
      "value" : "http://brz.gv.at"
    }]
  }],
  "description" : "TBD",
  "fhirVersion" : "4.0.1",
  "mapping" : [{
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
    "identity" : "servd",
    "uri" : "http://www.omg.org/spec/ServD/1.0/",
    "name" : "ServD"
  },
  {
    "identity" : "w5",
    "uri" : "http://hl7.org/fhir/fivews",
    "name" : "FiveWs Pattern Mapping"
  }],
  "kind" : "resource",
  "abstract" : false,
  "type" : "PractitionerRole",
  "baseDefinition" : "http://hl7.at/fhir/HL7ATCoreProfiles/4.0.1/StructureDefinition/at-core-practitionerRole",
  "derivation" : "constraint",
  "differential" : {
    "element" : [{
      "id" : "PractitionerRole",
      "path" : "PractitionerRole"
    },
    {
      "id" : "PractitionerRole.meta.security",
      "path" : "PractitionerRole.meta.security",
      "slicing" : {
        "discriminator" : [{
          "type" : "value",
          "path" : "system"
        }],
        "rules" : "open"
      },
      "short" : "PGK trust level",
      "min" : 1
    },
    {
      "id" : "PractitionerRole.meta.security:pgkTrustLevel",
      "path" : "PractitionerRole.meta.security",
      "sliceName" : "pgkTrustLevel",
      "min" : 1,
      "max" : "1",
      "patternCoding" : {
        "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
        "code" : "tl-2"
      }
    }]
  }
}

```
