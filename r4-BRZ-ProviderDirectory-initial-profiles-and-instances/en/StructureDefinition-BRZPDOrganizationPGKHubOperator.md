# PGK Hub Operator - v0.1.0

## Resource Profile: PGK Hub Operator 

**Usages:**

* Refer to this Profile: [PGK Hub Affiliation](StructureDefinition-pgk-hub-affiliation-ehvd.md), [PGK Hub Affiliation](StructureDefinition-pgk-hub-affiliation.md) and [PGK Hub Endpoint](StructureDefinition-pgk-hub-endpoint.md)
* Examples for this Profile: [AlpenConnect Services GmbH](Organization-OrganizationAlpenConnectServicesGmbH.md)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.at.fhir.brz.providerdirectory.r4|current/StructureDefinition/StructureDefinition-BRZPDOrganizationPGKHubOperator.json)

### Formal Views of Profile Content

 [Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](../StructureDefinition-BRZPDOrganizationPGKHubOperator.csv), [Excel](../StructureDefinition-BRZPDOrganizationPGKHubOperator.xlsx), [Schematron](../StructureDefinition-BRZPDOrganizationPGKHubOperator.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "BRZPDOrganizationPGKHubOperator",
  "url" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/BRZPDOrganizationPGKHubOperator",
  "version" : "0.1.0",
  "name" : "BRZPDOrganizationPGKHubOperator",
  "title" : "PGK Hub Operator",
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
  "description" : "This profile defines the requirements for a FHIR Organization representing an entity that operates a PGK (Plattform Gerichtete Kommunikation) Hub based on the Matrix communication protocol. The organization is responsible for the technical and organizational operation of the hub. Organizations conforming to this profile are assigned Trust Level 4, indicating a high level of trust established through a formal approval process.",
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
  "baseDefinition" : "http://hl7.at/fhir/HL7ATCoreProfiles/4.0.1/StructureDefinition/at-core-organization",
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
        "code" : "tl-4"
      }
    }]
  }
}

```
