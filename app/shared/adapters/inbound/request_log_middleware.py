import logging
import time

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from app.logging_config import client_ip_var

# Deze logger schrijft de ene regel per request. Het request-id en het IP-adres komen er automatisch bij (zie logging_config.py).
request_logger = logging.getLogger("app.request")


# Starlette eist dat een middleware `async def` is. Dat is de enige uitzondering op de regel
# "gebruik def" uit CLAUDE.md: de middleware zelf doet geen database-werk, alleen tijd meten en loggen.
class RequestLogMiddleware(BaseHTTPMiddleware):
    """Logt na elk request één regel met methode, pad, statuscode en duur in milliseconden."""

    async def dispatch(self, request: Request, call_next) -> Response:
        start = time.perf_counter()
        # Zet het IP-adres voor dit request, zodat elke logregel dat meekrijgt. Na afloop maken we het weer leeg.
        token = client_ip_var.set(request.client.host if request.client else None)
        try:
            try:
                response = await call_next(request)
            except Exception:
                # Een onverwachte fout: log die met traceback, en geef de fout daarna door aan FastAPI.
                duration_ms = (time.perf_counter() - start) * 1000
                request_logger.exception(
                    "Request mislukt",
                    extra={"method": request.method, "path": request.url.path,
                           "status_code": 500, "duration_ms": round(duration_ms, 2)},
                )
                raise

            duration_ms = (time.perf_counter() - start) * 1000
            # Alleen methode en pad. Geen query string, headers of body, want die kunnen gevoelige gegevens bevatten.
            request_logger.info(
                "Request afgehandeld",
                extra={"method": request.method, "path": request.url.path,
                       "status_code": response.status_code, "duration_ms": round(duration_ms, 2)},
            )
            return response
        finally:
            client_ip_var.reset(token)
