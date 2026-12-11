# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE WHOQOL-BREF Answer Scales - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE WHOQOL-BREF Answer Scales**

## CodeSystem: AT PreNUDGE WHOQOL-BREF Answer Scales 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/whoqol-bref-scale | *Version*:0.1.0 | |
| Active as of 2026-12-11 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:WHOQOLBrefScale |

 
Consolidated CodeSystem for all answer scales of the WHOQOL-BREF questionnaire. The correspondence to the LOINC answer lists is documented on this page. 

### Relation to the LOINC answer lists

The WHOQOL-BREF items carry LOINC item codes (98918-6 … 98943-4, see the [Questionnaire](Questionnaire-WhoQolBrefQuestionnaire.md)). LOINC also defines WHOQOL-specific answer lists for these items. PreNUDGE keeps its own codes, because the score calculation reads the numeric value from the code (e.g. `S4` → 4) and the German display texts follow the official German version of the WHOQOL-BREF ([WHO](https://www.who.int/tools/whoqol/whoqol-bref)). The table documents how the codes correspond; no ConceptMap is provided.

| | | | | | | | |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Q (quality) | Q1 | [LL6071-6](https://loinc.org/LL6071-6) | LA9615-1 | LA8969-3 | LA32716-5 | LA8967-7 | LA13913-1 |
| Q (quality) | Q15 | see note 2 |   |   |   |   |   |
| S (satisfaction) | Q2, Q16–Q25 | [LL6072-4](https://loinc.org/LL6072-4) | LA14638-3 | LA29496-9 | LA31733-1 | LA29495-1 | LA14642-5 |
| I (intensity) | Q3–Q6 | [LL6073-2](https://loinc.org/LL6073-2) | LA6568-5 | LA13940-4 | LA14467-7 | LA13914-9 | LA32688-6 |
| I (intensity) | Q7–Q9 | [LL6074-0](https://loinc.org/LL6074-0) | LA6568-5 | LA13940-4 | LA14467-7 | LA13914-9 | LA14868-6 |
| C (capacity) | Q10–Q14 | [LL6058-3](https://loinc.org/LL6058-3) | LA6568-5 | LA13940-4 | LA13939-6 | LA13938-8 | LA13937-0 |
| F (frequency) | Q26 | [LL6077-3](https://loinc.org/LL6077-3) | LA6270-8 | LA32689-4 | LA32690-2 | LA14985-8 | LA9933-8 |

Column 1–5 is the PreNUDGE code with that number, e.g. `S1` "Sehr unzufrieden" = LA14638-3 "Very dissatisfied".

Notes:

1. **Intensity:**LOINC splits the PreNUDGE scale I into two lists that differ only in answer 5 ("An extreme amount" for Q3–Q6, "Extremely" for Q7–Q9). The LOINC code for`I5`therefore depends on the item.
1. **Q15**("Wie gut können Sie sich fortbewegen?"): the WHOQOL-BREF uses the quality scale (very poor … very good), as in the German version and in this IG. LOINC assigns LL6058-3 (not at all … completely) to 98932-7, which does not match the instrument. The quality answers of LL6071-6 would correspond, but LOINC does not assign that list to Q15.
1. Besides the WHOQOL-specific lists above, LOINC assigns a second, generic answer list to each item (e.g. LL5813-2, LL5657-3, LL3193-1, LL6005-4). These do not match the WHOQOL-BREF answer options.

 This Code system is referenced in the content logical definition of the following value sets: 

* This CodeSystem is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "whoqol-bref-scale",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/whoqol-bref-scale",
  "version" : "0.1.0",
  "name" : "WHOQOLBrefScale",
  "title" : "AT PreNUDGE WHOQOL-BREF Answer Scales",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-11T19:49:54+00:00",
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
  "description" : "Consolidated CodeSystem for all answer scales of the WHOQOL-BREF questionnaire. The correspondence to the LOINC answer lists is documented on this page.",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 30,
  "property" : [{
    "code" : "scale",
    "description" : "The answer scale this code belongs to.",
    "type" : "string"
  },
  {
    "code" : "score",
    "description" : "The numeric score value for calculation.",
    "type" : "integer"
  }],
  "concept" : [{
    "code" : "Q",
    "display" : "Quality",
    "definition" : "Antwortskala: Qualität",
    "concept" : [{
      "code" : "Q1",
      "display" : "Sehr schlecht",
      "property" : [{
        "code" : "scale",
        "valueString" : "quality"
      },
      {
        "code" : "score",
        "valueInteger" : 1
      }]
    },
    {
      "code" : "Q2",
      "display" : "Schlecht",
      "property" : [{
        "code" : "scale",
        "valueString" : "quality"
      },
      {
        "code" : "score",
        "valueInteger" : 2
      }]
    },
    {
      "code" : "Q3",
      "display" : "Mittelmäßig",
      "property" : [{
        "code" : "scale",
        "valueString" : "quality"
      },
      {
        "code" : "score",
        "valueInteger" : 3
      }]
    },
    {
      "code" : "Q4",
      "display" : "Gut",
      "property" : [{
        "code" : "scale",
        "valueString" : "quality"
      },
      {
        "code" : "score",
        "valueInteger" : 4
      }]
    },
    {
      "code" : "Q5",
      "display" : "Sehr gut",
      "property" : [{
        "code" : "scale",
        "valueString" : "quality"
      },
      {
        "code" : "score",
        "valueInteger" : 5
      }]
    }]
  },
  {
    "code" : "S",
    "display" : "Satisfaction",
    "definition" : "Antwortskala: Zufriedenheit",
    "concept" : [{
      "code" : "S1",
      "display" : "Sehr unzufrieden",
      "property" : [{
        "code" : "scale",
        "valueString" : "satisfaction"
      },
      {
        "code" : "score",
        "valueInteger" : 1
      }]
    },
    {
      "code" : "S2",
      "display" : "Unzufrieden",
      "property" : [{
        "code" : "scale",
        "valueString" : "satisfaction"
      },
      {
        "code" : "score",
        "valueInteger" : 2
      }]
    },
    {
      "code" : "S3",
      "display" : "Weder zufrieden noch unzufrieden",
      "property" : [{
        "code" : "scale",
        "valueString" : "satisfaction"
      },
      {
        "code" : "score",
        "valueInteger" : 3
      }]
    },
    {
      "code" : "S4",
      "display" : "Zufrieden",
      "property" : [{
        "code" : "scale",
        "valueString" : "satisfaction"
      },
      {
        "code" : "score",
        "valueInteger" : 4
      }]
    },
    {
      "code" : "S5",
      "display" : "Sehr zufrieden",
      "property" : [{
        "code" : "scale",
        "valueString" : "satisfaction"
      },
      {
        "code" : "score",
        "valueInteger" : 5
      }]
    }]
  },
  {
    "code" : "I",
    "display" : "Intensity",
    "definition" : "Antwortskala: Intensität",
    "concept" : [{
      "code" : "I1",
      "display" : "Überhaupt nicht",
      "property" : [{
        "code" : "scale",
        "valueString" : "intensity"
      },
      {
        "code" : "score",
        "valueInteger" : 1
      }]
    },
    {
      "code" : "I2",
      "display" : "Ein wenig",
      "property" : [{
        "code" : "scale",
        "valueString" : "intensity"
      },
      {
        "code" : "score",
        "valueInteger" : 2
      }]
    },
    {
      "code" : "I3",
      "display" : "Mittelmäßig",
      "property" : [{
        "code" : "scale",
        "valueString" : "intensity"
      },
      {
        "code" : "score",
        "valueInteger" : 3
      }]
    },
    {
      "code" : "I4",
      "display" : "Ziemlich",
      "property" : [{
        "code" : "scale",
        "valueString" : "intensity"
      },
      {
        "code" : "score",
        "valueInteger" : 4
      }]
    },
    {
      "code" : "I5",
      "display" : "Äußerst",
      "property" : [{
        "code" : "scale",
        "valueString" : "intensity"
      },
      {
        "code" : "score",
        "valueInteger" : 5
      }]
    }]
  },
  {
    "code" : "C",
    "display" : "Capacity",
    "definition" : "Antwortskala: Kapazität",
    "concept" : [{
      "code" : "C1",
      "display" : "Überhaupt nicht",
      "property" : [{
        "code" : "scale",
        "valueString" : "capacity"
      },
      {
        "code" : "score",
        "valueInteger" : 1
      }]
    },
    {
      "code" : "C2",
      "display" : "Eher nicht",
      "property" : [{
        "code" : "scale",
        "valueString" : "capacity"
      },
      {
        "code" : "score",
        "valueInteger" : 2
      }]
    },
    {
      "code" : "C3",
      "display" : "Halbwegs",
      "property" : [{
        "code" : "scale",
        "valueString" : "capacity"
      },
      {
        "code" : "score",
        "valueInteger" : 3
      }]
    },
    {
      "code" : "C4",
      "display" : "Überwiegend",
      "property" : [{
        "code" : "scale",
        "valueString" : "capacity"
      },
      {
        "code" : "score",
        "valueInteger" : 4
      }]
    },
    {
      "code" : "C5",
      "display" : "Völlig",
      "property" : [{
        "code" : "scale",
        "valueString" : "capacity"
      },
      {
        "code" : "score",
        "valueInteger" : 5
      }]
    }]
  },
  {
    "code" : "F",
    "display" : "Frequency",
    "definition" : "Antwortskala: Häufigkeit",
    "concept" : [{
      "code" : "F1",
      "display" : "Niemals",
      "property" : [{
        "code" : "scale",
        "valueString" : "frequency"
      },
      {
        "code" : "score",
        "valueInteger" : 1
      }]
    },
    {
      "code" : "F2",
      "display" : "Nicht oft",
      "property" : [{
        "code" : "scale",
        "valueString" : "frequency"
      },
      {
        "code" : "score",
        "valueInteger" : 2
      }]
    },
    {
      "code" : "F3",
      "display" : "Zeitweilig",
      "property" : [{
        "code" : "scale",
        "valueString" : "frequency"
      },
      {
        "code" : "score",
        "valueInteger" : 3
      }]
    },
    {
      "code" : "F4",
      "display" : "Oftmals",
      "property" : [{
        "code" : "scale",
        "valueString" : "frequency"
      },
      {
        "code" : "score",
        "valueInteger" : 4
      }]
    },
    {
      "code" : "F5",
      "display" : "Immer",
      "property" : [{
        "code" : "scale",
        "valueString" : "frequency"
      },
      {
        "code" : "score",
        "valueInteger" : 5
      }]
    }]
  }]
}

```
