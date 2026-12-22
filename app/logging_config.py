import json
import logging
import sys
from contextvars import ContextVar
from datetime import datetime, timezone

from asgi_correlation_id import CorrelationIdFilter

# Velden die de request-logger meegeeft via extra=..., en die we ook in de JSON zetten.
EXTRA_FIELDS = ("method", "path", "status_code", "duration_ms")

# Het IP-adres van het huidige request. De RequestLogMiddleware zet het, en ClientIpFilter zet het op elke logregel.
client_ip_var: ContextVar[str | None] = ContextVar("client_ip", default=None)


class ClientIpFilter(logging.Filter):
    """Zet het IP-adres van het huidige request op elke logregel. Buiten een request is het None."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.client_ip = client_ip_var.get()
        return True


class JsonFormatter(logging.Formatter):
    """Maakt van elke logregel één regel JSON. Zo kan Azure of een ander hulpmiddel de regels lezen."""

    def format(self, record: logging.LogRecord) -> str:
        data = {
            "time": datetime.fromtimestamp(record.created, tz=timezone.utc).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
            # De CorrelationIdFilter zet het id op het record. Buiten een request is het None.
            "request_id": getattr(record, "correlation_id", None),
            "client_ip": getattr(record, "client_ip", None),
        }
        for field in EXTRA_FIELDS:
            if hasattr(record, field):
                data[field] = getattr(record, field)
        if record.exc_info:
            data["exception"] = self.formatException(record.exc_info)
        # ensure_ascii=False houdt Nederlandse tekens leesbaar. default=str voorkomt een crash bij een vreemd type.
        return json.dumps(data, ensure_ascii=False, default=str)


def setup_logging() -> None:
    """Zet alle logging om naar JSON op stdout. Draai dit één keer, bij het starten van de app."""
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    # Het filter zet het request-id op elke regel, ook op regels van andere loggers.
    handler.addFilter(CorrelationIdFilter())
    handler.addFilter(ClientIpFilter())

    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(logging.INFO)

    # Uvicorn heeft zijn eigen (niet-JSON) handlers. Die halen we weg, zodat alles via onze handler loopt.
    for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        uvicorn_logger = logging.getLogger(name)
        uvicorn_logger.handlers = []
        uvicorn_logger.propagate = True
    # Uvicorn's eigen toegangsregel is niet nodig: onze request-regel vervangt die.
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
