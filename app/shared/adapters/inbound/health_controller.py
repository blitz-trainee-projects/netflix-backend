from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.shared.application.database_health import DatabaseHealth


class HealthController:
    """Twee health-endpoints. Azure gebruikt ze om te zien of de app nog leeft en of hij werkt."""

    def __init__(self, database_health: DatabaseHealth):
        self._database_health = database_health
        self.router = APIRouter(prefix="/health", tags=["health"])

        # live: 200 zolang het proces draait. Die raakt de database niet aan.
        self.router.add_api_route("/live", self.live, methods=["GET"])
        # ready: 200 als de database bereikbaar is, anders 503.
        self.router.add_api_route("/ready", self.ready, methods=["GET"], response_model=None)

    def live(self) -> dict:
        return {"status": "ok"}

    def ready(self) -> dict | JSONResponse:
        if self._database_health.is_reachable():
            return {"status": "ok"}
        # Vaste tekst, zonder foutdetails van de database.
        return JSONResponse(status_code=503, content={"status": "database niet bereikbaar"})
