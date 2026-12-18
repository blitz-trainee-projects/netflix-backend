<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 5 – Data en events

*Uitbreiding*

**Leerdoel:** je meet wanneer een index helpt en wat hij kost. En je laat je backend een gebeurtenis doorgeven aan een ander programma zonder erop te wachten. Een film en het bericht dat hij er is, gaan in één transactie. Je filmadviseur haalt dat bericht later op.

**Eindresultaat:** je voegt met Postman een film toe, en binnen een paar seconden raadt je filmadviseur hem aan. Ook als de adviseur uit stond toen je de film toevoegde. Je hoeft `data/embeddings.json` nooit meer met de hand weg te gooien.

**Branches:** `laag-5-data-en-events` in netflix-backend, en `stap-11-worker` in netflix-ai.

**Vorm:** je doet deze laag **zelfstandig**, met Claude Code, net als laag 4. 5.1 doe je zelf. Vanaf 5.2 mag de agent de code schrijven.

**Voor je begint:** deze laag bouwt voort op laag 4 en op deel 1 van de opdracht *Data en communicatie*. In dat deel heb je je systeem getekend, en per plek opgeschreven wat synchroon is en wat asynchroon. Heb je dat nog niet gedaan, doe het dan eerst. Is laag 4 nog niet af? Vraag Rens dan of je toch mag beginnen.

Twee zinnen om de hele laag bij de hand te houden:

- **Synchroon:** wie aanroept, wacht, en weet meteen of het gelukt is. Zo werkt `POST /movies` nu.
- **Asynchroon:** wie aanroept, krijgt "genoteerd" en gaat door. Het werk gebeurt later, ergens anders. Daardoor is er een tijdje waarin de film wel bestaat, maar je adviseur hem nog niet kent.

---

## Werken met Claude Code

Net als in laag 4: **Claude Code mag de code schrijven.** Jij stuurt de agent, reviewt elke wijziging en kunt elke regel uitleggen.

1. Maak de branch `laag-5-data-en-events`.
2. Vul je `CLAUDE.md` uit laag 4 aan. Na elke stap moeten `lint-imports` en je Postman-collectie groen zijn, en de agent commit na elke stap. Zet erin dat het event in **dezelfde** `with self._uow` komt als de film. Laat de agent dat niet zelf bedenken.
3. Start in **plan mode**. Lees het plan, pas het aan en keur het pas daarna goed.
4. Lees na elke stap de diff. Snap je een regel niet, vraag het dan aan de agent voordat je verdergaat.
5. Bij 5.5 voorspel je eerst zelf wat er gebeurt. Pas daarna laat je de agent iets stukmaken.

---

## 5.1 Indexen meten

Deze stap doe je **zelf**, in DBeaver, zonder agent. Je leert een queryplan lezen, en dat kan een agent niet voor je doen.

### Opdracht

1. Kijk en lees:
   - [Hussein Nasser – Database Indexing Explained (with PostgreSQL)](https://www.youtube.com/watch?v=-qNSXK7s7_w) (video, 18 min).
   - [Use The Index, Luke – Anatomy of an SQL Index](https://use-the-index-luke.com/sql/anatomy) en [Slow Indexes](https://use-the-index-luke.com/sql/anatomy/slow-indexes) (15 min).
   - Houd [Use The Index, Luke – EXPLAIN in PostgreSQL](https://use-the-index-luke.com/sql/explain-plan/postgresql/getting-an-execution-plan) open als naslag.
2. **Welke indexen heb je al?** Draai in DBeaver:

   ```sql
   SELECT tablename, indexname, indexdef
   FROM pg_indexes
   WHERE schemaname = 'public'
   ORDER BY tablename;
   ```

   Je hebt nooit `CREATE INDEX` getypt, en toch staan er indexen. Waar komen ze vandaan? Kijk naar je Peewee-modellen.
3. **Je eigen filmtabel.** Kijk in DBeaver hoe je filmtabel heet. Draai `EXPLAIN ANALYZE` op een query die op `title` zoekt, en op een query die op `id` zoekt. Staat er `Seq Scan` of `Index Scan`? En waarom kiest Postgres dat, terwijl er voor `id` een index is?
4. **Een oefentabel met 500.000 films.** Maak een tabel die alleen voor deze proef bestaat:

   ```sql
   CREATE TABLE film_proef AS
   SELECT g AS id,
          'Film ' || g AS title,
          1950 + (g % 76) AS release_year,
          60 + (g % 120) AS duration_minutes,
          (ARRAY[0, 6, 9, 12, 14, 16, 18])[1 + g % 7] AS minimum_age
   FROM generate_series(1, 500000) AS g;

   ANALYZE film_proef;
   ```

   Draai daarna deze proeven. Schrijf bij elke proef op wat je verwacht, en daarna wat je ziet:

   | Proef | Wat je draait |
   |---|---|
   | a | `EXPLAIN ANALYZE SELECT * FROM film_proef WHERE title = 'Film 424242';` |
   | b | `CREATE INDEX film_proef_title_idx ON film_proef (title);` en dan proef a opnieuw |
   | c | `CREATE INDEX film_proef_year_idx ON film_proef (release_year);` en dan `... WHERE release_year >= 1960;` |
   | d | Dezelfde index, maar dan `... WHERE release_year = 2014;` |
   | e | `... WHERE title LIKE '%4242%';` |
   | f | `SELECT pg_size_pretty(pg_relation_size('film_proef_title_idx'));` Hoe groot is de index, naast de tabel? |

5. **Wat kost een index?** Voeg 200.000 rijen toe aan `film_proef` (met indexen) en aan een kopie zonder indexen. Gebruik in DBeaver de tijd die onderaan bij het resultaat staat:

   ```sql
   CREATE TABLE film_zonder AS SELECT * FROM film_proef WITH NO DATA;

   INSERT INTO film_zonder
   SELECT g, 'Film ' || g, 1950 + (g % 76), 60 + (g % 120), 0
   FROM generate_series(1, 200000) AS g;

   INSERT INTO film_proef
   SELECT g, 'Film ' || g, 1950 + (g % 76), 60 + (g % 120), 0
   FROM generate_series(500001, 700000) AS g;
   ```

6. **Ruim op.** `DROP TABLE film_proef, film_zonder;` Je database in Azure is klein, en deze tabellen horen niet bij je app.
7. Kijk naar `filter_films()` in de adviseur van netflix-ai. Die filtert in Python over alle films. Is dat bij 37 films een probleem? Wanneer zou je die filters naar SQL verplaatsen, en welke index zou je dan maken?

### Klaar als

- [ ] Je kunt bij elke proef zeggen welk plan Postgres koos, en waarom.
- [ ] Je kunt drie situaties noemen waarin Postgres een index niet gebruikt.
- [ ] Je kunt uitleggen wat een index kost, met je eigen getallen.
- [ ] De oefentabellen zijn weg.

---

## 5.2 De outbox

### Opdracht

Je backend gaat bij elke nieuwe film een **event** opslaan: een rij die zegt "er is een film bijgekomen". Dat gebeurt in dezelfde transactie als de film zelf. Zo'n tabel met events heet een **outbox**.

Kijk en lees eerst:

- [microservices.io – Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) (5 min).
- [CodeOpinion – Reliably Save State & Publish Events (Outbox Pattern)](https://www.youtube.com/watch?v=u8fOnxAxKHk) (video, 9 min).
- [PostgreSQL – JSON Types](https://www.postgresql.org/docs/current/datatype-json.html). Lees alleen wat `jsonb` is en het stuk over indexen.

Laat de agent dan dit bouwen:

1. **Een port** `EventOutbox` in `app/shared/application/`, met twee methodes:
   - `add(event_type, payload)` bewaart een event.
   - `list_after(after_id, limit)` geeft de events na een bepaalde id terug, op volgorde.

   Voor de terugkeerwaarde komt er een `dataclass` `StoredEvent` met `id`, `event_type`, `payload` en `created_at`.
2. **Een adapter** met een Peewee-model voor de tabel `outbox_event`:
   - een oplopende `id` (`AutoField`)
   - `event_type`
   - `payload` als `BinaryJSONField` uit `playhouse.postgres_ext`. Dat wordt een `jsonb`-kolom.
   - `created_at`

   Zet de naam van de tabel vast, zoals je in laag 4 leerde.
3. **`MovieService`** krijgt de outbox als extra argument.
   - In `make_movie` schrijft de service binnen **dezelfde** `with self._uow` een event `movie_added`.
   - In `delete_movie` schrijft de service een event `movie_deleted`.
   - Koppel alles in `main.py`, en zet het nieuwe model bij `TABLES`.
4. **Kies wat er in de payload komt.** Een *dik* event zet de hele film erin. Een *dun* event alleen de `id`, zodat wie het event leest de film zelf ophaalt. Kies er een voor `movie_added`, en schrijf in je pull request waarom.
5. Voeg `playhouse` toe aan je contract "de kern kent geen frameworks". Draai `lint-imports`.
6. **Kijk in DBeaver welke indexen er op `outbox_event` staan.** Heb je die allemaal nodig? Zoek in de [Peewee-documentatie](https://docs.peewee-orm.com/en/latest/peewee/postgres.html#playhouse.postgres_ext.BinaryJSONField) wat `BinaryJSONField` standaard doet, en beslis of je dat wilt.

### Klaar als

- [ ] Na `POST /movies` staat er in DBeaver een rij in `outbox_event`, met de film of de id in `payload`.
- [ ] Na `DELETE /movies/{id}` staat er een `movie_deleted`.
- [ ] `lint-imports` is groen, en de kern kent `peewee` en `playhouse` nog steeds niet.
- [ ] Je weet welke indexen er op `outbox_event` staan, en waarom.

---

## 5.3 De feed

### Opdracht

Een ander programma moet de events kunnen ophalen. Laat de agent een endpoint maken:

```
GET /events?after=0&limit=50
```

Dat endpoint geeft de events met een `id` hoger dan `after` terug, op volgorde van `id`, met hoogstens 100 per keer. Laat de agent hiervoor een kleine service in `app/shared/application/` maken, met een controller in `app/shared/adapters/`. Zet twee requests in je Postman-collectie: één met `after=0`, en één met de id van je laatste event.

Lees [microservices.io – Polling publisher](https://microservices.io/patterns/data/polling-publisher.html) (3 min). Wie onthoudt hier welke events al verwerkt zijn: de backend of het programma dat ophaalt?

Beantwoord daarna:

1. Waarom kan je adviseur niet gewoon `GET /movies` blijven ophalen en zelf bijhouden welke films nieuw zijn? Kijk hoe de `id` van een film in je repository gemaakt wordt. En denk aan verwijderde films.
2. Draai `EXPLAIN ANALYZE` op de query achter je feed: `SELECT * FROM outbox_event WHERE id > 1 ORDER BY id LIMIT 50;`. Welke index zou die query bij een miljoen events gebruiken? Moet je er een maken?

### Klaar als

- [ ] `GET /events?after=0` geeft je events op volgorde.
- [ ] `GET /events?after=<laatste id>` geeft een lege lijst.
- [ ] Je kunt beide vragen beantwoorden.

---

## 5.4 De worker in netflix-ai

### Opdracht

Nu de andere kant. Werk in **netflix-ai**, op de branch `stap-11-worker`. Ook hier mag de agent de code schrijven.

Lees eerst [microservices.io – Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) (4 min). Lees daarna je eigen antwoord in `antwoorden/stap-04-rag.md`, bij vraag 2. Wat schreef je daar al over het checken of een film al in de embed-space staat?

Laat de agent dit bouwen:

1. **`get_events(after)`** in `netflix_api.py`, naast `get_movies()`. Met een timeout, net als de andere functies.
2. **Een script `scripts/embeddings_bijwerken.py`** dat blijft draaien tot je het stopt. Dat heet een **worker**. Elke paar seconden doet hij dit:
   - Hij leest zijn positie uit `data/events_positie.json`: de id van het laatste verwerkte event. Staat het bestand er niet, dan begint hij bij 0.
   - Hij haalt `GET /events?after=<positie>` op.
   - Bij `movie_added`: staat de film er nog niet in, dan maakt hij een embedding met Voyage en voegt de film toe aan `data/embeddings.json`.
   - Bij `movie_deleted`: hij haalt de film uit `embeddings.json`.
   - Na **elk** event schrijft hij **eerst** `embeddings.json` weg en **daarna** de nieuwe positie.
   - Hij print wat hij doet, zodat je het in PyCharm ziet gebeuren.
3. Laat `adviseur.py` verder zoals hij is. Leest hij `embeddings.json` bij elke vraag opnieuw in, of maar één keer? Wat betekent dat voor je API op poort 8001 terwijl de worker draait?
4. Start de backend, de adviseur-API en de worker, alle drie in PyCharm. Voeg met Postman een film toe en stel meteen daarna je adviseur een vraag over die film. **Meet** hoeveel seconden het duurt voordat de adviseur hem kent. Waar komt die tijd vandaan?

### Klaar als

- [ ] Een nieuwe film komt in het advies zonder dat je iets met de hand weggooit.
- [ ] Een verwijderde film verdwijnt uit het advies.
- [ ] Je hebt een gemeten getal: zoveel seconden tussen `201 Created` en het advies.
- [ ] Je kunt de regel aanwijzen die ervoor zorgt dat er nooit een film dubbel in `embeddings.json` komt.

---

## 5.5 Maak het stuk

### Opdracht

Doe dit één voor één en herstel het daarna. Schrijf **eerst** op wat je verwacht.

1. **De worker staat uit.** Stop de worker. Voeg drie films toe en vraag om advies. Start de worker weer. Wat gebeurt er met de drie films? Waar waren ze in de tussentijd?
2. **Crash binnen de transactie.** Zet in `make_movie` tijdelijk een `raise Exception("boem")` ná het event, maar nog binnen de `with self._uow`. Voeg een film toe. Wat staat er in DBeaver in je filmtabel en in `outbox_event`? Voeg daarna een gewone film toe en kijk naar de id's in `outbox_event`. Welk nummer ontbreekt, en waarom?
3. **Crash buiten de transactie.** Zet het event tijdelijk **na** de `with`-blok, met de `raise` ertussen. Herhaal proef 2. Wat staat er nu in de database? Waarom is dit precies het probleem dat de outbox oplost?
4. **Positie kwijt.** Zet `data/events_positie.json` terug op `{"after": 0}` en laat de worker draaien. Staat er nu een film dubbel in `embeddings.json`? Waarom niet?
5. **Denkvraag, niet bouwen.** In stap 5 voegde je een film toe met een prompt-injectie in de beschrijving. Met de worker komt elke nieuwe beschrijving vanzelf in je adviseur. Wie kijkt er nu nog naar wat erin komt? Welke verdediging uit stap 5 helpt nog?

### Klaar als

- [ ] Je kunt per punt uitleggen wat er gebeurde en waarom, en of je voorspelling klopte.
- [ ] Je code is hersteld, en `lint-imports` en Postman zijn groen.

---

## Bonus A – Een webhook: duwen in plaats van trekken

*Optioneel. Werk op aparte branches, `bonus-webhook` in allebei de repo's, en merge die niet.* Het doel is het verschil voelen tussen een programma dat zelf ophaalt (pull) en een programma dat een bericht krijgt (push).

### Opdracht

1. Geef de adviseur-API een endpoint `POST /webhooks/film` dat één film ontvangt en hem aan `embeddings.json` toevoegt.
2. Laat de backend na het opslaan van een film dat endpoint aanroepen, met [FastAPI – Background Tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/). De response gaat dan eerst terug, en de call naar de adviseur gebeurt daarna. Lees ook de "Caveat" onderaan die pagina.
3. **Proef.** Zet de adviseur-API uit en voeg een film toe. Zet hem weer aan. Komt de film er nog in? Vergelijk met proef 1 uit 5.5.
4. Lees hoe [Mollie](https://docs.mollie.com/reference/webhooks) en [Stripe](https://docs.stripe.com/webhooks) (de best practices) met webhooks omgaan. Wat doen zij als jouw endpoint plat ligt? En waarom stuurt Mollie alleen een id mee?

### Klaar als

- [ ] Je hebt een notitie van vijf regels: wat je bouwde, wat er misging bij de proef, en wanneer je een webhook wél zou kiezen.

---

## Bonus B – Embeddings in Postgres

*Optioneel. Werk in netflix-ai, op een aparte branch, en merge die niet.* `embeddings.json` is een kopie van je films die achterloopt. In deze bonus zet je de vectoren in dezelfde database als de films, met de extensie pgvector.

### Opdracht

1. Lees [Azure – pgvector op Flexible Server](https://learn.microsoft.com/en-us/azure/postgresql/extensions/how-to-use-pgvector). Zet `VECTOR` op de allowlist van je server (serverparameter `azure.extensions`) en draai `CREATE EXTENSION vector;` in je database. Dit kost niets extra.
2. Maak een tabel met de film-id en een kolom `vector(1024)`, of zoveel dimensies als `voyage-4-lite` teruggeeft. Laat de worker daarin schrijven in plaats van in `embeddings.json`.
3. Laat `zoek_films()` de dichtstbijzijnde films ophalen met SQL, in plaats van met `numpy` over alle films.

### Klaar als

- [ ] De adviseur werkt zonder `embeddings.json`.
- [ ] Je hebt een notitie van vijf regels: is dit nog NoSQL? Wat win je, en wat kost het bij 37 films?

---

## Oplevering laag 5

- **Twee pull requests:** de outbox en de feed in netflix-backend, en de worker in netflix-ai. Allebei met je bijgewerkte `CLAUDE.md`.
- **Bonus**, als je die gedaan hebt: de branches (niet mergen), met je notitie.
- **Antwoorden in je pull request.** Beantwoord deze vragen in je eigen woorden:
  - "Wijs de regel aan waardoor er nooit een film zonder event kan bestaan."
  - "Wijs de regel aan waardoor er nooit een film dubbel in de adviseur komt."
  - "Hoeveel seconden zitten er tussen `201 Created` en het advies? Waar komt die tijd vandaan?"
  - "Wat gebeurt er met de events als de worker een dag uit staat?"
  - "Is `GET /events` een webhook, een queue of iets anders? Wie houdt de positie bij?"
  - "Welke call in je systeem is synchroon, en moet dat ook blijven?"
  - "Welke index gebruikt je feed? Welke index had je bijna voor niets gehad?"
  - "Een read replica loopt ook achter. Wat zou een kijker merken als de frontend van een replica las?"

---

## Na de oplevering

Kijk of lees deze bronnen pas als je de vragen bij de oplevering zelf hebt beantwoord. Leg bij de eerste twee je eigen outbox en worker ernaast, en schrijf per bron één regel: wat doen zij anders?

| Bron | Waarover | Tijd |
|---|---|---|
| [Kate Steele – Modular Monolith in Python: … Events via an Outbox](https://dev.to/kate_steeleeee/modular-monolith-in-python-boundaries-in-ci-with-import-linter-events-via-an-outbox-3ek1) | Dezelfde contracten als laag 4, plus een outbox met een poller | 25 min |
| [Cosmic Python H11 – Using Events to Integrate Microservices](https://www.cosmicpython.com/book/chapter_11_external_events.html) | Events naar een ander proces sturen. Let op: een outbox noemen ze niet. Wat kan er dan misgaan? | 25 min |
| [Cosmic Python H8 – Events and the Message Bus](https://www.cosmicpython.com/book/chapter_08_events_and_message_bus.html) | Events binnen één proces | 30 min |
| [Martin Fowler – What do you mean by "Event-Driven"?](https://martinfowler.com/articles/201701-event-driven.html) | Welk soort event heb jij gebouwd: een melding, of een event met de hele film erin? | 10 min |
| [Netflix – Timestone](https://netflixtechblog.com/timestone-netflixs-high-throughput-low-latency-priority-queueing-system-with-built-in-support-1abf249ba95f) | Wanneer Netflix wél een eigen queue bouwt | 9 min |

Op weg naar system design 3 (caching, observability): een cache is nog een kopie die achterloopt. En hoe zie je dat je worker achterloopt? Kijk naar de hoogste id in `outbox_event` en naar de positie van je worker.

---

[← Laag 4 – Modular monolith](laag-4-modular-monolith.md) · [Terug naar de introductie](00-introductie.md) · [Laag 6 – Schaal, security en deployment →](laag-6-schaal-security-deployment.md)
