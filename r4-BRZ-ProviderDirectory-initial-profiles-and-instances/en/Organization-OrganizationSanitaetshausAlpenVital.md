# Sanitätshaus AlpenVital GmbH - v0.1.0

## Example Organization: Sanitätshaus AlpenVital GmbH

Profile: [PGK Hub-Registrated Organization](StructureDefinition-pgk-hub-registered-organization.md)

Security Label: 

Sanitätshaus AlpenVital GmbH

-------

| | |
| :--- | :--- |
| Active: | true |
| Contact Detail | * [office@alpenvital.example](mailto:office@alpenvital.example)
* Graz 8010 AUT (work)
 |



## Resource Content

```json
{
  "resourceType" : "Organization",
  "id" : "OrganizationSanitaetshausAlpenVital",
  "meta" : {
    "profile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-registered-organization"],
    "security" : [{
      "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
      "code" : "tl-2"
    }]
  },
  "active" : true,
  "name" : "Sanitätshaus AlpenVital GmbH",
  "telecom" : [{
    "system" : "email",
    "value" : "office@alpenvital.example",
    "use" : "work"
  }],
  "address" : [{
    "use" : "work",
    "type" : "both",
    "city" : "Graz",
    "postalCode" : "8010",
    "country" : "AUT"
  }]
}

```
