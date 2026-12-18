# PGK Hub-Registrated Organization - v0.1.0

## Resource Profile: PGK Hub-Registrated Organization 

**Usages:**

* Refer to this Profile: [PGK Healthcare Service](StructureDefinition-pgk-healthcare-service.md), [PGK Hub Affiliation](StructureDefinition-pgk-hub-affiliation-ehvd.md) and [PGK Hub Affiliation](StructureDefinition-pgk-hub-affiliation.md)
* Examples for this Profile: [Sanitätshaus AlpenVital GmbH](Organization-OrganizationSanitaetshausAlpenVital.md)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.at.fhir.brz.providerdirectory.r4|current/StructureDefinition/StructureDefinition-pgk-hub-registered-organization.json)

### Formal Views of Profile Content

 [Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](../StructureDefinition-pgk-hub-registered-organization.csv), [Excel](../StructureDefinition-pgk-hub-registered-organization.xlsx), [Schematron](../StructureDefinition-pgk-hub-registered-organization.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "pgk-hub-registered-organization",
  "url" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-registered-organization",
  "version" : "0.1.0",
  "name" : "PGKHubRegisteredOrganization",
  "title" : "PGK Hub-Registrated Organization",
  "status" : "draft",
  "date" : "2026-12-18T10:45:48+00:00",
  "publisher" : "BRZ - Bundesrechenzentrum",
  "contact" : [{
    "name" : "BRZ - Bundesrechenzentrum",
    "telecom" : [{
      "system" : "url",
      "value" : "http://brz.gv.at"
    }]
  }],
  "description" : "This profile defines a FHIR Organization representing a healthcare service organization registered by a PGK Hub operator. The organization is not recognized as a healthcare provider in the Austrian eHVD and is therefore assigned Trust Level 2. Its registration and identity information are managed by the responsible PGK Hub operator.",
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
  "type" : "Organization",
  "baseDefinition" : "http://hl7.org/fhir/StructureDefinition/Organization",
  "derivation" : "constraint",
  "differential" : {
    "element" : [{
      "id" : "Organization",
      "path" : "Organization"
    },
    {
      "id" : "Organization.meta.security",
      "path" : "Organization.meta.security",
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
      "id" : "Organization.meta.security:pgkTrustLevel",
      "path" : "Organization.meta.security",
      "sliceName" : "pgkTrustLevel",
      "min" : 1,
      "max" : "1",
      "patternCoding" : {
        "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
        "code" : "tl-2"
      }
    },
    {
      "id" : "Organization.active",
      "path" : "Organization.active",
      "min" : 1
    },
    {
      "id" : "Organization.name",
      "path" : "Organization.name",
      "min" : 1
    }]
  }
}

```
