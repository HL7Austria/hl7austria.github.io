# Amadeus Spital - Ambulanz für Kardiologie - v0.1.0

## Example Organization: Amadeus Spital - Ambulanz für Kardiologie

Profile: [PGK eHVD Organization](StructureDefinition-pgk-ehvd-organization.md)

Security Label: 

Amadeus Spital - Ambulanz für Kardiologie

-------

| | |
| :--- | :--- |
| Active: | true |
| Part Of: | [Amadeus Spital - Abteilung für Innere Medizin](Organization-OrganizationAmadeusSpitalInnereMedizin.md) |



## Resource Content

```json
{
  "resourceType" : "Organization",
  "id" : "OrganizationAmadeusSpitalKardiologie",
  "meta" : {
    "profile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-ehvd-organization"],
    "security" : [{
      "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
      "code" : "tl-3"
    }]
  },
  "active" : true,
  "name" : "Amadeus Spital - Ambulanz für Kardiologie",
  "partOf" : {
    "reference" : "Organization/OrganizationAmadeusSpitalInnereMedizin"
  }
}

```
