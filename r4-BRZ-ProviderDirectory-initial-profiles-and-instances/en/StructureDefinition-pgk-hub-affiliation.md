# PGK Hub Affiliation - v0.1.0

## Resource Profile: PGK Hub Affiliation 

**Usages:**

* Examples for this Profile: [OrganizationAffiliation/OrganizationAffiliationAlpenVitalAlpenConnect](OrganizationAffiliation-OrganizationAffiliationAlpenVitalAlpenConnect.md) and [OrganizationAffiliation/OrganizationAffiliationAmadeusSpitalAlpenConnect](OrganizationAffiliation-OrganizationAffiliationAmadeusSpitalAlpenConnect.md)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.at.fhir.brz.providerdirectory.r4|current/StructureDefinition/StructureDefinition-pgk-hub-affiliation.json)

### Formal Views of Profile Content

 [Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](../StructureDefinition-pgk-hub-affiliation.csv), [Excel](../StructureDefinition-pgk-hub-affiliation.xlsx), [Schematron](../StructureDefinition-pgk-hub-affiliation.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "pgk-hub-affiliation",
  "url" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-affiliation",
  "version" : "0.1.0",
  "name" : "PGKHubAffiliation",
  "title" : "PGK Hub Affiliation",
  "status" : "draft",
  "date" : "2026-12-04T10:14:57+00:00",
  "publisher" : "BRZ - Bundesrechenzentrum",
  "contact" : [{
    "name" : "BRZ - Bundesrechenzentrum",
    "telecom" : [{
      "system" : "url",
      "value" : "http://brz.gv.at"
    }]
  }],
  "description" : "This profile defines the requirements for a FHIR OrganizationAffiliation representing the relationship between a PGK Hub operator and a healthcare organization. The PGK Hub operator is referenced through the organization element, while the healthcare organization is referenced through the participatingOrganization element.",
  "purpose" : "Delegation of Organizational Authority\n\nAn OrganizationAffiliation MAY be used to formally declare that an Organization is authorized to manage directory information on behalf of another Organization.\n\nSuch an affiliation SHALL be established or confirmed by a trusted authority (PGK Leitstelle).\n\nAn active OrganizationAffiliation associated with a top-level Organization SHALL extend its declared authority to that Organization and all its direct and indirect descendants in the Organization.partOf hierarchy.\n\nThe affiliation represents a formal declaration of delegated authority and does not prescribe how this authority is evaluated, enforced, or technically implemented.",
  "fhirVersion" : "4.0.1",
  "mapping" : [{
    "identity" : "rim",
    "uri" : "http://hl7.org/v3",
    "name" : "RIM Mapping"
  },
  {
    "identity" : "w5",
    "uri" : "http://hl7.org/fhir/fivews",
    "name" : "FiveWs Pattern Mapping"
  }],
  "kind" : "resource",
  "abstract" : false,
  "type" : "OrganizationAffiliation",
  "baseDefinition" : "http://hl7.org/fhir/StructureDefinition/OrganizationAffiliation",
  "derivation" : "constraint",
  "differential" : {
    "element" : [{
      "id" : "OrganizationAffiliation",
      "path" : "OrganizationAffiliation"
    },
    {
      "id" : "OrganizationAffiliation.meta.security",
      "path" : "OrganizationAffiliation.meta.security",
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
      "id" : "OrganizationAffiliation.meta.security:pgkTrustLevel",
      "path" : "OrganizationAffiliation.meta.security",
      "sliceName" : "pgkTrustLevel",
      "min" : 1,
      "max" : "1",
      "patternCoding" : {
        "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
        "code" : "tl-2"
      }
    },
    {
      "id" : "OrganizationAffiliation.active",
      "path" : "OrganizationAffiliation.active",
      "short" : "Whether the hub relationship is active",
      "min" : 1
    },
    {
      "id" : "OrganizationAffiliation.period",
      "path" : "OrganizationAffiliation.period",
      "short" : "Validity period of the customer relationship"
    },
    {
      "id" : "OrganizationAffiliation.organization",
      "path" : "OrganizationAffiliation.organization",
      "short" : "PGK Hub operator",
      "definition" : "Reference to the organization operating the PGK Hub through which the participating healthcare organization accesses PGK communication services. The hub may be operated by the healthcare organization itself or by an external provider.",
      "min" : 1,
      "type" : [{
        "code" : "Reference",
        "targetProfile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/BRZPDOrganizationPGKHubOperator"]
      }]
    },
    {
      "id" : "OrganizationAffiliation.participatingOrganization",
      "path" : "OrganizationAffiliation.participatingOrganization",
      "short" : "PGK healthcare organization",
      "definition" : "Reference to the healthcare organization participating in PGK communication services through the associated PGK Hub, regardless of whether the hub is operated internally or by an external provider.",
      "min" : 1,
      "type" : [{
        "code" : "Reference",
        "targetProfile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-ehvd-organization",
        "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-registered-organization"]
      }]
    },
    {
      "id" : "OrganizationAffiliation.code",
      "path" : "OrganizationAffiliation.code",
      "min" : 1,
      "max" : "1",
      "patternCodeableConcept" : {
        "coding" : [{
          "system" : "https://pgk.elga.gv.at/CodeSystem/organization-affiliation-code",
          "code" : "hub-participant"
        }]
      }
    }]
  }
}

```
