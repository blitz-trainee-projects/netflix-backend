<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 2 – Films

*Basis*

**Leerdoel:** je bouwt zelf een complete CRUD door alle lagen, met validatie en de juiste foutafhandeling.

**Eindresultaat:** je kunt via Postman films aanmaken, opvragen, wijzigen en verwijderen. Alle gegevens staan in Azure. Na deze laag heb je een complete backend.

**Branch:** `laag-2-films`

**Bronnen:** [Peewee-quickstart](https://docs.peewee-orm.com/en/latest/peewee/quickstart.html), [FastAPI: Request Body](https://fastapi.tiangolo.com/tutorial/body/), [FastAPI: Response Status Code](https://fastapi.tiangolo.com/tutorial/response-status-code/), [FastAPI: Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/)

---

## 2.1 Model en tabel

### Opdracht

Maak het Peewee-model `Movie` volgens [§3.2 van het MVP](../netflix-mvp.md#32-films-laag-2). Laat het erven van `DatabaseModel`, net als `SubscriptionPlan`. Voeg het toe aan de lijst `TABLES` in `main.py`, zodat de tabel bij het starten wordt aangemaakt.

> **Let op.** `create_tables` maakt alleen tabellen aan die nog niet bestaan. Wijzig je later een veld van een bestaande tabel, dan gebeurt er niets. Verwijder de tabel in dat geval in DBeaver, dan maakt de app hem opnieuw aan. Je testgegevens zijn dan wel weg.

### Klaar als

- [ ] De tabel `movie` staat in DBeaver, met de juiste kolommen.
- [ ] Je kunt uitleggen hoe een veld in je model een kolom in de tabel wordt.

---

## 2.2 Repository

### Opdracht

Maak `MovieRepository` met deze methodes: `list_all`, `get_by_id`, `create`, `update` en `delete`.

Houd het simpel: de repository voert alleen queries uit en controleert niets.

### Klaar als

- [ ] Elke methode doet één query.
- [ ] `list_all` geeft een lijst terug, geen losse query. Je weet waarom.

---

## 2.3 Schema's en validatie

### Opdracht

Maak in `app/schemas/` drie schema's:

| Schema | Waarvoor |
|---|---|
| `MovieCreate` | De body van `POST /movies` |
| `MovieUpdate` | De body van `PUT /movies/{id}` |
| `MovieResponse` | Wat de API teruggeeft |

Leg de regels uit [§3.2](../netflix-mvp.md#32-films-laag-2) vast in `MovieCreate` en `MovieUpdate`, met `Field` en een validator. Kijk goed of je de velden van `MovieCreate` en `MovieUpdate` dubbel moet schrijven, of dat overerving hier helpt.

### Klaar als

- [ ] Alle regels uit §3.2 staan in je schema's.
- [ ] Je kunt uitleggen waarom `MovieCreate` geen `id` heeft en `MovieResponse` wel.

---

## 2.4 Service

### Opdracht

Maak `MovieService`. Elke methode gebruikt `with db:` en geeft een `MovieResponse` terug, geen model.

Bestaat een film niet bij ophalen, wijzigen of verwijderen? Gooi dan een `NotFoundError`.

### Klaar als

- [ ] De service bevat geen statuscodes en geen `HTTPException`.
- [ ] De service bevat geen queries.
- [ ] De service krijgt de repository via de constructor binnen.

---

## 2.5 Controller

### Opdracht

Maak `MovieController` met de vijf endpoints uit [§4.2 van het MVP](../netflix-mvp.md#42-films-laag-2), met de juiste statuscodes. Maak in `main.py` de objecten aan en koppel de router.

### Klaar als

- [ ] Alle vijf de endpoints werken en geven de juiste statuscode.
- [ ] Elke methode in de controller is één of twee regels.
- [ ] Je gebruikt `def` en geen `async def`.

---

## 2.6 Testen in Postman

### Opdracht

Werk [stap 6 tot en met 8 van de Postman-handleiding](../postman/00-postman-uitleg.md#stap-6--een-post-request-naar-je-eigen-api) af. Maak een map `Movies` in je collectie, met voor elk endpoint een request. Voeg ook requests toe die **expres fout** gaan:

| Test | Verwachte status |
|---|---|
| Film ophalen die niet bestaat | 404 |
| Film wijzigen die niet bestaat | 404 |
| Film verwijderen die niet bestaat | 404 |
| Film zonder titel | 422 |
| Film met `release_year` 1500 | 422 |
| Film met `minimum_age` 7 | 422 |
| Film met `duration_minutes` 0 | 422 |

### Klaar als

- [ ] De map `Movies` bevat alle succes- en foutgevallen, elk met een test op de statuscode.
- [ ] Na `POST /movies` wordt het `id` automatisch bewaard en gebruikt in de volgende requests.
- [ ] Alle tests zijn groen.

---

## 2.7 Maak het stuk

### Opdracht

Doe dit één voor één en herstel het daarna.

1. Haal `with db:` weg uit één methode van de service. Werkt het nog? Lees wat er volgens [de regels](../csr-en-oop.md#regels-voor-peewee-met-fastapi) nu misgaat.
2. Verander één controllermethode in `async def`. Waarom merk je dit nu nog niet, en waarom is het toch fout?
3. Geef vanuit de service een model terug in plaats van een schema. Wat zou er misgaan zodra het model relaties heeft?

### Klaar als

- [ ] Je kunt per punt uitleggen waarom het tegen de afspraken ingaat.

---

## Oplevering laag 2

- **Pull request** met de volledige CRUD voor films.
- **Demo:** maak in Postman een film aan, wijzig die, toon hem in DBeaver, en verwijder hem. Laat daarna twee foutgevallen zien.
- **Vragen die je in de demo kunt verwachten:**
  - “Loop met me mee door `POST /movies`, van Postman tot database.”
  - “Waarom geeft een lege titel een 422 en een onbekend id een 404?”
  - “Waarom staat de check op het bestaan van een film in de service, en niet in de repository?”
  - “Wat is het verschil tussen PUT en POST?”
  - “Wat is er gemeenschappelijk aan `PlanRepository` en `MovieRepository`?”

Dit is de laatste **basislaag**. Hierna heb je een complete backend. Bespreek met je trainer of je verdergaat.

---

[← Laag 1 – Postman en het skelet](laag-1-postman-en-skelet.md) · [Laag 3 – Series →](laag-3-series.md)
