<img src="assets/blitz-logo.png" alt="Blitz" width="160">

# Architectuur

Deze pagina legt uit hoe de code in elkaar zit en welke afspraken daarbij horen. Je hoeft het niet in één keer te onthouden. Kom hier terug zodra je twijfelt waar iets hoort.

De pagina heeft twee delen:

- **[Deel 1 – CSR](#deel-1--csr)** is hoe het skelet is opgebouwd. Daarmee werk je in laag 0 tot en met 2.
- **[Deel 2 – Hexagonal architecture](#deel-2--hexagonal-architecture)** is waar je in [laag 3](opdrachten/laag-3-hexagonal.md) naartoe gaat.

De [OOP-afspraken](#oop-afspraken), de [regels voor Peewee met FastAPI](#regels-voor-peewee-met-fastapi) en de [naamgeving](#naamgeving) gelden voor allebei.

---

## Deel 1 – CSR

### Waarom lagen?

Je zou een hele API in één bestand kunnen schrijven. Dat werkt, tot het groeit. Dan staan HTTP, regels en queries door elkaar, en raakt elke wijziging alles.

Daarom splitst het skelet de code op in drie lagen met elk één taak. Dat heet het **Controller-Service-Repository-patroon** (CSR):

```
Postman
   │  HTTP-request
   ▼
Controller   ← spreekt HTTP
   │  Python-aanroep
   ▼
Service      ← kent de regels
   │  Python-aanroep
   ▼
Repository   ← kent de database
   │  SQL (via Peewee)
   ▼
PostgreSQL in Azure
```

Een laag praat alleen met de laag eronder. De controller roept dus nooit de repository aan.

### Wat hoort waar?

| Laag | Doet | Doet niet |
|---|---|---|
| **Controller** | Routes vastleggen, de request aannemen, de service aanroepen, de response en statuscode teruggeven | Regels controleren, queries uitvoeren |
| **Service** | Regels controleren, transacties beheren, repositories aanroepen, modellen omzetten naar schema's | HTTP-dingen, zoals statuscodes of `HTTPException` |
| **Repository** | Queries uitvoeren met Peewee | Regels controleren, HTTP-dingen, verbindingen openen |

Daarnaast zijn er twee soorten datacontainers:

| Soort | Map | Waarvoor | Voorbeeld |
|---|---|---|---|
| **Model** (Peewee) | `app/models/` | Beschrijft een tabel | `Movie` |
| **Schema** (Pydantic) | `app/schemas/` | Beschrijft wat er in en uit de API gaat, en valideert dat | `MovieCreate`, `MovieResponse` |

Ze lijken op elkaar, maar hebben een ander doel. Een tabel kan velden hebben die je niet naar buiten wilt sturen, en een request bevat bijvoorbeeld nog geen `id`.

**De vuistregel.** Vraag je af wat er verandert:

- Ander URL-pad of andere statuscode? Dat is de **controller**.
- Andere regel, zoals “maximaal vier profielen”? Dat is de **service**.
- Andere query of andere database? Dat is de **repository**.

### Hoe het eruitziet

Dit is het voorbeeld uit het skelet, ingekort. Bouw je eigen onderdelen op dezelfde manier.

```python
# app/repositories/plan_repository.py
class PlanRepository:
    def list_all(self) -> list[SubscriptionPlan]:
        return list(SubscriptionPlan.select().order_by(SubscriptionPlan.id))

    def get_by_id(self, plan_id: int) -> SubscriptionPlan | None:
        return SubscriptionPlan.get_or_none(SubscriptionPlan.id == plan_id)
```

```python
# app/services/plan_service.py
class PlanService:
    def __init__(self, repository: PlanRepository):
        self._repository = repository

    def get_plan(self, plan_id: int) -> PlanResponse:
        with db:
            plan = self._repository.get_by_id(plan_id)
            if plan is None:
                raise NotFoundError(f"Abonnement {plan_id} bestaat niet")
            return PlanResponse.model_validate(plan)
```

```python
# app/controllers/plan_controller.py
class PlanController:
    def __init__(self, service: PlanService):
        self._service = service
        self.router = APIRouter(prefix="/plans", tags=["plans"])
        self.router.add_api_route("/{plan_id}", self.get_plan, methods=["GET"], response_model=PlanResponse)

    def get_plan(self, plan_id: int) -> PlanResponse:
        return self._service.get_plan(plan_id)
```

```python
# app/main.py
plan_repository = PlanRepository()
plan_service = PlanService(plan_repository)
plan_controller = PlanController(plan_service)

app.include_router(plan_controller.router)
```

---

## Deel 2 – Hexagonal architecture

### Wat schuurt er aan CSR?

CSR is een goed begin: HTTP, regels en queries staan elk op hun eigen plek. Maar kijk eens naar de imports bovenin `MovieService`:

```python
from app.database import db                       # Peewee
from app.models.movie import Movie                # Peewee
from app.schemas.movie_schema import MovieResponse  # Pydantic
```

De service is de plek met de **regels**: het belangrijkste deel van de app. Toch hangt die af van Peewee, van de database en van de vorm van je JSON. De pijlen in het CSR-plaatje wijzen allemaal naar beneden, richting de database. Daardoor:

- moet je de service aanpassen als je van database wisselt;
- moet je de service aanpassen als de JSON van de API verandert;
- kun je de regels niet gebruiken zonder FastAPI, Pydantic en een draaiende database in Azure.

De belangrijkste code hangt dus af van de details. Hexagonal architecture draait dat om.

### Het idee: een kern en een buitenkant

Alistair Cockburn bedacht in 2005 een andere manier van kijken. Er is geen boven en onder meer, maar een **binnen en buiten**. Zo ziet de app eruit na laag 3. De pijlen laten zien wie wie aanroept.

```
  DRIVING-KANT                                                 DRIVEN-KANT
  roept de kern aan                                            wordt door de kern aangeroepen

                      ┌────────────────────────────────────┐
                      │                KERN                │
                      │                                    │
  FastAPI-controller ─┼─► MovieService                     │
                      │      │                             │
                      │      ├─► Movie (entity)            │
                      │      │                             │
                      │      ├─► MovieRepository (port) ───┼─► PeeweeMovieRepository ─► PostgreSQL
                      │      │                             │
                      │      └─► UnitOfWork (port) ────────┼─► PeeweeUnitOfWork
                      └────────────────────────────────────┘

  driving adapter                  ports                       driven adapters
```

- In het midden zit de **kern**: je domein en je use cases. Daar staan de regels. De kern weet niet dat er HTTP, Pydantic of Peewee bestaat.
- De kern praat met de buitenwereld via **ports**: afspraken die de kern zelf vastlegt, zoals “ik heb iets nodig waarmee ik films kan opslaan en ophalen”.
- Aan de buitenkant zitten **adapters**: stukjes code die een port vertalen naar een echte technologie, zoals FastAPI of Peewee.

Daarom heet het ook **ports & adapters**. De zeshoek is alleen een tekening: het aantal zijden betekent niets.

### Driving en driven

Er zijn twee soorten adapters:

| Soort | Wie begint? | Voorbeeld in deze app |
|---|---|---|
| **Driving adapter** (primary) | De buitenwereld roept de kern aan | De FastAPI-controller. Later misschien een CLI of een test. |
| **Driven adapter** (secondary) | De kern roept de buitenwereld aan | De Peewee-repository, de Peewee-unit of work |

Bij een driving adapter is de port de **service** zelf: de methodes die de kern aanbiedt. Bij een driven adapter is de port een **abstracte class** die de kern vastlegt en de adapter implementeert.

### De afhankelijkheidsregel

Eén regel maakt het hele patroon: **alle imports wijzen naar binnen.**

| Code in… | Mag importeren uit | Mag niet importeren |
|---|---|---|
| `domain/` | Alleen de standaardbibliotheek en andere domain-code | `application`, `adapters`, peewee, fastapi, pydantic, `app.database` |
| `application/` | `domain/` | `adapters`, peewee, fastapi, pydantic, `app.database` |
| `adapters/` | `application/`, `domain/`, en alles wat de adapter nodig heeft | — |
| `main.py` | Alles. Hier wordt alles aan elkaar gekoppeld. | — |

Zo zien de imports van de films-feature eruit aan het eind van laag 3. Elke pijl betekent *dit bestand importeert dat bestand*. Elke pijl die de rand van de kern kruist, wijst naar binnen. Niet getekend: `main.py` importeert alles, iedereen in de kern mag `errors.py` gebruiken, en imports die alleen voor type hints nodig zijn. De groene blokken zijn de mappers.

<img src="assets/laag-3-hexagon.svg" alt="De films-feature na laag 3: links de controller, de schema-mapper en de schema's, in het midden de kern met MovieService, de DTO-mapper, de DTO's, de ports MovieRepository en UnitOfWork en de entity Movie, rechts de Peewee-adapters, de model-mapper en database.py. Alle pijlen over de rand van de kern wijzen naar binnen." width="100%">

Maak jouw eigen versie van dit plaatje voor je code zoals die nu is. Elke pijl die bij jou naar buiten wijst, moet nog weg.

Je controleert dit zonder terminal: druk in PyCharm op `Ctrl+Shift+F`, zoek op `peewee` en kies bij **Directory** de map `app/movies/domain`. Er mag niets gevonden worden. Herhaal dat voor `fastapi`, `pydantic` en `app.database`, en daarna voor de map `application`.

### Dependency inversion

Je kent **dependency injection** al uit laag 1: een service maakt zijn repository niet zelf aan, maar krijgt die mee via de constructor. Dat gaat over **hoe** je een object doorgeeft.

**Dependency inversion** gaat over **waarvan** je afhangt. De service hangt niet af van een concrete Peewee-class, maar van een abstracte class die de kern zelf vastlegt. De Peewee-class implementeert die. De pijl die eerst van de service naar Peewee wees, wijst nu van Peewee naar de kern:

```
Zonder inversie:   BookService ──► PeeweeBookRepository ──► Peewee

Met inversie:      BookService ──► BookRepository (port, in de kern)
                                          ▲
                                          │ implementeert
                                   PeeweeBookRepository ──► Peewee
```

In Python leg je een port vast met een **abstracte class**: een class die erft van `ABC` en methodes heeft met `@abstractmethod`. Het voorbeeld hieronder gaat over een bibliotheek, niet over films. Je eigen code schrijf je zelf.

```python
# application/book_repository.py  ← de port, in de kern
from abc import ABC, abstractmethod

from app.library.domain.book import Book


class BookRepository(ABC):
    """Wat de kern nodig heeft om boeken op te slaan. Hoe dat gebeurt, weet de kern niet."""

    @abstractmethod
    def get_by_id(self, book_id: int) -> Book | None: ...

    @abstractmethod
    def save(self, book: Book) -> Book: ...
```

```python
# adapters/outbound/peewee_book_repository.py  ← de adapter, buiten de kern
class PeeweeBookRepository(BookRepository):
    def get_by_id(self, book_id: int) -> Book | None:
        row = BookModel.get_or_none(BookModel.id == book_id)
        return None if row is None else BookModelMapper.to_entity(row)
    ...
```

```python
# application/book_service.py  ← kent alleen de port
class BookService:
    def __init__(self, repository: BookRepository, unit_of_work: UnitOfWork):
        self._repository = repository
        self._uow = unit_of_work
```

```python
# main.py  ← het enige bestand dat de concrete classes kent
book_service = BookService(PeeweeBookRepository(), PeeweeUnitOfWork())
```

Wat `ABC` je oplevert: vergeet de adapter een methode, dan krijg je al bij het aanmaken een fout, zoals `TypeError: Can't instantiate abstract class PeeweeBookRepository ...`. Je merkt het dus bij het starten van de app, en niet pas als iemand dat ene endpoint aanroept.

`main.py` noem je in dit patroon de **composition root**: de plek waar je kiest welke adapter in welke port gaat. Wil je ooit een andere database, dan schrijf je een nieuwe adapter en verander je één regel in `main.py`. De kern blijft hetzelfde.

### Domain-modellen

In CSR was een film een Peewee-model: een rij in een tabel. In de kern is een film een gewone Python-class, een **entity**. Een `dataclass` is daar handig voor. Een entity bevat de regels die altijd waar moeten zijn, ongeacht of de film via HTTP, een CLI of een test binnenkomt.

```python
# domain/book.py
from dataclasses import dataclass

from app.shared.domain.errors import BusinessRuleError


@dataclass
class Book:
    id: int | None
    title: str
    copies_available: int

    def __post_init__(self) -> None:
        # Draait direct na het aanmaken. Een Book met een ongeldige waarde bestaat dus nooit.
        if self.copies_available < 0:
            raise BusinessRuleError("Aantal exemplaren kan niet negatief zijn")

    def lend(self) -> None:
        if self.copies_available == 0:
            raise BusinessRuleError(f"'{self.title}' is uitgeleend")
        self.copies_available -= 1
```

Een entity kan dus ook **gedrag** hebben, zoals `lend`. Hoe meer regels je app krijgt, hoe meer hier komt te staan.

**Waar valideer je wat?**

| Waar | Controleert | Voorbeeld |
|---|---|---|
| Pydantic-schema (adapter) | De **vorm**: klopt de JSON? Zijn de verplichte velden er, en hebben ze het goede type? | `title` is een tekst van 1 tot 200 tekens |
| Entity (domain) | De **betekenis**: mag dit volgens de business? | Een boek kan niet minder dan 0 exemplaren hebben |

De entity gooit een eigen fout, zoals `BusinessRuleError`. Die erft van `AppError`, net als `NotFoundError`. `main.py` vertaalt hem naar een statuscode.

### Vier soorten datacontainers

Je hebt nu vier classes die op elkaar lijken. Elk heeft een eigen plek en een eigen taak:

| Soort | Waar | Taak | Kent |
|---|---|---|---|
| **Schema** (Pydantic) | `adapters/inbound/` | De vorm van de JSON in en uit de API | HTTP |
| **DTO** (dataclass) | `application/` | Wat er in en uit een service gaat | Niets van buiten |
| **Entity** (dataclass) | `domain/` | Het ding zelf, met de regels | Niets van buiten |
| **Model** (Peewee) | `adapters/outbound/` | Een rij in de tabel | De database |

Een **DTO** (Data Transfer Object) is een simpele dataclass zonder gedrag. De service krijgt een input-DTO binnen en geeft een output-DTO terug. Daardoor hoeft de controller de entity niet te kennen, en kun je de entity veranderen zonder dat de API verandert.

Tussen die vier zitten drie grenzen. Op elke grens vertaalt een **mapper** de data, heen en terug:

```
Postman ─JSON─► Schema ──SchemaMapper──► input-DTO ──DtoMapper──► Entity ──ModelMapper──► Model ─► database
Postman ◄─JSON─ Schema ◄─SchemaMapper── output-DTO ◄─DtoMapper── Entity ◄─ModelMapper── Model ◄─ database
```

Dat is meer code dan eerst. Daar staat tegenover dat elke laag maar één vorm van de data kent.

### Mappers

Op elke grens vertaalt een eigen mapper-class, heen en terug. Waar die mappers staan en hoe ze eruitzien, lees je in [laag 3, Mappers](opdrachten/laag-3-hexagonal.md#mappers).

### Unit of Work

In CSR stond in elke servicemethode `with db:`. Dat deed twee dingen:

1. Het opende de verbinding en sloot die weer.
2. Het startte een **transactie**: alles in het blok slaagt samen of wordt samen teruggedraaid.

Het tweede is een businessbehoefte: “deze stappen horen bij elkaar”. Maar `db` is Peewee, en dat mag de kern niet kennen. De oplossing is nog een port, de **Unit of Work**:

```python
# shared/application/unit_of_work.py  ← de port
from abc import ABC, abstractmethod


class UnitOfWork(ABC):
    """Alles binnen `with uow:` slaagt samen of wordt samen teruggedraaid."""

    @abstractmethod
    def __enter__(self) -> "UnitOfWork": ...

    @abstractmethod
    def __exit__(self, exc_type, exc_value, traceback) -> None: ...
```

`__enter__` en `__exit__` zijn de methodes die Python aanroept bij `with`. Een class die ze heeft, is een **context manager**. De service krijgt een `UnitOfWork` mee via de constructor, net als de repository, en schrijft:

```python
with self._uow:
    book = self._repository.get_by_id(book_id)
    ...
```

De adapter `PeeweeUnitOfWork` doet binnenin precies wat `with db:` eerst deed. Het gedrag blijft dus hetzelfde. Alleen weet de service niet meer dat het om Peewee gaat.

### Mappenstructuur

De code wordt per **feature** ingedeeld: alles van films bij elkaar, alles van abonnementen bij elkaar. Binnen elke feature zie je de drie ringen terug:

```
app/
├── main.py                       ← composition root: koppelt alles aan elkaar
├── config.py
├── database.py                   ← Peewee-verbinding. Alleen adapters en main.py importeren dit.
├── shared/
│   ├── domain/
│   │   └── errors.py             ← AppError, NotFoundError, BusinessRuleError
│   ├── application/
│   │   └── unit_of_work.py       ← port: UnitOfWork
│   └── adapters/
│       ├── database_model.py     ← basisclass voor Peewee-modellen
│       └── peewee_unit_of_work.py
├── movies/
│   ├── domain/
│   │   └── movie.py              ← entity: Movie
│   ├── application/
│   │   ├── movie_repository.py   ← port: MovieRepository
│   │   ├── movie_dtos.py         ← MovieInput, MovieOutput
│   │   ├── movie_dto_mapper.py   ← MovieDtoMapper: DTO ↔ entity
│   │   └── movie_service.py
│   └── adapters/
│       ├── inbound/
│       │   ├── movie_controller.py
│       │   ├── movie_schemas.py  ← Pydantic
│       │   └── movie_schema_mapper.py  ← MovieSchemaMapper: schema ↔ DTO
│       └── outbound/
│           ├── movie_model.py    ← Peewee: MovieModel
│           ├── movie_model_mapper.py   ← MovieModelMapper: entity ↔ MovieModel
│           └── peewee_movie_repository.py
└── plans/
    └── …                         ← dezelfde opbouw
```

Elke map met Python-code krijgt een leeg bestand `__init__.py`, net als nu.

### Wat hoort waar?

| Plek | Doet | Doet niet |
|---|---|---|
| **Entity** (`domain/`) | De regels die altijd gelden, en gedrag van het ding zelf | Opslaan, HTTP, JSON |
| **Service** (`application/`) | Een use case uitvoeren: transactie openen, repository aanroepen, entity laten werken, DTO teruggeven via de `DtoMapper` | Queries, HTTP, Pydantic, Peewee |
| **Port** (`application/`) | Vastleggen wat de kern van buiten nodig heeft | Zelf iets doen. Een port is alleen een afspraak. |
| **Mapper** (alle drie de ringen) | Velden overzetten tussen twee datacontainers | Regels controleren, queries, statuscodes |
| **Controller** (`adapters/inbound/`) | Routes, statuscodes, de `SchemaMapper` aanroepen | Regels controleren |
| **Repository-adapter** (`adapters/outbound/`) | Queries, de `ModelMapper` aanroepen | Regels controleren, transacties openen |

**De vuistregel, opnieuw.** Vraag je af wat er verandert:

- Ander URL-pad, andere JSON of andere statuscode? Dat is de **inbound adapter**.
- Andere regel over wat een geldige film is? Dat is de **entity**.
- Andere stap in wat er bij een actie gebeurt? Dat is de **service**.
- Andere query of andere database? Dat is de **outbound adapter**.

### Is dit niet overdreven?

Voor een app met alleen CRUD een beetje wel, en dat mag je best zeggen. Je hebt meer bestanden en meer vertaalcode. Hexagonal architecture betaalt zich terug als:

- de kern echte regels krijgt, die je overzichtelijk bij elkaar wilt houden;
- er meer dan één manier is om de app aan te roepen, zoals HTTP, een CLI, een wachtrij of een test;
- je een technologie wilt kunnen vervangen zonder de regels aan te raken;
- je de regels wilt testen zonder database.

Je leert het hier op een kleine app, zodat je het patroon herkent als je het in een groot project tegenkomt.

---

## OOP-afspraken

- **Elke controller, service en repository is een class.** Losse functies met logica horen hier niet thuis.
- **Dependencies komen binnen via de constructor.** Een service maakt zijn repository niet zelf aan, maar krijgt die mee. Dat heet *dependency injection*. In `main.py` worden alle objecten gemaakt en aan elkaar gekoppeld.
- **Mappers zijn de uitzondering.** Ze hebben alleen `@staticmethod`s, geen toestand en geen port. Je roept ze direct aan op de class, zonder ze mee te geven. Zie [laag 3, Mappers](opdrachten/laag-3-hexagonal.md#mappers).
- **Vanaf laag 3 hangt de kern af van abstracties.** De service krijgt een port binnen, geen concrete Peewee-class. Dat heet *dependency inversion*.
- **Eén verantwoordelijkheid per class.** `MovieService` gaat over films. Heeft die iets anders nodig, dan krijgt die een tweede port mee.
- **Fouten zijn eigen classes.** `NotFoundError` en `BusinessRuleError` erven van `AppError`. De kern gooit ze, en `main.py` vertaalt ze naar een statuscode. Daardoor hoeft de kern niets van HTTP te weten.
- **Attributen die alleen de class zelf gebruikt, beginnen met `_`**, zoals `self._repository`. Dat is de Python-manier om te zeggen: dit is intern.

## Regels voor Peewee met FastAPI

Peewee is synchroon en bewaart zijn verbinding per thread. FastAPI verdeelt werk over meerdere threads. Daarom gelden deze vier regels. Ze staan ook in de [Peewee-docs](https://docs.peewee-orm.com/en/latest/peewee/framework_integration.html).

1. **Gebruik `def`, nooit `async def`.** FastAPI voert een `def`-functie uit in een aparte thread, zodat Peewee veilig werkt.
2. **Open de verbinding in de service.** In CSR doe je dat met `with db:`, vanaf laag 3 met `with self._uow:`. Dat opent de verbinding, start een transactie en sluit alles weer af. Gaat er iets mis, dan wordt alles teruggedraaid. Doe dit niet met een `yield`-dependency: het begin en einde daarvan kunnen op verschillende threads terechtkomen.
3. **Repositories geven lijsten terug, geen losse queries.** Schrijf `list(Movie.select())`. Een query voert Peewee pas uit als je erdoorheen loopt, en dan moet de verbinding nog open zijn.
4. **Peewee-modellen gaan niet verder dan nodig.** In CSR zet de service ze binnen het `with db:`-blok om naar een schema. Vanaf laag 3 zet de repository-adapter ze meteen om naar een entity, met de `ModelMapper`. Relaties haalt Peewee namelijk pas op als je ze gebruikt, en na het blok is de verbinding al dicht.

## Naamgeving

| Wat | Voorbeeld |
|---|---|
| Bestanden | `movie_service.py`, `peewee_movie_repository.py` |
| Classes | `MovieService`, `PeeweeMovieRepository` |
| Ports | De naam van wat het is, zonder techniek: `MovieRepository`, `UnitOfWork` |
| Adapters | De techniek ervoor: `PeeweeMovieRepository`, `PeeweeUnitOfWork` |
| Methodes en variabelen | `get_by_id`, `release_year` |
| URL's | Meervoud en kleine letters: `/movies`, `/movies/{id}` |
| Schema's | `MovieCreate`, `MovieUpdate`, `MovieResponse` |
| DTO's | `MovieInput`, `MovieOutput` |
| Peewee-modellen | `MovieModel`, zodat de naam niet botst met de entity `Movie` |
| Mappers | `MovieSchemaMapper`, `MovieDtoMapper`, `MovieModelMapper`, met methodes `to_<wat eruit komt>` |
| Namen in code en commits | Engels |
| Foutmeldingen en commentaar | Nederlands |

## Bronnen

**Deel 1 – CSR**

- [FastAPI: Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [Peewee: Framework Integration](https://docs.peewee-orm.com/en/latest/peewee/framework_integration.html)
- [Pydantic: Models](https://docs.pydantic.dev/latest/concepts/models/)

**Deel 2 – Hexagonal architecture.** De bronnen staan in de volgorde waarin je ze het best leest.

| Bron | Soort | Waarvoor |
|---|---|---|
| [Hexagonal architecture explained with a practical example (Thoughtworks)](https://www.thoughtworks.com/insights/blog/architecture/hexagonal-architecture-explained-practical-example) | Artikel, ± 5 min | Een eerste kennismaking, zonder code |
| [Hexagonal Architecture – Thomas Wimmer](https://www.youtube.com/watch?v=NmD82RAMZ68) | Video, ± 10 min | Ports & adapters naast gelaagde architectuur gezet |
| [Ports & Adapters Architecture (Herberto Graça)](https://herbertograca.com/2017/09/14/ports-adapters-architecture/) | Artikel, ± 15 min | Driving en driven adapters, met plaatjes |
| [Dependency Inversion: Write BETTER PYTHON CODE Part 2 (ArjanCodes)](https://www.youtube.com/watch?v=Kv5jhbSkqLE) | Video | Dependency inversion in Python |
| [Dependency Inversion Principle in Python (ArjanCodes)](https://www.arjancodes.com/blog/dependency-inversion-principle-in-python-programming/) | Artikel, ± 10 min | Dezelfde stof om na te lezen, met `ABC` |
| [Python: abc](https://docs.python.org/3/library/abc.html) | Docs | `ABC` en `@abstractmethod` |
| [Cosmic Python, hoofdstuk 2: Repository Pattern](https://www.cosmicpython.com/book/chapter_02_repository.html) | Boek, ± 45 min | Repository als port, dependency inversion, in Python. Gebruikt SQLAlchemy in plaats van Peewee. |
| [Cosmic Python, hoofdstuk 6: Unit of Work](https://www.cosmicpython.com/book/chapter_06_uow.html) | Boek, ± 45 min | Transacties uit de service halen. Het boek kiest een variant waarin de unit of work ook de repositories bevat. Wij houden ze los. |
| [Hexagonal Architecture (Alistair Cockburn, 2005)](https://alistair.cockburn.us/hexagonal-architecture/) | Artikel, ± 20 min | Het origineel. Ouder en abstracter, maar hier begint het. |
