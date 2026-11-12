<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 3 – Hexagonal architecture

*Uitbreiding*

**Leerdoel:** je haalt de kern van je app los van FastAPI, Pydantic en Peewee. Dat doe je met ports & adapters, dependency inversion met `abc.ABC`, eigen domain-modellen, DTO's en een Unit of Work.

**Eindresultaat:** de app doet precies hetzelfde als na laag 2, en alle Postman-tests zijn nog groen. Maar de regels van een film staan nu in de kern, en de kern weet niet meer dat er HTTP of een database bestaat.

**Branch:** `laag-3-hexagonal`

**Bronnen:** [Architectuur, deel 2](../architectuur.md) en de bronnen onderaan die pagina.

Dit is een **refactor**: de code verandert, het gedrag niet. Werk stap voor stap en draai na elke stap je Postman-collectie. Is er iets rood, dan los je dat eerst op. Commit na elke stap, dan kun je altijd terug.

---

## 3.0 Voorbereiding

### Opdracht

1. Lees [deel 2 van Architectuur](../architectuur.md) helemaal.
2. Lees of bekijk de bronnen onderaan die pagina, in de volgorde van de tabel. De twee hoofdstukken van Cosmic Python mag je bewaren voor stap 3.3 en 3.5.
3. Open `movie_service.py` en maak een lijst van alles wat de service nu van **buiten de kern** weet. Kijk naar de imports, maar ook naar de code zelf.

### Klaar als

- [ ] Je lijst bevat minstens vier dingen die de service niet zou moeten weten.
- [ ] Je kunt in je eigen woorden uitleggen wat een port is en wat een adapter is.
- [ ] Je kunt het verschil uitleggen tussen een driving en een driven adapter, met een voorbeeld uit deze app.
- [ ] Je kunt het verschil uitleggen tussen dependency injection en dependency inversion.

---

## 3.1 Nieuwe mappenstructuur

### Opdracht

Zet de mappen neer uit de [mappenstructuur](../architectuur.md), en verhuis de bestaande bestanden van films naar hun nieuwe plek:

| Nu | Wordt |
|---|---|
| `app/controllers/movie_controller.py` | `app/movies/adapters/inbound/movie_controller.py` |
| `app/schemas/movie_schema.py`, `moviecreate.py` en `movieupdate.py` | Samen in `app/movies/adapters/inbound/movie_schemas.py` |
| `app/models/movie.py` | `app/movies/adapters/outbound/movie_model.py` |
| `app/repositories/movie_repository.py` | `app/movies/adapters/outbound/peewee_movie_repository.py`, en de class heet `PeeweeMovieRepository` |
| `app/services/movie_service.py` | `app/movies/application/movie_service.py` |
| `app/exceptions.py` | `app/shared/domain/errors.py` |
| `app/models/database_model.py` | `app/shared/adapters/database_model.py` |

Verhuis een bestand met **Refactor** → **Move** (`F6`) en hernoem met **Refactor** → **Rename** (`Shift+F6`). Dan past PyCharm de imports voor je aan. Vergeet de lege `__init__.py`-bestanden niet.

> **Let op.** Zet in het venster van **Move** en **Rename** het vinkje **Search for text occurrences** uit. Staat het aan, dan past PyCharm ook bestandsnamen aan in gewone tekst, zoals deze opdrachten. Controleer voor je commit in het venster **Commit** of je alleen bestanden in `app/` hebt gewijzigd.

Plans laat je voorlopig staan waar ze staan. Die doe je in stap 3.6.

### Klaar als

- [ ] De app start zonder fouten.
- [ ] Alle Postman-tests van `Movies` en `Plans` zijn groen.
- [ ] Je hebt niets aan de code veranderd, behalve imports, bestandsnamen en de naam `PeeweeMovieRepository`.

---

## 3.2 De entity `Movie`

### Opdracht

Maak in `app/movies/domain/movie.py` een `dataclass` `Movie`, met dezelfde velden als in [§3.2 van het MVP](../netflix-mvp.md) plus een `id`.

Verhuis deze regels uit je Pydantic-schema's naar de entity:

- `release_year` is 1888 of later, en niet verder dan **volgend jaar**. Bereken dat jaar met `date.today()`, zodat je code ook in 2027 nog klopt.
- `minimum_age` is een van 0, 6, 9, 12, 14, 16 of 18.
- `duration_minutes` is groter dan 0.

Klopt een regel niet, dan gooit de entity een `BusinessRuleError` met een duidelijke Nederlandse melding. Maak die fout aan in `errors.py`, laat hem erven van `AppError` en laat `main.py` er een **422** van maken. Zo blijven je Postman-tests uit laag 2 groen.

Haal de regels daarna weg uit je Pydantic-schema's. Daar blijven alleen de vorm over: welke velden er zijn, welk type ze hebben, en de lengte van de titel.

Gebruik de entity in deze stap nog nergens. Dat komt in 3.3.

> **Denkvraag.** Waarom blijft de lengte van de titel in Pydantic staan, en gaat het jaar naar de entity? Er is geen fout antwoord, maar je moet je keuze kunnen uitleggen.

### Klaar als

- [ ] `movie.py` importeert niets van peewee, fastapi of pydantic.
- [ ] Een `Movie` met een ongeldige waarde kan niet bestaan.
- [ ] Je Postman-collectie heeft een nieuwe test: een film met een `release_year` van twee jaar verder geeft een 422.

---

## Mappers

*Achtergrond bij 3.3, 3.4 en 3.6. Hier hoef je nog niets te bouwen.*

Een mapper is een class die maar één ding doet: velden overzetten van de ene datacontainer naar de andere. Per feature heb je er drie, één per grens. Elke mapper werkt **beide kanten op**.

**Waar staat een mapper?** Een mapper kent beide kanten van zijn grens. Volgens de [afhankelijkheidsregel](../architectuur.md#de-afhankelijkheidsregel) mag alleen de buitenste kant de binnenste kennen. Een mapper staat daarom altijd **aan de buitenkant van zijn grens**:

| Mapper | Package | Vertaalt | Methodes | Wie roept hem aan |
|---|---|---|---|---|
| `BookSchemaMapper` | `adapters/inbound/` | Schema ↔ DTO | `to_input(schema)`, `to_response(output)` | De controller |
| `BookDtoMapper` | `application/` | DTO ↔ entity | `to_entity(data, book_id)`, `to_output(book)` | De service |
| `BookModelMapper` | `adapters/outbound/` | Entity ↔ Peewee-model | `to_entity(row)`, `to_model(book)` | De repository-adapter |

Er staat dus geen mapper in `domain/`. De entity weet niet dat er DTO's, schema's of tabellen bestaan.

Voor films worden dat deze drie bestanden. Je maakt ze in de stap die erbij staat:

| Class | Bestand | Stap |
|---|---|---|
| `MovieModelMapper` | `app/movies/adapters/outbound/movie_model_mapper.py` | 3.3 |
| `MovieDtoMapper` | `app/movies/application/movie_dto_mapper.py` | 3.4 |
| `MovieSchemaMapper` | `app/movies/adapters/inbound/movie_schema_mapper.py` | 3.4 |

Bij abonnementen in 3.6 doe je hetzelfde, in `app/plans/`.

**Zo ziet een mapper eruit.** Het voorbeeld gaat weer over de bibliotheek uit [Architectuur](../architectuur.md), niet over films. Je eigen mappers schrijf je zelf.

```python
# adapters/inbound/book_schema_mapper.py  ← schema ↔ DTO
from app.library.adapters.inbound.book_schemas import BookCreate, BookResponse, BookUpdate
from app.library.application.book_dtos import BookInput, BookOutput


class BookSchemaMapper:
    """Vertaalt tussen de JSON van de API en de DTO's van de service."""

    @staticmethod
    def to_input(schema: BookCreate | BookUpdate) -> BookInput:
        return BookInput(title=schema.title, copies_available=schema.copies_available)

    @staticmethod
    def to_response(output: BookOutput) -> BookResponse:
        return BookResponse(id=output.id, title=output.title, copies_available=output.copies_available)
```

```python
# application/book_dto_mapper.py  ← DTO ↔ entity
from app.library.application.book_dtos import BookInput, BookOutput
from app.library.domain.book import Book


class BookDtoMapper:
    """Vertaalt tussen de DTO's van de service en de entity."""

    @staticmethod
    def to_entity(data: BookInput, book_id: int | None = None) -> Book:
        # Hier wordt een Book gemaakt, dus hier draaien ook de regels uit __post_init__.
        return Book(id=book_id, title=data.title, copies_available=data.copies_available)

    @staticmethod
    def to_output(book: Book) -> BookOutput:
        return BookOutput(id=book.id, title=book.title, copies_available=book.copies_available)
```

```python
# adapters/outbound/book_model_mapper.py  ← entity ↔ Peewee-model
from app.library.adapters.outbound.book_model import BookModel
from app.library.domain.book import Book


class BookModelMapper:
    """Vertaalt tussen de entity en een rij in de tabel."""

    @staticmethod
    def to_entity(row: BookModel) -> Book:
        return Book(id=row.id, title=row.title, copies_available=row.copies_available)

    @staticmethod
    def to_model(book: Book) -> BookModel:
        return BookModel(id=book.id, title=book.title, copies_available=book.copies_available)
```

En zo gebruik je ze:

```python
# controller
output = self._service.create(BookSchemaMapper.to_input(body))
return BookSchemaMapper.to_response(output)

# service
book = BookDtoMapper.to_entity(data)
saved = self._repository.save(book)
return BookDtoMapper.to_output(saved)

# repository-adapter
row = BookModelMapper.to_model(book)
row.save()  # id=None wordt een INSERT, een bestaand id een UPDATE
return BookModelMapper.to_entity(row)
```

**De afspraken voor mappers:**

- **Eén mapper per grens per feature**, met de naam `<Ding><Grens>Mapper`: `BookSchemaMapper`, `BookDtoMapper`, `BookModelMapper`.
- **Twee kanten in één class.** Heen en terug staan bij elkaar, zodat je ziet dat ze bij elkaar passen.
- **Methodes heten naar wat eruit komt:** `to_input`, `to_response`, `to_entity`, `to_output`, `to_model`.
- **Alleen `@staticmethod`.** Een mapper heeft geen eigen toestand en je wisselt hem nooit om voor een andere. Je maakt er dus geen object van en geeft hem niet mee via de constructor. Je roept hem direct aan op de class: `BookDtoMapper.to_output(book)`.
- **Schrijf elk veld uit.** Gebruik geen `**schema.model_dump()` of `asdict()`. Een uitgeschreven veld zie je, en PyCharm helpt je als een naam niet klopt.
- **Geen logica.** Een mapper controleert geen regels, doet geen queries en kiest geen statuscode. Hij zet alleen velden over. De regels zitten in de entity: zodra de `DtoMapper` of `ModelMapper` een `Book` maakt, draait `__post_init__` vanzelf.

---

## 3.3 Port en adapter: `MovieRepository`

### Opdracht

Nu draai je de afhankelijkheid om.

1. Maak in `app/movies/application/movie_repository.py` de port `MovieRepository`: een abstracte class die erft van `ABC`. Bedenk welke methodes de service nodig heeft, en maak ze `@abstractmethod`. De methodes werken met de entity `Movie`, niet met het Peewee-model en niet met een schema. Er gaat een `Movie` in en er komt een `Movie` uit. Een nieuwe film die nog niet is opgeslagen, is een `Movie` met `id=None`.
2. Hernoem de Peewee-class in `movie_model.py` naar `MovieModel` met **Refactor** → **Rename** (`Shift+F6`). Anders heb je twee classes die `Movie` heten.
3. Maak in `app/movies/adapters/outbound/movie_model_mapper.py` de class `MovieModelMapper`, met twee `@staticmethod`s: `to_entity(row: MovieModel) -> Movie` en `to_model(movie: Movie) -> MovieModel`. Kijk bij [Mappers](#mappers) hoe die eruitziet.
4. Laat `PeeweeMovieRepository` erven van de port. De adapter zet het Peewee-model om naar een entity en terug, en doet dat alleen via `MovieModelMapper`. Een Peewee-model komt de adapter niet meer uit.
5. Laat `MovieService` de port binnenkrijgen in plaats van de Peewee-class. De service roept nooit meer zelf `MovieModel.get_or_none` of een andere query aan. De service krijgt in deze stap nog Pydantic-schema's binnen, en maakt daar zelf een entity van. In 3.4 komen daar DTO's tussen.
6. Maak in `main.py` een `PeeweeMovieRepository` en geef die mee aan de service. `main.py` is het enige bestand dat weet dat het Peewee is.

Bij het wijzigen van een film moet je kiezen: maak je een nieuwe `Movie` met hetzelfde `id`, of krijgt de entity een methode om zichzelf te wijzigen? Kies, en zorg dat de regels uit 3.2 ook bij wijzigen gelden.

### Klaar als

- [ ] `movie_service.py` importeert niets meer uit `adapters/`.
- [ ] De service werkt alleen met de entity `Movie`, nooit met het Peewee-model.
- [ ] In `adapters/outbound/` maakt alleen `movie_model_mapper.py` nog een `MovieModel(...)` of een `Movie(...)` aan.
- [ ] Alle Postman-tests zijn groen.
- [ ] Je kunt aanwijzen welke pijl er nu andersom wijst dan in laag 2.

---

## 3.4 DTO's en mappers

### Opdracht

De service geeft nu nog Pydantic-schema's terug en krijgt ze ook binnen. Dat verandert.

1. Maak in `app/movies/application/movie_dtos.py` twee dataclasses: `MovieInput` (wat de service binnenkrijgt bij aanmaken en wijzigen) en `MovieOutput` (wat de service teruggeeft).
2. Maak in `app/movies/application/movie_dto_mapper.py` de class `MovieDtoMapper`, met `to_entity(data: MovieInput, movie_id: int | None = None) -> Movie` en `to_output(movie: Movie) -> MovieOutput`.
3. Maak in `app/movies/adapters/inbound/movie_schema_mapper.py` de class `MovieSchemaMapper`, met `to_input(schema: MovieCreate | MovieUpdate) -> MovieInput` en `to_response(output: MovieOutput) -> MovieResponse`.
4. Laat de service alleen nog met DTO's en entities werken: input-DTO → entity → output-DTO. Elke vertaling gaat via `MovieDtoMapper`.
5. Laat de controller alleen nog vertalen via `MovieSchemaMapper`: schema → `MovieInput` heen, `MovieOutput` → `MovieResponse` terug.

Alle drie de mappers zien eruit zoals bij [Mappers](#mappers): alleen `@staticmethod`s, elk veld uitgeschreven, en geen regels of queries. Kijk in de tabel daar ook waarom ze in drie verschillende packages staan.

### Klaar als

- [ ] `movie_service.py` importeert niets van pydantic.
- [ ] De controller kent de entity `Movie` niet.
- [ ] Je hebt drie mappers, in drie packages: `MovieSchemaMapper` in `adapters/inbound/`, `MovieDtoMapper` in `application/` en `MovieModelMapper` in `adapters/outbound/`.
- [ ] Er staat geen enkele mapper in `domain/`.
- [ ] Alle Postman-tests zijn groen.

---

## 3.5 Unit of Work

### Opdracht

Het laatste stukje Peewee in je service is `with db:`.

1. Maak in `app/shared/application/unit_of_work.py` de port `UnitOfWork`, zoals in [Architectuur](../architectuur.md).
2. Maak in `app/shared/adapters/peewee_unit_of_work.py` de adapter `PeeweeUnitOfWork`. Die doet precies wat `with db:` deed. Tip: `with db:` roept zelf `db.__enter__()` en `db.__exit__(...)` aan.
3. Geef de service een `UnitOfWork` mee via de constructor, en vervang elke `with db:` door `with self._uow:`.
4. Koppel alles in `main.py`.

### Klaar als

- [ ] De import-check uit [Architectuur](../architectuur.md) vindt niets: in `app/movies/domain` en `app/movies/application` staat geen `peewee`, `fastapi`, `pydantic` of `app.database`.
- [ ] Alle Postman-tests zijn groen.
- [ ] Je kunt uitleggen wat `__enter__` en `__exit__` doen, en wanneer Python ze aanroept.

---

## 3.6 Abonnementen, zelfstandig

### Opdracht

Zet nu de abonnementen om naar `app/plans/`, met dezelfde opbouw als films, dus ook met drie mappers: `PlanSchemaMapper`, `PlanDtoMapper` en `PlanModelMapper`. Dit keer zonder stappenplan: alles wat je nodig hebt, heb je bij films al gedaan.

Let op twee dingen die bij films niet voorkwamen:

- `seed_default_plans` maakt bij het starten drie abonnementen aan. Waar hoort die code nu?
- `get_cheapest_plan` bevat echte logica. Hoort die in de service, in de entity of in de repository? Er is meer dan één goed antwoord.

Als alles verhuisd is, zijn de oude mappen `controllers`, `services`, `repositories`, `models` en `schemas` leeg. Gooi ze weg.

### Klaar als

- [ ] De import-check vindt ook niets in `app/plans/domain` en `app/plans/application`.
- [ ] De oude mappen zijn weg.
- [ ] Alle Postman-tests zijn groen, ook `GET /plans/cheapest`.
- [ ] Je kunt je keuze voor `get_cheapest_plan` uitleggen.

---

## 3.7 Maak het stuk

### Opdracht

Doe dit één voor één en herstel het daarna.

1. Haal één methode weg uit `PeeweeMovieRepository`. Start de app. Wat gebeurt er, en wanneer? Wat zou er zonder `ABC` gebeuren?
2. Zet in `make_movie` direct na het opslaan van de film `raise Exception("test")`. Maak een film aan in Postman en kijk in DBeaver. Staat de film erin? Waarom wel of niet?
3. Zet in `movie.py` een import van `MovieResponse`. Werkt de app nog? Wat is dan het probleem, en hoe vind je het?

### Klaar als

- [ ] Je kunt per punt uitleggen wat er gebeurt en waarom.

---

## Oplevering laag 3

- **Pull request** met de hele refactor, voor films en abonnementen.
- **Gesprek met je trainer.** Geen demo in Postman dit keer, want er is van buiten niets veranderd. Je loopt samen door je code en beantwoordt vragen zoals:
  - “Teken het hexagon van deze app. Waar zit elke class?”
  - “Loop met me mee door `POST /movies`. Op welke plekken wordt de data vertaald, en naar wat?”
  - “We gaan van PostgreSQL naar MongoDB. Welke bestanden veranderen, en welke niet?”
  - “Films moeten ook via een command line te beheren zijn. Wat moet je bouwen, en wat kun je hergebruiken?”
  - “Waarom staat `UnitOfWork` in de kern en `PeeweeUnitOfWork` niet?”
  - “Waarom staat `MovieDtoMapper` in `application/` en `MovieModelMapper` in `adapters/`? Waarom staat er geen mapper in `domain/`?”
  - “Wat is het verschil tussen een Peewee-model, een Pydantic-schema, een entity en een DTO?”
  - “Is dit voor deze app niet overdreven? Wanneer zou je het wel en niet doen?”

---

[← Laag 2 – Films](laag-2-films.md) · [Terug naar de introductie](00-introductie.md)
