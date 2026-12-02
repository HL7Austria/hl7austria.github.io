# Amadeus Spital - eHVD Organization - v0.1.0

## Example Organization: Amadeus Spital - eHVD Organization

Profile: [PGK eHVD Organization](StructureDefinition-pgk-ehvd-organization.md)

Security Label: 

Amadeus Spital (Allgemeine Krankenanstalt) (OID:1.2.40.0.34.99.4613.3)

-------

| | |
| :--- | :--- |
| Active: | true |
| Type: | Allgemeine Krankenanstalt |
| Other Ids: | * `urn:oid:1.2.40.0.34.4.10`/K101
* `urn:oid:1.2.40.0.10.1.4.3.2`/123456789
 |
| Contact Detail | Mozartgasse 1-7 Haupteingang St. Wolfgang Salzburg 5350 AUT (work) |
| Contact Detail | * [info@amadeusspital.at](mailto:info@amadeusspital.at)
* [+43.6138.3453446.0](tel:+43.6138.3453446.0)
 |



## Resource Content

```json
{
  "resourceType" : "Organization",
  "id" : "OrganizationAmadeusSpitalEHVD",
  "meta" : {
    "profile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-ehvd-organization"],
    "security" : [{
      "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
      "code" : "tl-3"
    }]
  },
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.40.0.34.99.4613.3",
    "assigner" : {
      "display" : "Bundesministerium für Gesundheit"
    }
  },
  {
    "system" : "urn:oid:1.2.40.0.34.4.10",
    "value" : "K101",
    "assigner" : {
      "display" : "Österreichisches Bundesministerium für Gesundheit"
    }
  },
  {
    "system" : "urn:oid:1.2.40.0.10.1.4.3.2",
    "value" : "123456789",
    "assigner" : {
      "display" : "Dachverband der österreichischen Sozialversicherungsträger"
    }
  }],
  "active" : true,
  "type" : [{
    "coding" : [{
      "system" : "https://termgit.elga.gv.at/CodeSystem/elga-gtelvogdarollen",
      "code" : "300",
      "display" : "Allgemeine Krankenanstalt"
    }]
  }],
  "name" : "Amadeus Spital",
  "address" : [{
    "use" : "work",
    "type" : "both",
    "line" : ["Mozartgasse 1-7 Haupteingang"],
    "_line" : [{
      "extension" : [{
        "url" : "http://hl7.org/fhir/StructureDefinition/iso21090-ADXP-streetName",
        "valueString" : "Mozartgasse"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/iso21090-ADXP-houseNumber",
        "valueString" : "1-7"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/iso21090-ADXP-additionalLocator",
        "valueString" : "Haupteingang"
      },
      {
        "url" : "https://fhir.hl7.at/core/r4/StructureDefinition/at-core-ext-address-additionalInformation",
        "valueString" : "Barrierefreier Zugang"
      }]
    }],
    "city" : "St. Wolfgang",
    "state" : "Salzburg",
    "postalCode" : "5350",
    "country" : "AUT"
  }],
  "contact" : [{
    "telecom" : [{
      "system" : "email",
      "value" : "info@amadeusspital.at",
      "use" : "work"
    },
    {
      "system" : "phone",
      "value" : "+43.6138.3453446.0",
      "use" : "home"
    }]
  }]
}

```
