# PGK eHVD Organization - v0.1.0

## Resource Profile: PGK eHVD Organization 

**Usages:**

* Refer to this Profile: [PGK Healthcare Service](StructureDefinition-pgk-healthcare-service.md), [PGK Hub Affiliation](StructureDefinition-pgk-hub-affiliation-ehvd.md) and [PGK Hub Affiliation](StructureDefinition-pgk-hub-affiliation.md)
* Examples for this Profile: [Amadeus Spital](Organization-OrganizationAmadeusSpitalEHVD.md), [Amadeus Spital - Abteilung für Innere Medizin](Organization-OrganizationAmadeusSpitalInnereMedizin.md) and [Amadeus Spital - Ambulanz für Kardiologie](Organization-OrganizationAmadeusSpitalKardiologie.md)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.at.fhir.brz.providerdirectory.r4|current/StructureDefinition/StructureDefinition-pgk-ehvd-organization.json)

### Formal Views of Profile Content

 [Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](../StructureDefinition-pgk-ehvd-organization.csv), [Excel](../StructureDefinition-pgk-ehvd-organization.xlsx), [Schematron](../StructureDefinition-pgk-ehvd-organization.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "pgk-ehvd-organization",
  "url" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-ehvd-organization",
  "version" : "0.1.0",
  "name" : "PGKTL3Organization",
  "title" : "PGK eHVD Organization",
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
  "description" : "This profile defines a FHIR Organization representing a healthcare organization registered in the Austrian eHVD. PGK Organizations conforming to this profile are assigned the PGK Trust Level 3, indicating that their identity and status as a healthcare provider are established through the eHVD.",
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
        "code" : "tl-3"
      }
    }]
  }
}

```
