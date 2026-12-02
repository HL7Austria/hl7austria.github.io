# Amadeus Spital - Abteilung für Innere Medizin - v0.1.0

## Example Organization: Amadeus Spital - Abteilung für Innere Medizin

Profile: [PGK eHVD Organization](StructureDefinition-pgk-ehvd-organization.md)

Security Label: 

Amadeus Spital - Abteilung für Innere Medizin

-------

| | |
| :--- | :--- |
| Active: | true |
| Part Of: | [Amadeus Spital (Allgemeine Krankenanstalt) (OID:1.2.40.0.34.99.4613.3)](Organization-OrganizationAmadeusSpitalEHVD.md) |



## Resource Content

```json
{
  "resourceType" : "Organization",
  "id" : "OrganizationAmadeusSpitalInnereMedizin",
  "meta" : {
    "profile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-ehvd-organization"],
    "security" : [{
      "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
      "code" : "tl-3"
    }]
  },
  "active" : true,
  "name" : "Amadeus Spital - Abteilung für Innere Medizin",
  "partOf" : {
    "reference" : "Organization/OrganizationAmadeusSpitalEHVD"
  }
}

```
