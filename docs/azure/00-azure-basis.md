<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Azure – de basis

Deze handleidingen helpen je bij alles wat je in Azure doet tijdens het traject. Lees deze pagina eerst: de andere pagina's gaan ervan uit dat je deze begrippen kent.

| Handleiding | Gebruik je bij |
|---|---|
| [00 – De basis](00-azure-basis.md) (deze pagina) | Altijd: begrippen, kosten en opruimen |
| [01 – Account aanmaken](01-account-aanmaken.md) | Laag 0 |
| [02 – PostgreSQL-database](02-postgresql.md) | Laag 0 |

> **Gecontroleerd op 3 november 2026** aan de hand van de officiële documentatie van Microsoft en de Azure-prijzen-API. Azure verandert regelmatig. Wijkt een scherm of prijs af van wat hier staat, dan heeft de portal gelijk. Meld het dan, zodat we de handleiding kunnen bijwerken.

---

## Begrippen

```
Microsoft-account (jij)
└── Subscription          ← de "rekening": hier komen de kosten op
    └── Resource group    ← een map waarin je resources bij elkaar zet
        └── PostgreSQL-server
            └── Database: netflix
```

| Begrip | Wat is het? | In dit traject |
|---|---|---|
| **Subscription** | Het abonnement waarop alle kosten binnenkomen. Je krijgt er één bij je gratis account. | `Azure subscription 1` (standaardnaam) |
| **Resource group** | Een map voor resources die bij elkaar horen. Verwijder je de groep, dan verdwijnt alles erin. | `rg-netflix` |
| **Resource** | Eén ding dat je aanmaakt, zoals een database. | PostgreSQL-server |
| **Regio** | Het datacenter waar je resource fysiek draait. | **West Europe** (Nederland) |
| **Portal** | De website waarin je alles beheert. | [portal.azure.com](https://portal.azure.com) |

**Naamgeving.** De naam van de databaseserver moet wereldwijd uniek zijn, omdat die onderdeel van een internetadres wordt. Zet daarom je naam erin, bijvoorbeeld `netflix-db-<jouwnaam>`.

---

## Wat kost het?

Prijzen uit de Azure-prijzen-API voor **West Europe**, opgehaald op 3 november 2026, zonder btw.

| Resource | Keuze | Kosten |
|---|---|---|
| PostgreSQL Flexible Server | Burstable **B1ms**, 32 GB opslag | **12 maanden gratis** binnen de limieten: 750 uur per maand (genoeg om de hele maand te draaien), 32 GB opslag en 32 GB backup. Daarna ca. €0,018 per uur (± €13 per maand) plus opslag. |

---

## Opruimen

| Wat wil je? | Hoe |
|---|---|
| Alles weg | Resource group `rg-netflix` → **Delete resource group** → typ de naam ter bevestiging. |
| Database tijdelijk stil | PostgreSQL-server → **Stop**. Let op: een gestopte server **start na 7 dagen vanzelf weer op**. |

Ben je klaar met het traject? Bespreek dan met je trainer of je de resource group mag verwijderen.

---

## Veelvoorkomende valkuilen

- **“This location is restricted” bij het aanmaken van de database.** Nieuwe of gratis subscriptions mogen niet in elke regio elke dienst aanmaken. Probeer dan **North Europe** of **Sweden Central**.
- **Budget-alert pas na 48 uur beschikbaar.** Bij een nieuwe subscription kan het tot 48 uur duren voordat Cost Management (en dus budgetten) werkt. Zet hem later alsnog.
- **Een budget stopt niets.** Het stuurt alleen een e-mail. Opruimen blijft jouw taak.
- **Inactiviteit.** Bij een account dat langer dan 30 dagen niet gebruikt wordt, mag Microsoft resources verwijderen (na een waarschuwing). Log af en toe in.

---

## Bronnen

- [Azure free account – voorwaarden](https://azure.microsoft.com/en-us/offers/ms-azr-0044p/)
- [Gratis Azure-diensten](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account)
- [Budgetten maken](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
- [Azure Pricing Calculator](https://azure.microsoft.com/en-us/pricing/calculator/)

---

[Account aanmaken →](01-account-aanmaken.md)
