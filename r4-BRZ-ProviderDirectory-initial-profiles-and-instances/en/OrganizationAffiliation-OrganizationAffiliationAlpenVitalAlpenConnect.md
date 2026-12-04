# Sanitätshaus AlpenVital - AlpenConnect PGK Hub Affiliation - v0.1.0

## Example OrganizationAffiliation: Sanitätshaus AlpenVital - AlpenConnect PGK Hub Affiliation

Profile: [PGK Hub Affiliation](StructureDefinition-pgk-hub-affiliation.md)

Security Label: 

Sanitätshaus AlpenVital GmbH: hub-participant for AlpenConnect Services GmbH (Non-Healthcare Business or Corporation) (Tax ID number: ATU87654321)

-------

| | |
| :--- | :--- |
| Active: | true |
| Organization: | [AlpenConnect Services GmbH (Non-Healthcare Business or Corporation) (Tax ID number: ATU87654321)](Organization-OrganizationAlpenConnectServicesGmbH.md) |
| Participating Organization: | [Sanitätshaus AlpenVital GmbH](Organization-OrganizationSanitaetshausAlpenVital.md) |
| Role: | hub-participant |



## Resource Content

```json
{
  "resourceType" : "OrganizationAffiliation",
  "id" : "OrganizationAffiliationAlpenVitalAlpenConnect",
  "meta" : {
    "profile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-affiliation"],
    "security" : [{
      "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
      "code" : "tl-2"
    }]
  },
  "active" : true,
  "organization" : {
    "reference" : "Organization/OrganizationAlpenConnectServicesGmbH"
  },
  "participatingOrganization" : {
    "reference" : "Organization/OrganizationSanitaetshausAlpenVital"
  },
  "code" : [{
    "coding" : [{
      "system" : "https://pgk.elga.gv.at/CodeSystem/organization-affiliation-code",
      "code" : "hub-participant"
    }]
  }]
}

```
