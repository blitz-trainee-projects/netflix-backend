<img src="assets/blitz-logo.png" alt="Blitz" width="160">

# Netflix-backend – MVP

Dit document beschrijft wat de applicatie moet kunnen: de gegevens, de endpoints en de regels. Het is de functionele bron voor alle lagen. Klopt iets in je code niet met dit document, dan klopt je code niet. Wil je ervan afwijken, overleg dat dan met je trainer.

## 1. Doel

Een REST API voor een videodienst. De API kent de abonnementen van de dienst, en beheerders vullen de catalogus met films.

## 2. Wat er niet in zit

- Geen frontend.
- Geen video's: je slaat alleen de gegevens over films op.
- Geen series, genres, gebruikers, profielen of watchlists.
- Geen inloggen, wachtwoorden of rollen.
- Geen betalingen.
- Geen aanbevelingen.

## 3. Datamodel

Velden `id` (primary key) staan er niet steeds bij: elke tabel heeft er een. Code, tabellen en URL's zijn in het Engels.

### 3.1 Abonnementen (staat al in het skelet)

**`SubscriptionPlan`**

| Veld | Type | Regels |
|---|---|---|
| `name` | tekst | Verplicht, uniek |
| `monthly_price` | decimaal | Verplicht, 0 of hoger |
| `max_profiles` | geheel getal | Verplicht, 1 of hoger |

Het skelet vult deze tabel bij het starten met drie abonnementen: Basis, Standaard en Premium.

### 3.2 Films (laag 2)

**`DomainMovie`**

| Veld | Type | Regels |
|---|---|---|
| `title` | tekst | Verplicht, 1 tot 200 tekens |
| `description` | tekst | Optioneel |
| `release_year` | geheel getal | Verplicht, 1888 of later, en niet verder dan volgend jaar |
| `duration_minutes` | geheel getal | Verplicht, groter dan 0 |
| `minimum_age` | geheel getal | Verplicht, een van: 0, 6, 9, 12, 14, 16, 18 |

## 4. Endpoints

### 4.1 Abonnementen (staat al in het skelet)

| Methode | URL | Wat het doet | Succes |
|---|---|---|---|
| GET | `/plans` | Alle abonnementen | 200 |
| GET | `/plans/{id}` | Eén abonnement | 200 |
| GET | `/plans/cheapest` | Het goedkoopste abonnement. Dit bouw je zelf in opdracht 1.4 van [laag 1](opdrachten/laag-1-postman-en-skelet.md). | 200 |

### 4.2 Films (laag 2)

| Methode | URL | Wat het doet | Succes |
|---|---|---|---|
| GET | `/movies` | Alle films | 200 |
| GET | `/movies/{id}` | Eén film | 200 |
| POST | `/movies` | Film aanmaken | 201 |
| PUT | `/movies/{id}` | Film volledig wijzigen | 200 |
| DELETE | `/movies/{id}` | Film verwijderen | 204 |

## 5. Regels

Tot en met laag 2 staan de regels van een film in de Pydantic-schema's. Vanaf [laag 3](opdrachten/laag-3-hexagonal.md) staan ze in de entity `DomainMovie`, in de kern van de app. Pydantic controleert dan alleen nog de vorm: welke velden er zijn, welk type ze hebben en hoe lang de titel is.

Een overtreden regel geeft in beide gevallen een 422, zodat je Postman-tests niet hoeven te veranderen.

## 6. Foutafhandeling

Elke fout geeft JSON terug met een duidelijke melding:

```json
{ "detail": "Film 42 bestaat niet" }
```

| Status | Betekenis | Wanneer |
|---|---|---|
| 200 | OK | Opgehaald of gewijzigd |
| 201 | Created | Aangemaakt |
| 204 | No Content | Gelukt, en er komt geen inhoud terug |
| 404 | Not Found | Het gevraagde bestaat niet |
| 422 | Unprocessable Content | De invoer klopt niet met het schema, of overtreedt een regel van de film. Een schemafout regelt FastAPI zelf. Een `BusinessRuleError` uit de kern vertaal je in `main.py`. |
| 500 | Internal Server Error | Er is iets misgegaan in je code. Dit mag bij normaal gebruik niet voorkomen. |
