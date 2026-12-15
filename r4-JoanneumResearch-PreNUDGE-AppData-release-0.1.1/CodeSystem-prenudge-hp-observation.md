# HL7.AT.FHIR.PRENUDGE.APPDATA.R4\AT PreNUDGE Health Profile Indicators - FHIR® v4.0.1

* [**Table of Contents**](toc.md)
* [**Artifacts Summary**](artifacts.md)
* **AT PreNUDGE Health Profile Indicators**

## CodeSystem: AT PreNUDGE Health Profile Indicators 

| | | |
| :--- | :--- | :--- |
| *Official URL*:https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-observation | *Version*:0.1.1 | |
| Draft as of 2026-12-15 | *Responsible:*[The PreNUDGE Consortium](https://prenudge.at) | *Computable Name*:AtPrenudgeCodeSystemHpObservation |

 
Indicators (observations) of the PreNUDGE Health Profile. The code is the health-profile key; the property category gives the health-profile category. 

Indicators of the PreNUDGE Health Profile. Profiles and questionnaires refer to them in `useContext` (code `focus`), see [Health Profile categories and indicators](background.md#health-profile-categories-and-indicators) and the [overview on the home page](index.md).

 This Code system is referenced in the content logical definition of the following value sets: 

* This CodeSystem is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "prenudge-hp-observation",
  "language" : "en",
  "url" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-observation",
  "version" : "0.1.1",
  "name" : "AtPrenudgeCodeSystemHpObservation",
  "title" : "AT PreNUDGE Health Profile Indicators",
  "status" : "draft",
  "experimental" : false,
  "date" : "2026-12-15T11:44:22+00:00",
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
  "description" : "Indicators (observations) of the PreNUDGE Health Profile. The code is the health-profile key; the property category gives the health-profile category.",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 58,
  "property" : [{
    "code" : "category",
    "description" : "Health-profile category of the indicator (code from prenudge-hp-category)",
    "type" : "Coding"
  }],
  "concept" : [{
    "code" : "alcohol-consumption-frequency-and-amount",
    "display" : "Alcohol consumption frequency (days/week or drinks/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Alkohol (Tage/Woche und Getränke/Tag)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "alcohol"
      }
    }]
  },
  {
    "code" : "body-mass-index",
    "display" : "Body-Mass-Index (kg/m²)",
    "designation" : [{
      "language" : "de",
      "value" : "Body-Mass-Index (kg/m²)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "anthropometry"
      }
    }]
  },
  {
    "code" : "waist-circumference",
    "display" : "Waist circumference (cm)",
    "designation" : [{
      "language" : "de",
      "value" : "Taillen-/Bauchumfang (cm)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "anthropometry"
      }
    }]
  },
  {
    "code" : "waist-to-hip-ratio",
    "display" : "Waist-to-hip ratio (WHR)",
    "designation" : [{
      "language" : "de",
      "value" : "Hüft-Taillen-Verhältnis"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "anthropometry"
      }
    }]
  },
  {
    "code" : "chronic-cough",
    "display" : "Chronic Cough",
    "designation" : [{
      "language" : "de",
      "value" : "Husten"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "chronic-cough"
      }
    }]
  },
  {
    "code" : "cereals-potatoes-portions-day",
    "display" : "Cereals, potatoes (portions/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Getreide/Erdäpfel (Portionen/Tag)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "dairy-products-portions-day",
    "display" : "Dairy products (portions/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Milchprodukte (Portionen/Tag)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "eggs",
    "display" : "eggs",
    "designation" : [{
      "language" : "de",
      "value" : "Eier (Portionen/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "fish-portions-week",
    "display" : "Fish (portions/week)",
    "designation" : [{
      "language" : "de",
      "value" : "Fisch (Portionen/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "fruit-consumption",
    "display" : "Fruit consumption (portions/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Obst (Portionen/Tag)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "legumes-portions-week",
    "display" : "Legumes (portions/week)",
    "designation" : [{
      "language" : "de",
      "value" : "Hülsenfrüchte (Portionen/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "meat-portions-week",
    "display" : "Meat (portions/week)",
    "designation" : [{
      "language" : "de",
      "value" : "Fleisch (Portionen/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "non-alcoholic-unsweetened-drinks-glasses-day",
    "display" : "Non-alcoholic, unsweetened drinks (glasses/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Alkoholfreie, ungesüßte Getränke (Gläser/Tag) - österreichische Ernährungsempfehlungen"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "oils-fats-nuts-seeds-portions-day",
    "display" : "Oils, fats, nuts, and seeds (portions/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Öle/Fette/Nüsse/Samen (Portionen/Tag)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "sugary-salty-foods-portions-week",
    "display" : "Consumption of sugary and salty foods (portions/week)",
    "designation" : [{
      "language" : "de",
      "value" : "Zucker- fettes und salzreiche Lebensmittel (Portionen/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "vegetable-consumption",
    "display" : "Vegetable consumption (portions/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Gemüse (Portionen/Tag)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "nutrition"
      }
    }]
  },
  {
    "code" : "moderate-vigorous-endurance-oriented-activity-minutes-week",
    "display" : "Moderate and vigorous endurance-oriented activity (minutes/week)",
    "designation" : [{
      "language" : "de",
      "value" : "Moderate und intensive ausdauerorientierte Aktivität (Minuten/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "physical-activity"
      }
    }]
  },
  {
    "code" : "walking-steps-day",
    "display" : "Walking (steps/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Gehen (Schritte/Tag)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "physical-activity"
      }
    }]
  },
  {
    "code" : "balance-training",
    "display" : "balance-training",
    "designation" : [{
      "language" : "de",
      "value" : "Gleichgewichtstraining"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "physical-activity"
      }
    }]
  },
  {
    "code" : "flexibility-training-units-weeks",
    "display" : "Flexibility and balance training (units/week)",
    "designation" : [{
      "language" : "de",
      "value" : "Beweglichkeitstraining (Einheiten/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "physical-activity"
      }
    }]
  },
  {
    "code" : "muscle-strengthening-exercises-units-week",
    "display" : "Muscle-strengthening exercises (units/week)",
    "designation" : [{
      "language" : "de",
      "value" : "Muskelkräftigende Übungen (Einheiten/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "physical-activity"
      }
    }]
  },
  {
    "code" : "sitting-hours-per-day",
    "display" : "Sitting time (hours/day)",
    "designation" : [{
      "language" : "de",
      "value" : "Sitzzeit (Stunden/Tag)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "physical-activity"
      }
    }]
  },
  {
    "code" : "potential-access-barriers",
    "display" : "Potential access barriers",
    "designation" : [{
      "language" : "de",
      "value" : "Diskriminierung im Gesundheitssystem"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
      }
    }]
  },
  {
    "code" : "self-reported-stress",
    "display" : "Self-reported stress",
    "designation" : [{
      "language" : "de",
      "value" : "Stress"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
      }
    }]
  },
  {
    "code" : "self-reported-resilience",
    "display" : "Self-reported coping ability (resilience)",
    "designation" : [{
      "language" : "de",
      "value" : "Resilienz"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
      }
    }]
  },
  {
    "code" : "self-reported-emotional-burden",
    "display" : "Self-reported emotional burden",
    "designation" : [{
      "language" : "de",
      "value" : "Emotionale Belastung"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
      }
    }]
  },
  {
    "code" : "fatigue",
    "display" : "Fatigue and daily energy/performance capacity",
    "designation" : [{
      "language" : "de",
      "value" : "Müdigkeit"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
      }
    }]
  },
  {
    "code" : "self-reported-significant-life-events",
    "display" : "Self-reported significant life events",
    "designation" : [{
      "language" : "de",
      "value" : "Bedeutende Lebensereignisse"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
      }
    }]
  },
  {
    "code" : "susceptibility-to-infection-number-period",
    "display" : "Susceptibility to infection (number within a defined period)",
    "designation" : [{
      "language" : "de",
      "value" : "Infektanfälligkeit (Anzahl innerhalb definierter Periode)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
      }
    }]
  },
  {
    "code" : "change-in-body-weight",
    "display" : "Change in body weight over defined periods (kg)",
    "designation" : [{
      "language" : "de",
      "value" : "Verlust des Körpergewichts (kg)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "psychosocial-factors"
      }
    }]
  },
  {
    "code" : "quality-of-life-score",
    "display" : "Quality of Life (0-100 Score)",
    "designation" : [{
      "language" : "de",
      "value" : "Lebensqualität (0-100 Score)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "quality-of-life"
      }
    }]
  },
  {
    "code" : "health-literacy",
    "display" : "Health literacy",
    "designation" : [{
      "language" : "de",
      "value" : "Verständnis von gesundheitsbezogener Information"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "self-management"
      }
    }]
  },
  {
    "code" : "reporting-symptoms-or-changes",
    "display" : "Reporting symptoms or changes to healthcare professionals",
    "designation" : [{
      "language" : "de",
      "value" : "Meldung von Symptomen oder Veränderungen an Fachkräfte"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "self-management"
      }
    }]
  },
  {
    "code" : "medication-side-effects",
    "display" : "Patient-reported medication side effects (adverse drug events)",
    "designation" : [{
      "language" : "de",
      "value" : "Nebenwirkungen von Medikamenten (Selbstangabe)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "self-management"
      }
    }]
  },
  {
    "code" : "blood-glucose-level",
    "display" : "Blood glucose level (mmol/l)",
    "designation" : [{
      "language" : "de",
      "value" : "Blutzuckerwert (mg/dl)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "self-management"
      }
    }]
  },
  {
    "code" : "blood-pressure",
    "display" : "Blood pressure (mmHg?)",
    "designation" : [{
      "language" : "de",
      "value" : "Blutdruck (mmHg)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "self-management"
      }
    }]
  },
  {
    "code" : "heart-rate",
    "display" : "Heart rate (bpm?)",
    "designation" : [{
      "language" : "de",
      "value" : "Herzfrequenz (bpm)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "self-management"
      }
    }]
  },
  {
    "code" : "vaccination-status-check",
    "display" : "Vaccination-status-check",
    "designation" : [{
      "language" : "de",
      "value" : "Impfstatus"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "self-management"
      }
    }]
  },
  {
    "code" : "self-reported-chronotype",
    "display" : "Self-reported chronotype",
    "designation" : [{
      "language" : "de",
      "value" : "Chronotyp"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sleep"
      }
    }]
  },
  {
    "code" : "sleep-hygiene-adherence-routines-week",
    "display" : "Sleep hygiene (frequency of adherence to sleep-promoting routines/week)",
    "designation" : [{
      "language" : "de",
      "value" : "Schlafhygiene (Häufigkeit der Einhaltung schlaffördernder Routinen/Woche)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sleep"
      }
    }]
  },
  {
    "code" : "sleep-duration",
    "display" : "Sleep duration (hours/night)",
    "designation" : [{
      "language" : "de",
      "value" : "Schlafdauer (Stunden/Nacht)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sleep"
      }
    }]
  },
  {
    "code" : "sleep-quality",
    "display" : "Self-assessment of sleep quality",
    "designation" : [{
      "language" : "de",
      "value" : "Schlafqualität"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sleep"
      }
    }]
  },
  {
    "code" : "time-taken-to-fall-asleep",
    "display" : "Time taken to fall asleep (average minutes)",
    "designation" : [{
      "language" : "de",
      "value" : "Dauer der Einschlafzeit (durchschnittliche Minuten)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sleep"
      }
    }]
  },
  {
    "code" : "smoking-status",
    "display" : "Smoking status (never, former, current)",
    "designation" : [{
      "language" : "de",
      "value" : "Rauchverhalten"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "smoking"
      }
    }]
  },
  {
    "code" : "attempts-to-give-up",
    "display" : "attempts to give up",
    "designation" : [{
      "language" : "de",
      "value" : "Entwöhnungsversuche (Anzahl/Jahr)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "smoking"
      }
    }]
  },
  {
    "code" : "nicotine-addiction",
    "display" : "nicotine addiction",
    "designation" : [{
      "language" : "de",
      "value" : "Nikotinabhängigkeit"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "smoking"
      }
    }]
  },
  {
    "code" : "pack-years",
    "display" : "Pack Years",
    "designation" : [{
      "language" : "de",
      "value" : "Pack years - nicht validiert mit Pulmologe entwickelt"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "smoking"
      }
    }]
  },
  {
    "code" : "age",
    "display" : "Age (years)",
    "designation" : [{
      "language" : "de",
      "value" : "Alter (Jahre)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "gender",
    "display" : "Gender (female, male, inter, diverse, open, unknown, no answer)",
    "designation" : [{
      "language" : "de",
      "value" : "Geschlecht (weiblich, männlich, inter, divers, offen, unbekannt, keine Angabe)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "housing-type",
    "display" : "Housing type (owned home, rented apartment, other)",
    "designation" : [{
      "language" : "de",
      "value" : "Wohnform (Eigenheim, Mietwohnung, Sonstiges)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "residence",
    "display" : "Residence (urban/rural)",
    "designation" : [{
      "language" : "de",
      "value" : "Wohnortgröße (Stadt/Land)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "marital-status",
    "display" : "Marital status (single, married, in a partnership, separated, widowed)",
    "designation" : [{
      "language" : "de",
      "value" : "Familienstand (ledig, verheiratet, in Partnerschaft, getrennt, verwitwet)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "ethnicity",
    "display" : "Origin (Ethnicity)",
    "designation" : [{
      "language" : "de",
      "value" : "Alltagssprache"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "education-level-isced",
    "display" : "Highest completed education (ISCED level)",
    "designation" : [{
      "language" : "de",
      "value" : "Höchste abgeschlossene Schulbildung (ISCED-Level)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "employment-status-income",
    "display" : "Employment status / Income",
    "designation" : [{
      "language" : "de",
      "value" : "Berufliche Situation / Einkommen"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "sexuelle-orientation",
    "display" : "sexuelle-orientation",
    "designation" : [{
      "language" : "de",
      "value" : "Sexuelle Orientierung"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "sociodemographic-data"
      }
    }]
  },
  {
    "code" : "employment",
    "display" : "Impairment of employment",
    "designation" : [{
      "language" : "de",
      "value" : "Erwerbstätigkeit (In Ausbildung; Erwerbstätig; In Pension / Ruhestand; Dauerhaft erwerbsunfähig; Arbeitslos; Haushaltsführend)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "work"
      }
    }]
  },
  {
    "code" : "work-ability",
    "display" : "Work ability (Score)",
    "designation" : [{
      "language" : "de",
      "value" : "Arbeitsfähigkeit (Score)"
    }],
    "property" : [{
      "code" : "category",
      "valueCoding" : {
        "system" : "https://fhir.hl7.at/prenudge/appdata/r4/CodeSystem/prenudge-hp-category",
        "code" : "work"
      }
    }]
  }]
}

```
