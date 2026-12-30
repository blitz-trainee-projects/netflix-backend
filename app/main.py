from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from asgi_correlation_id import CorrelationIdMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.controllers.plan_controller import PlanController
from app.database import db
from app.shared.adapters import peewee_unit_of_work
from app.shared.domain.errors import NotFoundError
from app.shared.domain.errors import BusinessRuleError #nieuw in hexa
from app.models.subscription_plan import SubscriptionPlan
from app.repositories.plan_repository import PlanRepository
from app.services.plan_service import PlanService

#nieuwe imports van laag 2 en hoger
from app.movies.adapters.outbound.movie_model import MovieModel
from app.movies.application.movie_service import MovieService
from app.movies.adapters.inbound.movie_controller import MovieController

from app.movies.adapters.outbound.peewee_movie_repository import PeeweeMovieRepository
from app.movies.adapters.outbound.cached_movie_repository import CachedMovieRepository
from app.shared.adapters.peewee_unit_of_work import PeeWeeUnitOfWork
from app.shared.adapters.inbound.api_key_guard import ApiKeyGuard
from app.shared.adapters.inbound.request_log_middleware import RequestLogMiddleware
from app.logging_config import setup_logging
from app.shared.adapters.inbound.health_controller import HealthController
from app.shared.adapters.outbound.peewee_database_health import PeeweeDatabaseHealth
from app.config import settings

# Alle tabellen die bij het starten worden aangemaakt. Nieuwe modellen zet je hierbij.
TABLES = [SubscriptionPlan,MovieModel]

# Hier worden alle objecten gemaakt en aan elkaar gekoppeld (dependency injection).
plan_repository = PlanRepository()
plan_service = PlanService(plan_repository)
plan_controller = PlanController(plan_service)

#adapters
peewee_movie_repository = PeeweeMovieRepository()
peewee_unit_of_work = PeeWeeUnitOfWork()

#cache rond de repository: de service ziet alleen de port MovieRepository
movie_repository = CachedMovieRepository(peewee_movie_repository, ttl_seconds=30)

movie_service = MovieService(movie_repository, peewee_unit_of_work) #geeft adapters mee
# Rate limit: telt per IP-adres, in het geheugen van deze ene app (zie opdracht 6.7).
limiter = Limiter(key_func=get_remote_address)

movie_controller = MovieController(movie_service, ApiKeyGuard(settings.api_key), limiter)

# Health-endpoints voor Azure: /health/live en /health/ready.
health_controller = HealthController(PeeweeDatabaseHealth())


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Draait één keer bij het starten van de app."""
    with db:
        db.create_tables(TABLES)
    plan_service.seed_default_plans()
    yield

# Alle logregels worden JSON op stdout. Dit moet vóór de app-regels hieronder gebeuren.
setup_logging()

app = FastAPI(title="Netflix API", lifespan=lifespan)

# SlowAPI heeft de limiter nodig op de app, en een handler die de fout 429 teruggeeft.
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Let op de volgorde: de middleware die je later toevoegt, zit het dichtst bij de request.
# RequestLogMiddleware staat binnenin, zodat het request-id al klaarstaat als hij logt.
app.add_middleware(RequestLogMiddleware)
# Neemt X-Request-ID over uit de header, of maakt er een. Het id komt terug in de response.
app.add_middleware(CorrelationIdMiddleware, header_name="X-Request-ID")

# Alleen de frontend (uit .env) mag de API aanroepen. Browsers blokkeren anders verzoeken van een andere origin.
# expose_headers zorgt dat de frontend de X-Request-ID uit de response kan lezen.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "X-API-Key"],
    expose_headers=["X-Request-ID"],
)
app.include_router(plan_controller.router)
app.include_router(movie_controller.router)
app.include_router(health_controller.router)

# Hier worden eigen fouten vertaald naar HTTP, zodat de service daar niets van hoeft te weten.
@app.exception_handler(NotFoundError)
def handle_not_found(request: Request, error: NotFoundError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(error)})

@app.exception_handler(NotFoundError) #not sure how implementation works -> check
def rule_broken(request: Request, error: BusinessRuleError) -> JSONResponse:
    return JSONResponse(status_code=422, content={"detail": str(error)})