<img src="assets/blitz-logo.png" alt="Blitz" width="160">

# Netflix-backend – MVP

Dit document beschrijft wat de applicatie moet kunnen: de gegevens, de endpoints en de regels. Het is de functionele bron voor alle lagen. Klopt iets in je code niet met dit document, dan klopt je code niet. Wil je ervan afwijken, overleg dat dan met je trainer.

## 1. Doel

Een REST API voor een videodienst. Beheerders vullen de catalogus met films en series. Gebruikers hebben een account met een abonnement en meerdere profielen. Elk profiel heeft een eigen watchlist en kijkgeschiedenis.

## 2. Wat er niet in zit

- Geen frontend.
- Geen video's: je slaat alleen de gegevens over films en series op.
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

**`Movie`**

| Veld | Type | Regels |
|---|---|---|
| `title` | tekst | Verplicht, 1 tot 200 tekens |
| `description` | tekst | Optioneel |
| `release_year` | geheel getal | Verplicht, 1888 of later, en niet verder dan volgend jaar |
| `duration_minutes` | geheel getal | Verplicht, groter dan 0 |
| `minimum_age` | geheel getal | Verplicht, een van: 0, 6, 9, 12, 14, 16, 18 |

### 3.3 Series (laag 3)

**`Series`**: `title`, `description`, `release_year` en `minimum_age`, met dezelfde regels als bij `Movie`.

**`Season`**

| Veld | Type | Regels |
|---|---|---|
| `series` | foreign key | Verplicht. Weg als de serie wordt verwijderd. |
| `season_number` | geheel getal | Verplicht, groter dan 0, uniek binnen de serie |

**`Episode`**

| Veld | Type | Regels |
|---|---|---|
| `season` | foreign key | Verplicht. Weg als het seizoen wordt verwijderd. |
| `episode_number` | geheel getal | Verplicht, groter dan 0, uniek binnen het seizoen |
| `title` | tekst | Verplicht, 1 tot 200 tekens |
| `duration_minutes` | geheel getal | Verplicht, groter dan 0 |

### 3.4 Genres (laag 4)

**`Genre`**: `name`, verplicht en uniek, 1 tot 50 tekens.

**`MovieGenre`**: koppeltabel met `movie` en `genre`. De combinatie is uniek.

**`SeriesGenre`**: koppeltabel met `series` en `genre`. De combinatie is uniek.

### 3.5 Gebruikers en profielen (laag 5)

**`Account`**

| Veld | Type | Regels |
|---|---|---|
| `email` | tekst | Verplicht, geldig e-mailadres, uniek |
| `plan` | foreign key | Verplicht, naar `SubscriptionPlan` |
| `created_at` | datum en tijd | Wordt automatisch gevuld |

**`Profile`**

| Veld | Type | Regels |
|---|---|---|
| `account` | foreign key | Verplicht. Weg als het account wordt verwijderd. |
| `name` | tekst | Verplicht, 1 tot 50 tekens, uniek binnen het account |
| `is_kids` | ja/nee | Standaard nee |

### 3.6 Watchlist en kijkgeschiedenis (laag 6)

**`WatchlistItem`**

| Veld | Type | Regels |
|---|---|---|
| `profile` | foreign key | Verplicht. Weg als het profiel wordt verwijderd. |
| `movie` | foreign key | Optioneel. Weg als de film wordt verwijderd. |
| `series` | foreign key | Optioneel. Weg als de serie wordt verwijderd. |
| `added_at` | datum en tijd | Wordt automatisch gevuld |

Precies één van `movie` en `series` is gevuld.

**`WatchProgress`**

| Veld | Type | Regels |
|---|---|---|
| `profile` | foreign key | Verplicht. Weg als het profiel wordt verwijderd. |
| `movie` | foreign key | Optioneel. Weg als de film wordt verwijderd. |
| `episode` | foreign key | Optioneel. Weg als de aflevering wordt verwijderd. |
| `progress_seconds` | geheel getal | Verplicht, 0 of hoger |
| `finished` | ja/nee | Wordt door de service bepaald |
| `updated_at` | datum en tijd | Wordt automatisch bijgewerkt |

Precies één van `movie` en `episode` is gevuld.

## 4. Endpoints

### 4.1 Abonnementen (staat al in het skelet)

| Methode | URL | Wat het doet | Succes |
|---|---|---|---|
| GET | `/plans` | Alle abonnementen | 200 |
| GET | `/plans/{id}` | Eén abonnement | 200 |
| GET | `/plans/cheapest` | Het goedkoopste abonnement. Dit bouw je zelf in [laag 1](opdrachten/laag-1-postman-en-skelet.md#14-je-eerste-endpoint). | 200 |

### 4.2 Films (laag 2)

| Methode | URL | Wat het doet | Succes |
|---|---|---|---|
| GET | `/movies` | Alle films | 200 |
| GET | `/movies/{id}` | Eén film | 200 |
| POST | `/movies` | Film aanmaken | 201 |
| PUT | `/movies/{id}` | Film volledig wijzigen | 200 |
| DELETE | `/movies/{id}` | Film verwijderen | 204 |

### 4.3 Series (laag 3)

| Methode | URL | Wat het doet | Succes |
|---|---|---|---|
| GET | `/series` | Alle series, zonder seizoenen | 200 |
| GET | `/series/{id}` | Eén serie, met seizoenen en afleveringen | 200 |
| POST | `/series` | Serie aanmaken | 201 |
| PUT | `/series/{id}` | Serie wijzigen | 200 |
| DELETE | `/series/{id}` | Serie met seizoenen en afleveringen verwijderen | 204 |
| POST | `/series/{id}/seasons` | Seizoen toevoegen | 201 |
| DELETE | `/seasons/{id}` | Seizoen met afleveringen verwijderen | 204 |
| POST | `/seasons/{id}/episodes` | Aflevering toevoegen | 201 |
| PUT | `/episodes/{id}` | Aflevering wijzigen | 200 |
| DELETE | `/episodes/{id}` | Aflevering verwijderen | 204 |

### 4.4 Genres, filteren en pagineren (laag 4)

| Methode | URL | Wat het doet | Succes |
|---|---|---|---|
| GET | `/genres` | Alle genres | 200 |
| POST | `/genres` | Genre aanmaken | 201 |
| PUT | `/genres/{id}` | Genre wijzigen | 200 |
| DELETE | `/genres/{id}` | Genre verwijderen | 204 |
| PUT | `/movies/{id}/genres/{genre_id}` | Genre aan film koppelen | 204 |
| DELETE | `/movies/{id}/genres/{genre_id}` | Genre van film loskoppelen | 204 |
| PUT | `/series/{id}/genres/{genre_id}` | Genre aan serie koppelen | 204 |
| DELETE | `/series/{id}/genres/{genre_id}` | Genre van serie loskoppelen | 204 |

`GET /movies` en `GET /series` krijgen in deze laag deze query parameters:

| Parameter | Betekenis | Standaard |
|---|---|---|
| `search` | Titel bevat deze tekst, hoofdletters maken niet uit | Geen |
| `genre` | Alleen dit genre, op naam | Geen |
| `year` | Alleen dit `release_year` | Geen |
| `sort` | `title`, `-title`, `release_year` of `-release_year`. Een `-` betekent aflopend. | `title` |
| `page` | Paginanummer, 1 of hoger | 1 |
| `page_size` | Aantal per pagina, 1 tot en met 100 | 20 |

Het antwoord verandert daarmee in:

```json
{
  "items": [],
  "total": 0,
  "page": 1,
  "page_size": 20
}
```

### 4.5 Gebruikers en profielen (laag 5)

| Methode | URL | Wat het doet | Succes |
|---|---|---|---|
| POST | `/accounts` | Account met eerste profiel aanmaken | 201 |
| GET | `/accounts/{id}` | Eén account, met abonnement en profielen | 200 |
| PUT | `/accounts/{id}/plan` | Ander abonnement kiezen | 200 |
| DELETE | `/accounts/{id}` | Account met profielen verwijderen | 204 |
| POST | `/accounts/{id}/profiles` | Profiel toevoegen | 201 |
| PUT | `/profiles/{id}` | Profiel wijzigen | 200 |
| DELETE | `/profiles/{id}` | Profiel verwijderen | 204 |

### 4.6 Watchlist en kijkgeschiedenis (laag 6)

| Methode | URL | Wat het doet | Succes |
|---|---|---|---|
| GET | `/profiles/{id}/watchlist` | Watchlist, nieuwste eerst | 200 |
| POST | `/profiles/{id}/watchlist` | Film of serie toevoegen | 201 |
| DELETE | `/profiles/{id}/watchlist/{item_id}` | Van de watchlist halen | 204 |
| GET | `/profiles/{id}/history` | Kijkgeschiedenis, laatst bekeken eerst | 200 |
| POST | `/profiles/{id}/history` | Kijkvoortgang opslaan | 200 |
| GET | `/profiles/{id}/continue-watching` | Alles wat begonnen en niet afgekeken is | 200 |

## 5. Regels

Regels horen in de **service**. De nummers gebruik je in je pull requests en je demo.

| # | Regel | Laag | Status bij overtreding |
|---|---|---|---|
| R1 | Een seizoensnummer is uniek binnen een serie. | 3 | 409 |
| R2 | Een afleveringsnummer is uniek binnen een seizoen. | 3 | 409 |
| R3 | Een genrenaam is uniek. | 4 | 409 |
| R4 | Een genre dat nog aan een film of serie hangt, kun je niet verwijderen. | 4 | 409 |
| R5 | Een genre dat al gekoppeld is, opnieuw koppelen is geen fout: het resultaat blijft hetzelfde. | 4 | Geen fout (204) |
| R6 | Een e-mailadres is uniek. | 5 | 409 |
| R7 | Een nieuw account krijgt meteen één profiel. Lukt dat niet, dan wordt ook het account niet aangemaakt. | 5 | Alles of niets |
| R8 | Een account heeft niet meer profielen dan `max_profiles` van zijn abonnement. | 5 | 409 |
| R9 | Een abonnement met minder profielen dan het account nu heeft, kun je niet kiezen. | 5 | 409 |
| R10 | Een profielnaam is uniek binnen het account. | 5 | 409 |
| R11 | Het laatste profiel van een account kun je niet verwijderen. | 5 | 409 |
| R12 | Bij de watchlist en de kijkvoortgang geef je precies één soort content mee. | 6 | 400 |
| R13 | Dezelfde film of serie staat maar één keer op de watchlist van een profiel. | 6 | 409 |
| R14 | Een kinderprofiel (`is_kids`) kan alleen content met `minimum_age` 12 of lager toevoegen of bekijken. | 6 | 403 |
| R15 | `progress_seconds` is niet groter dan de duur van de film of aflevering. | 6 | 400 |
| R16 | Vanaf 90% van de duur staat `finished` op ja. | 6 | Geen fout |
| R17 | Is een film afgekeken, dan verdwijnt die in dezelfde transactie van de watchlist. | 6 | Alles of niets |
| R18 | Kijkvoortgang opslaan voor iets wat al een voortgang heeft, werkt de bestaande rij bij. | 6 | Geen fout |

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
| 400 | Bad Request | De invoer is geldig van vorm, maar kan inhoudelijk niet |
| 403 | Forbidden | Dit mag dit profiel niet |
| 404 | Not Found | Het gevraagde bestaat niet |
| 409 | Conflict | Het botst met wat er al is |
| 422 | Unprocessable Content | De invoer klopt niet met het schema. Dit regelt FastAPI zelf. |
| 500 | Internal Server Error | Er is iets misgegaan in je code. Dit mag bij normaal gebruik niet voorkomen. |
