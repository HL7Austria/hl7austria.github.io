# AlpenConnect PGK Hub Endpoint - v0.1.0

## Example Endpoint: AlpenConnect PGK Hub Endpoint

Profile: [PGK Hub Endpoint](StructureDefinition-pgk-hub-endpoint.md)

Security Label: 

AlpenConnect Matrix Homeserver (matrix-homeserver (endpoint-connection-type#matrix-homeserver)): https://matrix.alpenconnect.example

-------

| | |
| :--- | :--- |
| Status: | Active |
| Address: | [https://matrix.alpenconnect.example](https://matrix.alpenconnect.example) |
| Connection Type: | endpoint-connection-type: matrix-homeserver (matrix-homeserver) |
| Payload Type: | Any |
| Managed By: | [AlpenConnect Services GmbH (Non-Healthcare Business or Corporation) (Tax ID number: ATU87654321)](Organization-OrganizationAlpenConnectServicesGmbH.md) |



## Resource Content

```json
{
  "resourceType" : "Endpoint",
  "id" : "EndpointAlpenConnectPGKHub",
  "meta" : {
    "profile" : ["http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-endpoint"],
    "security" : [{
      "system" : "http://pgk.elga.gv.at/CodeSystem/trust-level",
      "code" : "tl-4"
    }]
  },
  "status" : "active",
  "connectionType" : {
    "system" : "https://pgk.elga.gv.at/CodeSystem/endpoint-connection-type",
    "code" : "matrix-homeserver"
  },
  "name" : "AlpenConnect Matrix Homeserver",
  "managingOrganization" : {
    "reference" : "Organization/OrganizationAlpenConnectServicesGmbH"
  },
  "payloadType" : [{
    "coding" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/endpoint-payload-type",
      "code" : "any"
    }]
  }],
  "address" : "https://matrix.alpenconnect.example"
}

```
