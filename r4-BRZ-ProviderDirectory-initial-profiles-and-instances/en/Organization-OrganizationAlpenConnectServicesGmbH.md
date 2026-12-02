# AlpenConnect Services GmbH - v0.1.0

## Example Organization: AlpenConnect Services GmbH

Profile: [PGK Hub Operator](StructureDefinition-BRZPDOrganizationPGKHubOperator.md)

Security Label: 

AlpenConnect Services GmbH (Non-Healthcare Business or Corporation) (Tax ID number: ATU87654321)

-------

| | |
| :--- | :--- |
| Active: | true |
| Type: | Non-Healthcare Business or Corporation |
| Alias: | AlpenConnect |
| Other Id: | `urn:publicid:gv.at:baseid+XFN`/FN 654321b |
| Contact Detail | * [office@alpenconnect.example](mailto:office@alpenconnect.example)
* Graz AT 
 |



## Resource Content

```json
{
  "resourceType" : "Organization",
  "id" : "OrganizationAlpenConnectServicesGmbH",
  "meta" : {
    "profile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/BRZPDOrganizationPGKHubOperator"],
    "security" : [{
      "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
      "code" : "tl-4"
    }]
  },
  "identifier" : [{
    "type" : {
      "coding" : [{
        "system" : "http://terminology.hl7.org/CodeSystem/v2-0203",
        "code" : "TAX",
        "display" : "Tax ID number"
      }]
    },
    "system" : "urn:oid:1.2.40.0.10.2.0.3.1",
    "value" : "ATU87654321"
  },
  {
    "system" : "urn:publicid:gv.at:baseid+XFN",
    "value" : "FN 654321b"
  }],
  "active" : true,
  "type" : [{
    "coding" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/organization-type",
      "code" : "bus",
      "display" : "Non-Healthcare Business or Corporation"
    }]
  }],
  "name" : "AlpenConnect Services GmbH",
  "alias" : ["AlpenConnect"],
  "telecom" : [{
    "system" : "email",
    "value" : "office@alpenconnect.example"
  }],
  "address" : [{
    "city" : "Graz",
    "country" : "AT"
  }]
}

```
