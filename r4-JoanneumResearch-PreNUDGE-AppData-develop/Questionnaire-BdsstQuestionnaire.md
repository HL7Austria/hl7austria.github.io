# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Brief Daily Stressors Screening Tool (BDSST) - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Brief Daily Stressors Screening Tool (BDSST)**

## Questionnaire: Brief Daily Stressors Screening Tool (BDSST) 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/BdsstQuestionnaire | *Version*:0.9.0 | |
| Active as of 2026-12-15 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:BdsstQuestionnaire |
| **Usage:**Clinical Focus: Psychosocial Factors, Clinical Focus: Self-reported stress | | |
| **Copyright/Legal**: Scholten, S., Lavallee, K., Velten, J., Zhang, X.-C., & Margraf, J. (2020). The brief daily stressors screening tool: An introduction and evaluation. Stress and Health, 36(5), 686–692. https://doi.org/10.1002/smi.2965. German instrument: https://fbz-bochum.de/bdsst-brief-daily-stressors-screening-tool. The authors' permission for use in commercial apps is conditional on attribution and free use. See https://github.com/jr-health/prenudge-health-profile/issues/14#issuecomment-7280840404. | | |

 
German BDSST for self-reported daily stressors over the past 12 months. PreNUDGE sums all ten items (0–40). 



## Resource Content

```json
{
  "resourceType" : "Questionnaire",
  "id" : "BdsstQuestionnaire",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-questionnaire"]
  },
  "language" : "de",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/BdsstQuestionnaire",
  "version" : "0.9.0",
  "name" : "BdsstQuestionnaire",
  "title" : "Brief Daily Stressors Screening Tool (BDSST)",
  "status" : "active",
  "experimental" : false,
  "subjectType" : ["Patient"],
  "date" : "2026-12-15T16:12:44+00:00",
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
  "description" : "German BDSST for self-reported daily stressors over the past 12 months. PreNUDGE sums all ten items (0–40).",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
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
        "code" : "self-reported-stress"
      }]
    }
  }],
  "copyright" : "Scholten, S., Lavallee, K., Velten, J., Zhang, X.-C., & Margraf, J. (2020). The brief daily stressors screening tool: An introduction and evaluation. Stress and Health, 36(5), 686–692. https://doi.org/10.1002/smi.2965. German instrument: https://fbz-bochum.de/bdsst-brief-daily-stressors-screening-tool. The authors' permission for use in commercial apps is conditional on attribution and free use. See https://github.com/jr-health/prenudge-health-profile/issues/14#issuecomment-7280840404.",
  "code" : [{
    "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
    "code" : "bdsst"
  }],
  "item" : [{
    "linkId" : "bdsst",
    "text" : "Alltägliche Belastungen",
    "type" : "group",
    "item" : [{
      "linkId" : "bdsst-intro",
      "text" : "Es gibt im Alltag gelegentlich kleinere und größere Herausforderungen, die ständig wiederkehren können, an die man sich manchmal nicht gewöhnen kann und die mehr oder weniger belastend sein können. Bitte kreuzen Sie an, ob und wie stark Sie durch die folgenden Ärgernisse oder Unannehmlichkeiten in den vergangenen 12 Monaten belastet waren.",
      "type" : "display"
    },
    {
      "linkId" : "bdsst-burden",
      "text" : "Meine Belastung durch:",
      "type" : "display"
    },
    {
      "linkId" : "bdsst-q1",
      "text" : "Schwierigkeiten mit sozialen Verpflichtungen (z.B. Vereine, Organisationen)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-q2",
      "text" : "Schwierigkeiten mit familiären Verpflichtungen (z.B. Haushalt, Pflegeleistungen, Kindererziehung, Schule)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-q3",
      "text" : "Gesundheitliche Probleme (z.B. Krankheiten, chronische Leiden)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-q4",
      "text" : "Finanzielle Einschränkungen (z.B. niedriges Einkommen, Ratenzahlungen)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-q5",
      "text" : "Unzufriedenheit mit dem Studium/der Arbeit (z.B. Prüfungen, Unterforderung, Überforderung)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-q6",
      "text" : "Schwierigkeiten mit (Neben-)Tätigkeiten (z.B. Vereinbarkeit mit dem Studium, hohe Verantwortung, Lärmbelästigung)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-q7",
      "text" : "Unzufriedenheit mit Wohnsituation (z.B. Lärm, zu kleine Wohnung)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-conflicts",
      "text" : "Häufige Unstimmigkeiten, Auseinandersetzungen, Spannungen mit:",
      "type" : "display"
    },
    {
      "linkId" : "bdsst-q8",
      "text" : "Nahestehenden Personen (z.B. Familie, im Haushalt, Freunde, Partner/Partnerin)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-q9",
      "text" : "Anderen Personen (z.B. Kollegen, Kommilitonen/innen, Nachbarn, Mietern, Vermietern)",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "linkId" : "bdsst-q10",
      "text" : "Sonstige Belastungen, die bisher noch nicht erwähnt wurden",
      "type" : "choice",
      "required" : true,
      "answerOption" : [{
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "0",
          "display" : "0 – Gar nicht"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "1",
          "display" : "1"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "2",
          "display" : "2"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "3",
          "display" : "3"
        }
      },
      {
        "valueCoding" : {
          "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes",
          "code" : "4",
          "display" : "4 – Sehr stark"
        }
      }]
    },
    {
      "extension" : [{
        "url" : "http://hl7.org/fhir/uv/sdc/StructureDefinition/sdc-questionnaire-calculatedExpression",
        "valueExpression" : {
          "description" : "Sum of all ten items. A missing answer leaves the score empty.",
          "language" : "text/fhirpath",
          "expression" : "%resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q1').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q2').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q3').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q4').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q5').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q6').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q7').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q8').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q9').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger() + %resource.item.where(linkId='bdsst').item.where(linkId='bdsst-q10').answer.value.ofType(Coding).where(system='https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/at-prenudge-bdsst-codes').code.toInteger()"
        }
      }],
      "linkId" : "bdsst-total-score",
      "text" : "BDSST-Gesamtscore (0–40)",
      "type" : "integer",
      "readOnly" : true
    },
    {
      "linkId" : "bdsst-comment",
      "text" : "Haben Sie zu Ihren Antworten noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string"
    }]
  }]
}

```
