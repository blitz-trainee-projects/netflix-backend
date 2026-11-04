<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 4 – Genres, filteren en pagineren

*Uitbreiding*

**Leerdoel:** je werkt met many-to-many-relaties en je maakt grote lijsten bruikbaar met query parameters.

**Eindresultaat:** films en series hebben genres, en je kunt zoeken, filteren, sorteren en pagineren.

**Branch:** `laag-4-genres`

**Bronnen:** [Peewee: Relationships](https://docs.peewee-orm.com/en/latest/peewee/relationships.html), [Peewee: Querying](https://docs.peewee-orm.com/en/latest/peewee/querying.html), [FastAPI: Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/)

---

## 4.1 Genres en koppeltabellen

### Opdracht

Een film heeft meerdere genres en een genre hoort bij meerdere films. Zo'n relatie past niet in één foreign key. Daarom gebruik je een **koppeltabel**.

1. Maak `Genre`, `MovieGenre` en `SeriesGenre` volgens [§3.4 van het MVP](../netflix-mvp.md#34-genres-laag-4).
2. Bouw de CRUD voor genres, met de endpoints uit [§4.4](../netflix-mvp.md#44-genres-filteren-en-pagineren-laag-4). Hergebruik `BaseRepository`.
3. Regel [R3](../netflix-mvp.md#5-regels): een genrenaam is uniek.

### Klaar als

- [ ] De drie tabellen staan in DBeaver.
- [ ] De CRUD voor genres werkt, inclusief de 409 bij een dubbele naam.
- [ ] Je kunt uitleggen waarom een many-to-many-relatie een koppeltabel nodig heeft.

---

## 4.2 Koppelen en loskoppelen

### Opdracht

Bouw de vier koppel-endpoints uit [§4.4](../netflix-mvp.md#44-genres-filteren-en-pagineren-laag-4). Denk na over de gevallen:

- De film of het genre bestaat niet: 404.
- Het genre is al gekoppeld: dat is geen fout (regel [R5](../netflix-mvp.md#5-regels)).
- Een genre dat nog in gebruik is, kun je niet verwijderen (regel [R4](../netflix-mvp.md#5-regels)).

Voeg de genres toe aan `MovieResponse`, zodat je ze ziet bij een film. Doe hetzelfde voor series.

`MovieService` heeft nu ook genres nodig. Geef een tweede repository mee via de constructor.

### Klaar als

- [ ] Je kunt genres koppelen en loskoppelen bij films en series.
- [ ] Dezelfde koppeling twee keer aanmaken geeft geen fout en geen dubbele rij.
- [ ] Een film toont zijn genres.
- [ ] Je kunt uitleggen waarom hier PUT logischer is dan POST.

---

## 4.3 Zoeken en filteren

### Opdracht

Voeg `search`, `genre` en `year` toe aan `GET /movies` en `GET /series`, zoals beschreven in [§4.4](../netflix-mvp.md#44-genres-filteren-en-pagineren-laag-4).

De parameters zijn optioneel. Bouw je query daarom stap voor stap op in de repository: begin met een `select()` en voeg alleen een `where` toe voor wat is meegegeven.

Voeg voor deze laag eerst minstens tien films met verschillende genres en jaren toe, zodat je echt iets kunt testen.

### Klaar als

- [ ] `?search=dark` vindt ook “The Dark Knight”.
- [ ] `?genre=Drama&year=2020` combineert de filters.
- [ ] Zonder parameters krijg je gewoon alle films.
- [ ] De filterlogica staat in de repository.

---

## 4.4 Sorteren en pagineren

### Opdracht

Voeg `sort`, `page` en `page_size` toe en geef het antwoord terug in de vorm uit [§4.4](../netflix-mvp.md#44-genres-filteren-en-pagineren-laag-4).

- Maak één generiek schema voor een pagina, dat werkt voor zowel films als series.
- Gebruik `paginate()` van Peewee. `total` is het aantal resultaten **met** de filters, maar **zonder** de paginering.
- Laat FastAPI `page` en `page_size` valideren met `Query`.

> **Veiligheid.** Geef de waarde van `sort` nooit rechtstreeks door aan je query. Hou een vaste lijst bij van wat is toegestaan, en geef bij iets anders een 400 terug. Bedenk waarom.

### Klaar als

- [ ] `?sort=-release_year&page=2&page_size=5` geeft de juiste vijf films.
- [ ] `total` klopt, ook als je filtert.
- [ ] `?page=0` en `?page_size=1000` geven een 422.
- [ ] `?sort=wachtwoord` geeft een 400.

---

## 4.5 Postman

### Opdracht

Maak in je collectie de map `Genres`. Voeg aan de map `Movies` requests toe met filters, en gebruik daarvoor het tabblad **Params**. Schrijf een test die controleert dat er niet meer resultaten terugkomen dan `page_size`.

### Klaar als

- [ ] Alle koppelingen en filters staan in Postman.
- [ ] Alle tests zijn groen.

---

## Oplevering laag 4

- **Pull request** met genres, filters en paginering.
- **Tekening** van de koppeltabellen.
- **Demo:** koppel een genre aan een film en filter daarop. Blader daarna door de resultaten.
- **Vragen die je in de demo kunt verwachten:**
  - “Waarom is er geen kolom `genre_id` in `Movie`?”
  - “Wat is het verschil tussen een path parameter en een query parameter?”
  - “Waarom pagineer je in de database, en niet in Python?”
  - “Wat kan er misgaan als iemand zelf de sorteerkolom mag bepalen?”

---

[← Laag 3 – Series](laag-3-series.md) · [Laag 5 – Gebruikers en profielen →](laag-5-gebruikers-en-profielen.md)
