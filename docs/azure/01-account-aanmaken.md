<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Azure – account aanmaken

*Hoort bij [laag 0](../opdrachten/laag-0-werkplek.md#02-azure-account-en-database) · ± 20 minuten*

Je maakt zelf een **gratis Azure-account** aan. Daarmee krijg je:

| Wat | Hoeveel | Hoe lang |
|---|---|---|
| Starttegoed | **$200** (in euro's omgerekend) voor bijna alle Azure-diensten | **30 dagen**, daarna vervalt het ongebruikte deel |
| Populaire diensten gratis | Onder andere PostgreSQL B1ms (750 uur per maand, 32 GB opslag, 32 GB backup) | **12 maanden** |

> **Belangrijk om te weten**
> - Je hebt een **creditcard of debitcard** nodig (geen prepaid- of virtuele kaart) en een **telefoonnummer** voor verificatie.
> - Er wordt mogelijk tijdelijk een klein bedrag (ca. $1) gereserveerd ter controle. Dat wordt teruggedraaid.
> - Tijdens de proefperiode heeft je account een **bestedingslimiet**: is het tegoed op, dan worden je resources uitgezet in plaats van dat je kaart wordt belast.
> - **Na 30 dagen** (of als het tegoed op is) moet je overstappen naar **pay-as-you-go** om door te gaan. Pas dan kunnen er echte kosten komen, alleen voor wat boven de gratis limieten uitkomt. Doe je dat niet, dan wordt je account uitgeschakeld.
> - De 12 maanden gratis diensten gelden alleen als je **nooit eerder** een Azure-account of gratis periode hebt gehad.

---

## Stap 1 – Aanmelden

1. Ga naar [azure.microsoft.com/free](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account) en kies **Try Azure for free** (of *Start free*).
2. Log in met een **Microsoft-account** of een **GitHub-account**. Gebruik een persoonlijk account: dit account blijft van jou.
3. Vul je profiel in: land (**Netherlands**), naam, e-mailadres en telefoonnummer.
4. Verifieer je **telefoonnummer** met de sms- of belcode.
5. Vul je **kaartgegevens** in.
6. Accepteer de voorwaarden en kies **Sign up**.
7. Je komt uit in de [Azure portal](https://portal.azure.com). Bovenaan zie je een melding over je tegoed.

## Stap 2 – Controleer je subscription

1. Zoek in de zoekbalk bovenaan op **Subscriptions** en open die pagina.
2. Je ziet één subscription, vaak met de naam **Azure subscription 1**.
3. Klik erop. Onder **Overview** zie je je resterende tegoed en de einddatum van de proefperiode.

## Stap 3 – Maak de resource group aan

1. Zoek op **Resource groups** → **+ Create**.
2. Vul in:

| Veld | Waarde |
|---|---|
| Subscription | je subscription |
| Resource group | `rg-netflix` |
| Region | **(Europe) West Europe** |

3. **Review + create** → **Create**.

## Stap 4 – Budget-alert instellen

1. Open je resource group `rg-netflix` (of je subscription) en kies in het menu **Budgets** (onder *Cost Management*).
2. Kies **+ Add**.
3. Vul in:

| Veld | Waarde |
|---|---|
| Name | `budget-netflix` |
| Reset period | Monthly |
| Expiration date | ruim na het einde van het traject |
| Amount | **20** |

4. **Next** → bij *Alert conditions*:
   - Type **Actual**, **50%**
   - Type **Actual**, **100%**
   - Type **Forecasted**, **100%**
5. Vul bij *Alert recipients* je eigen e-mailadres in en kies **Create**.

> Zie je bij **Budgets** een melding dat Cost Management nog niet beschikbaar is? Bij een nieuwe subscription duurt dat soms tot 48 uur. Zet de alert er dan later alsnog in, maar vergeet het niet.

---

## Klaar als

- [ ] Je kunt inloggen op [portal.azure.com](https://portal.azure.com) en ziet je subscription met tegoed.
- [ ] De resource group `rg-netflix` staat in **West Europe**.
- [ ] Er staat een budget van €20 met e-mailalerts, of je hebt genoteerd dat je dit na 48 uur nog moet doen.

---

[← De basis](00-azure-basis.md) · [PostgreSQL-database →](02-postgresql.md)
