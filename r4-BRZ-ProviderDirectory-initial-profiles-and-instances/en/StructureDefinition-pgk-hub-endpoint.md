# PGK Hub Endpoint - v0.1.0

## Resource Profile: PGK Hub Endpoint 

**Usages:**

* Examples for this Profile: [AlpenConnect Matrix Homeserver](Endpoint-EndpointAlpenConnectPGKHub.md)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.at.fhir.brz.providerdirectory.r4|current/StructureDefinition/StructureDefinition-pgk-hub-endpoint.json)

### Formal Views of Profile Content

 [Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](../StructureDefinition-pgk-hub-endpoint.csv), [Excel](../StructureDefinition-pgk-hub-endpoint.xlsx), [Schematron](../StructureDefinition-pgk-hub-endpoint.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "pgk-hub-endpoint",
  "url" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-endpoint",
  "version" : "0.1.0",
  "name" : "BRZPDEndpointPGKHubEndpoint",
  "title" : "PGK Hub Endpoint",
  "status" : "draft",
  "date" : "2026-12-02T14:26:51+00:00",
  "publisher" : "BRZ - Bundesrechenzentrum",
  "contact" : [{
    "name" : "BRZ - Bundesrechenzentrum",
    "telecom" : [{
      "system" : "url",
      "value" : "http://brz.gv.at"
    }]
  }],
  "description" : "This profile defines a FHIR Endpoint resource used in the Plattform Gerichtete Kommunikation (PGK) Provider Directory to represent the URL of a Matrix homeserver. The endpoint is associated with a PGK Hub Operator through the managingOrganization element. The Endpoint resource is created as part of a defined organizational process. The URL of the Matrix homeserver is stored in the address element.",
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
  "type" : "Endpoint",
  "baseDefinition" : "http://hl7.org/fhir/StructureDefinition/Endpoint",
  "derivation" : "constraint",
  "differential" : {
    "element" : [{
      "id" : "Endpoint",
      "path" : "Endpoint"
    },
    {
      "id" : "Endpoint.meta.security",
      "path" : "Endpoint.meta.security",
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
      "id" : "Endpoint.meta.security:pgkTrustLevel",
      "path" : "Endpoint.meta.security",
      "sliceName" : "pgkTrustLevel",
      "min" : 1,
      "max" : "1",
      "patternCoding" : {
        "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
        "code" : "tl-4"
      }
    },
    {
      "id" : "Endpoint.status",
      "path" : "Endpoint.status",
      "patternCode" : "active"
    },
    {
      "id" : "Endpoint.connectionType",
      "path" : "Endpoint.connectionType",
      "patternCoding" : {
        "system" : "https://pgk.elga.gv.at/CodeSystem/endpoint-connection-type",
        "code" : "matrix-homeserver"
      }
    },
    {
      "id" : "Endpoint.name",
      "path" : "Endpoint.name",
      "short" : "Name of the Matrix homeserver",
      "min" : 1
    },
    {
      "id" : "Endpoint.managingOrganization",
      "path" : "Endpoint.managingOrganization",
      "short" : "PGK Hub Operator organization operating the Matrix homeserver",
      "min" : 1,
      "type" : [{
        "code" : "Reference",
        "targetProfile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/BRZPDOrganizationPGKHubOperator"]
      }]
    },
    {
      "id" : "Endpoint.address",
      "path" : "Endpoint.address",
      "short" : "URL of the Matrix homeserver",
      "definition" : "The base URL of the Matrix homeserver registered in the Provider Directory."
    }]
  }
}

```
