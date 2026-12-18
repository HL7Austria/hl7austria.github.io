# Resource ProviderDirectory



## Resource Content

```json
{
  "resourceType" : "ImplementationGuide",
  "id" : "hl7.at.fhir.brz.providerdirectory.r4",
  "language" : "en",
  "url" : "http://fhir.hl7.at/brz/providerdirectory/r4/ImplementationGuide/hl7.at.fhir.brz.providerdirectory.r4",
  "version" : "0.1.0",
  "name" : "ProviderDirectory",
  "status" : "draft",
  "date" : "2026-12-18T10:45:48+00:00",
  "publisher" : "BRZ - Bundesrechenzentrum",
  "contact" : [{
    "name" : "BRZ - Bundesrechenzentrum",
    "telecom" : [{
      "system" : "url",
      "value" : "http://brz.gv.at"
    }]
  }],
  "packageId" : "hl7.at.fhir.brz.providerdirectory.r4",
  "license" : "CC0-1.0",
  "fhirVersion" : ["4.0.1"],
  "dependsOn" : [{
    "id" : "hl7tx",
    "extension" : [{
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/implementationguide-dependency-comment",
      "valueMarkdown" : "Automatically added as a dependency - all IGs depend on HL7 Terminology"
    }],
    "uri" : "http://terminology.hl7.org/ImplementationGuide/hl7.terminology",
    "packageId" : "hl7.terminology.r4",
    "version" : "7.5.0"
  },
  {
    "id" : "hl7ext",
    "extension" : [{
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/implementationguide-dependency-comment",
      "valueMarkdown" : "Automatically added as a dependency - all IGs depend on the HL7 Extension Pack"
    }],
    "uri" : "http://hl7.org/fhir/extensions/ImplementationGuide/hl7.fhir.uv.extensions",
    "packageId" : "hl7.fhir.uv.extensions.r4",
    "version" : "5.4.1"
  },
  {
    "id" : "hl7_at_fhir_core_r4",
    "uri" : "http://hl7.at/fhir/HL7ATCoreProfiles/4.0.1/ImplementationGuide/hl7.at.fhir.core.r4",
    "packageId" : "hl7.at.fhir.core.r4",
    "version" : "2.0.0"
  }],
  "definition" : {
    "extension" : [{
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-internal-dependency",
      "valueCode" : "hl7.fhir.uv.tools.r4#1.3.1"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "copyrightyear"
      },
      {
        "url" : "value",
        "valueString" : "2026+"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "releaselabel"
      },
      {
        "url" : "value",
        "valueString" : "ci-build"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "autoload-resources"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-liquid-template"
      },
      {
        "url" : "value",
        "valueString" : "template/liquid"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-liquid-template"
      },
      {
        "url" : "value",
        "valueString" : "input/liquid"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-image-source"
      },
      {
        "url" : "value",
        "valueString" : "input/images-source"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-image-source"
      },
      {
        "url" : "value",
        "valueString" : "template/images-source"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-qa"
      },
      {
        "url" : "value",
        "valueString" : "temp/qa"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-temp"
      },
      {
        "url" : "value",
        "valueString" : "temp/pages"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-output"
      },
      {
        "url" : "value",
        "valueString" : "output"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-suppressed-warnings"
      },
      {
        "url" : "value",
        "valueString" : "input/ignoreWarnings.txt"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "path-history"
      },
      {
        "url" : "value",
        "valueString" : "http://fhir.hl7.at/brz/providerdirectory/r4/history.html"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "template-html"
      },
      {
        "url" : "value",
        "valueString" : "template-page.html"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "template-md"
      },
      {
        "url" : "value",
        "valueString" : "template-page-md.html"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "apply-contact"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "apply-context"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "apply-copyright"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "apply-jurisdiction"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "apply-license"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "apply-publisher"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "apply-version"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "apply-wg"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "active-tables"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "fmm-definition"
      },
      {
        "url" : "value",
        "valueString" : "http://hl7.org/fhir/versions.html#maturity"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "propagate-status"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "excludelogbinaryformat"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "tabbed-snapshots"
      },
      {
        "url" : "value",
        "valueString" : "true"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    },
    {
      "extension" : [{
        "url" : "code",
        "valueCode" : "i18n-default-lang"
      },
      {
        "url" : "value",
        "valueString" : "en"
      }],
      "url" : "http://hl7.org/fhir/tools/StructureDefinition/ig-parameter"
    }],
    "resource" : [{
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "Endpoint"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "Endpoint-EndpointAlpenConnectPGKHub.html"
      }],
      "reference" : {
        "reference" : "Endpoint/EndpointAlpenConnectPGKHub"
      },
      "name" : "AlpenConnect PGK Hub Endpoint",
      "description" : "This example illustrates a Matrix homeserver endpoint associated with the fictional PGK Hub Operator organization AlpenConnect Services GmbH. The endpoint has Trust Level 4.",
      "exampleCanonical" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-endpoint"
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "Organization"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "Organization-OrganizationAlpenConnectServicesGmbH.html"
      }],
      "reference" : {
        "reference" : "Organization/OrganizationAlpenConnectServicesGmbH"
      },
      "name" : "AlpenConnect Services GmbH",
      "description" : "This example illustrates a FHIR Organization instance representing an approved PGK Hub operator conforming to the PGK Hub Operator profile. The organization has successfully completed the formal approval process and is assigned Trust Level 4.",
      "exampleCanonical" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/BRZPDOrganizationPGKHubOperator"
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "Organization"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "Organization-OrganizationAmadeusSpitalInnereMedizin.html"
      }],
      "reference" : {
        "reference" : "Organization/OrganizationAmadeusSpitalInnereMedizin"
      },
      "name" : "Amadeus Spital - Abteilung für Innere Medizin",
      "description" : "This example illustrates a sub-organization representing the Department of Internal Medicine within Amadeus Spital.",
      "exampleCanonical" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-ehvd-organization"
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "OrganizationAffiliation"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "OrganizationAffiliation-OrganizationAffiliationAmadeusSpitalAlpenConnect.html"
      }],
      "reference" : {
        "reference" : "OrganizationAffiliation/OrganizationAffiliationAmadeusSpitalAlpenConnect"
      },
      "name" : "Amadeus Spital - AlpenConnect PGK Hub Affiliation",
      "description" : "This example illustrates the affiliation between the fictional healthcare organization Amadeus Spital and the PGK Hub operator AlpenConnect Services GmbH. The hospital participates in PGK communication services through a hub operated by an external provider.",
      "exampleCanonical" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-affiliation"
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "Organization"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "Organization-OrganizationAmadeusSpitalKardiologie.html"
      }],
      "reference" : {
        "reference" : "Organization/OrganizationAmadeusSpitalKardiologie"
      },
      "name" : "Amadeus Spital - Ambulanz für Kardiologie",
      "description" : "This example illustrates a sub-sub-organization representing the Cardiology Outpatient Clinic within the Department of Internal Medicine of Amadeus Spital.",
      "exampleCanonical" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-ehvd-organization"
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "Organization"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "Organization-OrganizationAmadeusSpitalEHVD.html"
      }],
      "reference" : {
        "reference" : "Organization/OrganizationAmadeusSpitalEHVD"
      },
      "name" : "Amadeus Spital - eHVD Organization",
      "description" : "This example illustrates a healthcare organization registered in the Austrian eHVD and assigned Trust Level 3.",
      "exampleCanonical" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-ehvd-organization"
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-ehvd-gda-organization.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/ehvd-gda-organization"
      },
      "name" : "eHVD GDA Organization",
      "description" : "This profile defines a FHIR Organization representing a healthcare organization that has assigned an Austrian GDA OID.",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-ehvd-practitioner.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/ehvd-practitioner"
      },
      "name" : "eHVD Practitioner",
      "description" : "TBD",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-ehvd-practitioner-role.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/ehvd-practitioner-role"
      },
      "name" : "eHVD Practitioner Role",
      "description" : "TBD",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-pgk-ehvd-organization.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/pgk-ehvd-organization"
      },
      "name" : "PGK eHVD Organization",
      "description" : "This profile defines a FHIR Organization representing a healthcare organization registered in the Austrian eHVD. PGK Organizations conforming to this profile are assigned the PGK Trust Level 3, indicating that their identity and status as a healthcare provider are established through the eHVD.",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-pgk-healthcare-service.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/pgk-healthcare-service"
      },
      "name" : "PGK Healthcare Service",
      "description" : "TBD",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-pgk-hub-affiliation-ehvd.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/pgk-hub-affiliation-ehvd"
      },
      "name" : "PGK Hub Affiliation",
      "description" : "This profile defines the requirements for a FHIR OrganizationAffiliation representing the relationship between a PGK Hub operator and a healthcare organization. The PGK Hub operator is referenced through the organization element, while the healthcare organization is referenced through the participatingOrganization element.",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-pgk-hub-affiliation.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/pgk-hub-affiliation"
      },
      "name" : "PGK Hub Affiliation",
      "description" : "This profile defines the requirements for a FHIR OrganizationAffiliation representing the relationship between a PGK Hub operator and a healthcare organization. The PGK Hub operator is referenced through the organization element, while the healthcare organization is referenced through the participatingOrganization element.",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-pgk-hub-endpoint.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/pgk-hub-endpoint"
      },
      "name" : "PGK Hub Endpoint",
      "description" : "This profile defines a FHIR Endpoint resource used in the Plattform Gerichtete Kommunikation (PGK) Provider Directory to represent the URL of a Matrix homeserver. The endpoint is associated with a PGK Hub Operator through the managingOrganization element. The Endpoint resource is created as part of a defined organizational process. The URL of the Matrix homeserver is stored in the address element.",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-BRZPDOrganizationPGKHubOperator.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/BRZPDOrganizationPGKHubOperator"
      },
      "name" : "PGK Hub Operator",
      "description" : "This profile defines the requirements for a FHIR Organization representing an entity that operates a PGK (Plattform Gerichtete Kommunikation) Hub based on the Matrix communication protocol. The organization is responsible for the technical and organizational operation of the hub. Organizations conforming to this profile are assigned Trust Level 4, indicating a high level of trust established through a formal approval process.",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-pgk-hub-registered-organization.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/pgk-hub-registered-organization"
      },
      "name" : "PGK Hub-Registrated Organization",
      "description" : "This profile defines a FHIR Organization representing a healthcare service organization registered by a PGK Hub operator. The organization is not recognized as a healthcare provider in the Austrian eHVD and is therefore assigned Trust Level 2. Its registration and identity information are managed by the responsible PGK Hub operator.",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-pgk-tl2-practitioner-role.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/pgk-tl2-practitioner-role"
      },
      "name" : "PGK TL2 Practitioner Role",
      "description" : "TBD",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "StructureDefinition:resource"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "StructureDefinition-pgk-tl3-practitioner-role.html"
      }],
      "reference" : {
        "reference" : "StructureDefinition/pgk-tl3-practitioner-role"
      },
      "name" : "PGK TL3 Practitioner Role",
      "description" : "TBD",
      "exampleBoolean" : false
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "OrganizationAffiliation"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "OrganizationAffiliation-OrganizationAffiliationAlpenVitalAlpenConnect.html"
      }],
      "reference" : {
        "reference" : "OrganizationAffiliation/OrganizationAffiliationAlpenVitalAlpenConnect"
      },
      "name" : "Sanitätshaus AlpenVital - AlpenConnect PGK Hub Affiliation",
      "description" : "This example illustrates the affiliation between the fictional medical equipment supplier Sanitätshaus AlpenVital GmbH and the PGK Hub operator AlpenConnect Services GmbH. The medical equipment supplier is registered by the hub operator and participates in PGK communication services through its Matrix homeserver.",
      "exampleCanonical" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-affiliation"
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/tools/StructureDefinition/resource-information",
        "valueString" : "Organization"
      },
      {
        "url" : "http://hl7.org/fhir/StructureDefinition/implementationguide-page",
        "valueUri" : "Organization-OrganizationSanitaetshausAlpenVital.html"
      }],
      "reference" : {
        "reference" : "Organization/OrganizationSanitaetshausAlpenVital"
      },
      "name" : "Sanitätshaus AlpenVital GmbH",
      "description" : "This example illustrates a fictional medical equipment supplier registered by a PGK Hub operator. The organization receives and processes prescriptions for medical aids and assistive devices. As the organization is not registered in the Austrian eHVD, it is assigned Trust Level 2.",
      "exampleCanonical" : "http://fhir.hl7.at/brz/providerdirectory/r4/StructureDefinition/pgk-hub-registered-organization"
    }],
    "page" : {
      "nameUrl" : "toc.html",
      "title" : "Table of Contents",
      "generation" : "html",
      "page" : [{
        "nameUrl" : "index.html",
        "title" : "Home",
        "generation" : "markdown"
      },
      {
        "nameUrl" : "gda-oid-lifecycle.html",
        "title" : "Gda Oid Lifecycle",
        "generation" : "markdown"
      }]
    },
    "parameter" : [{
      "code" : "path-resource",
      "value" : "input/capabilities"
    },
    {
      "code" : "path-resource",
      "value" : "input/examples"
    },
    {
      "code" : "path-resource",
      "value" : "input/extensions"
    },
    {
      "code" : "path-resource",
      "value" : "input/models"
    },
    {
      "code" : "path-resource",
      "value" : "input/operations"
    },
    {
      "code" : "path-resource",
      "value" : "input/profiles"
    },
    {
      "code" : "path-resource",
      "value" : "input/resources"
    },
    {
      "code" : "path-resource",
      "value" : "input/vocabulary"
    },
    {
      "code" : "path-resource",
      "value" : "input/maps"
    },
    {
      "code" : "path-resource",
      "value" : "input/testing"
    },
    {
      "code" : "path-resource",
      "value" : "input/history"
    },
    {
      "code" : "path-resource",
      "value" : "fsh-generated/resources"
    },
    {
      "code" : "path-pages",
      "value" : "input/assets"
    },
    {
      "code" : "path-pages",
      "value" : "input/images"
    },
    {
      "code" : "path-tx-cache",
      "value" : "input-cache/txcache"
    }]
  }
}

```
