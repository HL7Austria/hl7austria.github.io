# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Höchster abgeschlossener Bildungsabschluss - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Höchster abgeschlossener Bildungsabschluss**

## Questionnaire: Höchster abgeschlossener Bildungsabschluss 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EducationQuestionnaire | *Version*:0.9.0 | |
| Active as of 2026-12-15 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:EducationQuestionnaire |
| **Usage:**Clinical Focus: Sociodemographic Data, Clinical Focus: Highest completed education (ISCED level) | | |

 
A simple questionnaire asking for the person's highest completed education level using six ISCED-based answer categories. 



## Resource Content

```json
{
  "resourceType" : "Questionnaire",
  "id" : "EducationQuestionnaire",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-questionnaire"]
  },
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/EducationQuestionnaire",
  "version" : "0.9.0",
  "name" : "EducationQuestionnaire",
  "title" : "Höchster abgeschlossener Bildungsabschluss",
  "status" : "active",
  "experimental" : false,
  "subjectType" : ["Patient"],
  "date" : "2026-12-15T16:03:39+00:00",
  "publisher" : "The PreNUDGE Consortium",
  "contact" : [{
    "name" : "The PreNUDGE Consortium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://prenudge.at"
    }]
  },
  {
    "name" : "The PreNUDGE Consortium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://prenudge.at",
      "use" : "work"
    }]
  }],
  "description" : "A simple questionnaire asking for the person's highest completed education level using six ISCED-based answer categories.",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }]
    }
  },
  {
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-observation",
        "code" : "education-level-isced"
      }]
    }
  }],
  "item" : [{
    "linkId" : "highest-completed-education",
    "code" : [{
      "system" : "http://loinc.org",
      "code" : "82589-3",
      "display" : "Highest level of education"
    }],
    "text" : "Was ist Ihre höchste erfolgreich abgeschlossene Ausbildung / Ihr höchster Schul- bzw. Berufsbildungsabschluss?",
    "type" : "choice",
    "required" : true,
    "answerOption" : [{
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level",
        "code" : "isced-1",
        "display" : "ISCED 1: Volksschule, Sonderschule"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level",
        "code" : "isced-2",
        "display" : "ISCED 2: Hauptschule, Neue Mittelschule, AHS-Unterstufe"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level",
        "code" : "isced-3",
        "display" : "ISCED 3: AHS-Oberstufe (mit Matura), Polytechnische Schulen, Lehre ohne Matura, berufsbildende Pflichtschulen, berufs- und lehrerbildende mittlere Schulen, sonstige berufsbildende Schulen, Schulen für den medizinisch-technischen Fachdienst"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level",
        "code" : "isced-4",
        "display" : "ISCED 4: Berufsreifeprüfung (Lehre mit Matura), Gesundheits- und Krankenpflegeschule, mittlere und höhere Speziallehrgänge"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level",
        "code" : "isced-5",
        "display" : "ISCED 5: BHS-Abschluss (HAK, HLW, HTL), Meister-, Werkmeister- und Bauhandwerkerschule, Aufbaulehrgänge, Kollegs, berufsbildende Akademie, Universitätslehrgang (unter 2 Jahren)"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-isced-2011-education-level",
        "code" : "isced-6-8",
        "display" : "ISCED 6–8: Bachelor-, Master-, Diplom- und Doktoratstudium"
      }
    }],
    "item" : [{
      "linkId" : "comment",
      "text" : "Haben Sie zu Ihrer Antwort noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string"
    }]
  }]
}

```
