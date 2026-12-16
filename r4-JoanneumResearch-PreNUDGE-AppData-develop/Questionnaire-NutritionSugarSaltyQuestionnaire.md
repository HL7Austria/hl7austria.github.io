# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\Konsumhäufigkeit fett-, zucker- und salzreicher Lebensmittel und energiereicher Getränke - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **Konsumhäufigkeit fett-, zucker- und salzreicher Lebensmittel und energiereicher Getränke**

## Questionnaire: Konsumhäufigkeit fett-, zucker- und salzreicher Lebensmittel und energiereicher Getränke 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/NutritionSugarSaltyQuestionnaire | *Version*:0.9.0 | |
| Active as of 2026-12-16 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:NutritionSugarSaltyQuestionnaire |
| **Usage:**Clinical Focus: Nutrition, Clinical Focus: Consumption of sugary and salty foods (portions/week) | | |

 
PreNUDGE minimal-set questionnaire on the consumption frequency of fatty, sugary, and salty foods and energy-dense drinks in a typical week. The question groups foods and drinks in line with the Austrian dietary guidelines. The question reuses the frequency categories and soft-drink guidance from ATHIS 2025 item DH6. 



## Resource Content

```json
{
  "resourceType" : "Questionnaire",
  "id" : "NutritionSugarSaltyQuestionnaire",
  "meta" : {
    "profile" : ["https://fhir.hl7.at/prenudge/appdata/r4/StructureDefinition/at-prenudge-questionnaire"]
  },
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/Questionnaire/NutritionSugarSaltyQuestionnaire",
  "version" : "0.9.0",
  "name" : "NutritionSugarSaltyQuestionnaire",
  "title" : "Konsumhäufigkeit fett-, zucker- und salzreicher Lebensmittel und energiereicher Getränke",
  "status" : "active",
  "experimental" : false,
  "subjectType" : ["Patient"],
  "date" : "2026-12-16T11:35:24+00:00",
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
  "description" : "PreNUDGE minimal-set questionnaire on the consumption frequency of fatty, sugary, and salty foods and energy-dense drinks in a typical week. The question groups foods and drinks in line with the Austrian dietary guidelines. The question reuses the frequency categories and soft-drink guidance from ATHIS 2025 item DH6.",
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "focus"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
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
        "code" : "sugary-salty-foods-portions-week"
      }]
    }
  }],
  "item" : [{
    "linkId" : "DH6",
    "text" : "DH6: Wie oft konsumieren Sie fett-, zucker- und salzreiche Lebensmittel, wie Süßigkeiten, Mehlspeisen, Knabbereien und trinken Sie energiereiche Getränke wie Limonaden in einer typischen Woche?\n\nDazu zählen: zuckerhaltige Erfrischungsgetränke (\"Softdrinks\") wie Cola, Fanta, Sprite, Eistee, Energy-Drinks; zuckerhaltige Limonaden; zuckerhaltige Sirup-Getränke.\n\nNicht dazu zählen: Erfrischungsgetränke mit ausschließlich künstlichen Süßstoffen; Diät-, Light- und Zero-Getränke; gezuckerter Tee oder Kaffee.",
    "type" : "choice",
    "required" : true,
    "repeats" : false,
    "answerOption" : [{
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "diet-daily-or-more",
        "display" : "Täglich oder mehrmals täglich"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "diet-4-6-per-week",
        "display" : "4 bis 6 Mal pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "diet-1-3-per-week",
        "display" : "1 bis 3 Mal pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "diet-less-than-once-per-week",
        "display" : "Weniger als einmal pro Woche"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "diet-never",
        "display" : "Nie"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "meta-unknown",
        "display" : "Weiß nicht"
      }
    },
    {
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/athis-answers",
        "code" : "meta-not-stated",
        "display" : "Keine Angabe"
      }
    }],
    "item" : [{
      "linkId" : "DH6-comment",
      "text" : "Haben Sie zu Ihrer Antwort noch einen Kommentar oder etwas hinzuzufügen?",
      "type" : "string"
    }]
  }]
}

```
