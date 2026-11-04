<img src="assets/blitz-logo.png" alt="Blitz" width="160">

# CSR en OOP

Deze pagina legt uit hoe de code in elkaar zit en welke afspraken daarbij horen. Je hoeft het niet in één keer te onthouden. Kom hier terug zodra je twijfelt waar iets hoort.

## Waarom lagen?

Je zou een hele API in één bestand kunnen schrijven. Dat werkt, tot het groeit. Dan staan HTTP, regels en queries door elkaar, en raakt elke wijziging alles.

Daarom splitsen we de code op in drie lagen met elk één taak. Dat heet het **Controller-Service-Repository-patroon** (CSR):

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

## Wat hoort waar?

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

## Hoe het eruitziet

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

## OOP-afspraken

- **Elke controller, service en repository is een class.** Losse functies met logica horen hier niet thuis.
- **Dependencies komen binnen via de constructor.** Een service maakt zijn repository niet zelf aan, maar krijgt die mee. Dat heet *dependency injection*. In `main.py` worden alle objecten gemaakt en aan elkaar gekoppeld.
- **Eén verantwoordelijkheid per class.** `MovieService` gaat over films. Heeft die iets van genres nodig, dan krijgt die een tweede repository mee.
- **Gedeelde code gaat naar een basisclass.** In [laag 3](opdrachten/laag-3-series.md) maak je een `BaseRepository`, zodat `MovieRepository` en `SeriesRepository` niet dezelfde code bevatten. Dat is overerving.
- **Fouten zijn eigen classes.** `NotFoundError` en `ConflictError` erven van `AppError`. De service gooit ze, en `main.py` vertaalt ze naar een statuscode. Daardoor hoeft de service niets van HTTP te weten.
- **Attributen die alleen de class zelf gebruikt, beginnen met `_`**, zoals `self._repository`. Dat is de Python-manier om te zeggen: dit is intern.

## Regels voor Peewee met FastAPI

Peewee is synchroon en bewaart zijn verbinding per thread. FastAPI verdeelt werk over meerdere threads. Daarom gelden deze vier regels. Ze staan ook in de [Peewee-docs](https://docs.peewee-orm.com/en/latest/peewee/framework_integration.html).

1. **Gebruik `def`, nooit `async def`.** FastAPI voert een `def`-functie uit in een aparte thread, zodat Peewee veilig werkt.
2. **Open de verbinding met `with db:` in de service.** Dat opent de verbinding, start een transactie en sluit alles weer af. Gaat er iets mis, dan wordt alles teruggedraaid. Doe dit niet met een `yield`-dependency: het begin en einde daarvan kunnen op verschillende threads terechtkomen.
3. **Repositories geven lijsten terug, geen losse queries.** Schrijf `list(Movie.select())`. Een query voert Peewee pas uit als je erdoorheen loopt, en dan moet de verbinding nog open zijn.
4. **Modellen verlaten de service niet.** Zet ze binnen het `with db:`-blok om naar een schema. Relaties haalt Peewee namelijk pas op als je ze gebruikt. Na het blok is de verbinding al dicht.

## Naamgeving

| Wat | Voorbeeld |
|---|---|
| Bestanden | `movie_repository.py` |
| Classes | `MovieRepository` |
| Methodes en variabelen | `get_by_id`, `release_year` |
| URL's | Meervoud en kleine letters: `/movies`, `/movies/{id}` |
| Schema's | `MovieCreate`, `MovieUpdate`, `MovieResponse` |
| Namen in code en commits | Engels |
| Foutmeldingen en commentaar | Nederlands |

## Bronnen

- [FastAPI: Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [Peewee: Framework Integration](https://docs.peewee-orm.com/en/latest/peewee/framework_integration.html)
- [Pydantic: Models](https://docs.pydantic.dev/latest/concepts/models/)
