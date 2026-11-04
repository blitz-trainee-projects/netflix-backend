<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 3 – Series

*Uitbreiding*

**Leerdoel:** je werkt met one-to-many-relaties, gebruikt overerving om dubbele code weg te halen en herkent het N+1-probleem.

**Eindresultaat:** je kunt series met seizoenen en afleveringen beheren, en je repositories delen hun basiscode.

**Branch:** `laag-3-series`

**Bronnen:** [Peewee: Relationships](https://docs.peewee-orm.com/en/latest/peewee/relationships.html)

---

## 3.1 Overerving: `BaseRepository`

### Opdracht

Straks heb je drie repositories die bijna hetzelfde doen. Dat los je eerst op.

1. Maak een class `BaseRepository` met de gedeelde methodes: `list_all`, `get_by_id`, `create`, `update` en `delete`.
2. Laat `MovieRepository` ervan erven. De basisclass moet weten met welk model die werkt. Bedenk zelf hoe je dat doorgeeft.
3. Laat `PlanRepository` ook erven, en bewaar daar alleen wat specifiek is.

Dit is een **refactor**: de code verandert, het gedrag niet. Je Postman-tests uit laag 2 bewijzen dat.

### Klaar als

- [ ] `MovieRepository` bevat geen dubbele code meer.
- [ ] Alle Postman-tests zijn nog groen.
- [ ] Je kunt uitleggen wat overerving hier oplevert.

---

## 3.2 Series, seizoenen en afleveringen

### Opdracht

Maak de modellen `Series`, `Season` en `Episode` volgens [§3.3 van het MVP](../netflix-mvp.md#33-series-laag-3). Gebruik `ForeignKeyField` met `backref` en `on_delete`. Leg de unieke combinaties vast in de `Meta` van je model.

Teken de drie tabellen en hun relaties voordat je begint.

### Klaar als

- [ ] De drie tabellen staan in DBeaver.
- [ ] Je ziet de foreign keys in DBeaver terug.
- [ ] Je kunt uitleggen wat een one-to-many-relatie is, en in welke tabel de foreign key staat.
- [ ] Je kunt uitleggen wat `backref` doet.

---

## 3.3 Endpoints

### Opdracht

Bouw de endpoints uit [§4.3 van het MVP](../netflix-mvp.md#43-series-laag-3). Gebruik dezelfde opbouw als bij films, en denk zelf na over deze punten:

- Hoeveel controllers, services en repositories maak je? Past dit in één class, of zijn het er meer?
- `POST /series/{id}/seasons` moet eerst controleren of de serie bestaat.
- `GET /series/{id}` geeft de seizoenen en afleveringen mee als geneste JSON, `GET /series` niet. Je hebt dus twee response-schema's nodig.

### Klaar als

- [ ] Alle endpoints uit §4.3 werken.
- [ ] Verwijder je een serie, dan zijn de seizoenen en afleveringen weg. Dat heb je in DBeaver gecontroleerd.
- [ ] Je Postman-collectie heeft een map `Series`, met tests.

---

## 3.4 Regels en databasefouten

### Opdracht

Regel [R1 en R2](../netflix-mvp.md#5-regels) zeggen dat nummers uniek zijn. Maak een `ConflictError`, koppel die in `main.py` aan status 409 en gooi die vanuit de service.

Er zijn twee manieren om dit te doen:

1. Eerst opzoeken of het nummer al bestaat.
2. Gewoon opslaan en de `IntegrityError` van de database opvangen.

Kies er één en wees klaar om uit te leggen waarom. Wat gebeurt er als twee requests tegelijk hetzelfde seizoen aanmaken?

### Klaar als

- [ ] Hetzelfde seizoen twee keer aanmaken geeft een 409 met een duidelijke melding.
- [ ] Dat geldt ook voor afleveringen.
- [ ] Je kunt je keuze uitleggen.

---

## 3.5 Het N+1-probleem

### Opdracht

Maak een serie met drie seizoenen van elk drie afleveringen. Zet tijdelijk het loggen van SQL aan, zodat je elke query in het venster **Run** ziet. Zet dit bovenaan `app/main.py`:

```python
import logging

logger = logging.getLogger("peewee")
logger.addHandler(logging.StreamHandler())
logger.setLevel(logging.DEBUG)
```

Stuur `GET /series/{id}` en tel de queries. Je ziet waarschijnlijk één query voor de serie, één voor de seizoenen en één per seizoen voor de afleveringen. Dat heet het **N+1-probleem**: bij honderd seizoenen zijn het er honderd extra.

Los het op met `prefetch()` van Peewee.

### Klaar als

- [ ] `GET /series/{id}` doet een vast aantal queries, ongeacht het aantal seizoenen.
- [ ] Je kunt uitleggen wat het N+1-probleem is en waarom het op een clouddatabase extra pijn doet.

---

## Oplevering laag 3

- **Pull request** met series, seizoenen, afleveringen en `BaseRepository`.
- **Tekening** van de tabellen en relaties.
- **Demo:** maak in Postman een serie met seizoenen en afleveringen. Haal die op, laat een 409 zien en verwijder de serie.
- **Vragen die je in de demo kunt verwachten:**
  - “Waarom staat de foreign key bij `Season`, en niet bij `Series`?”
  - “Wat gebeurt er precies als je een serie verwijdert?”
  - “Laat zien wat `MovieRepository` erft van `BaseRepository`.”
  - “Hoe los je het N+1-probleem op, en waarom werkt dat?”

---

[← Laag 2 – Films](laag-2-films.md) · [Laag 4 – Genres, filteren en pagineren →](laag-4-genres.md)
