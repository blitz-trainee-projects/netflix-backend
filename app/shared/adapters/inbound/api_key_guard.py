import logging
import secrets

from fastapi import HTTPException, Request, Security
from fastapi.security import APIKeyHeader

logger = logging.getLogger(__name__)

# Leest de header X-API-Key. auto_error=False: dan geven wij zelf een 401 terug, met onze eigen melding.
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


class ApiKeyGuard:
    """Controleert de header X-API-Key. Een FastAPI-dependency: gebruik hem met Depends(...)."""

    def __init__(self, api_key: str):
        self._api_key = api_key

    def __call__(self, request: Request, key: str | None = Security(api_key_header)) -> None:
        # compare_digest vergelijkt in vaste tijd, zodat een aanvaller de key niet stukje bij beetje kan raden.
        if key is None:
            self._refuse(request, "ontbrekend")
        if not secrets.compare_digest(key.encode(), self._api_key.encode()):
            self._refuse(request, "ongeldig")

    def _refuse(self, request: Request, reason: str) -> None:
        # Log alleen de reden, methode en pad. De key zelf (ook niet een deel ervan) komt nooit in de log.
        logger.warning(
            "API-key geweigerd: %s",
            reason,
            extra={"method": request.method, "path": request.url.path, "status_code": 401},
        )
        raise HTTPException(status_code=401, detail="Ongeldige of ontbrekende API-key")
