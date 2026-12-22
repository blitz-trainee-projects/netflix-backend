import logging

from app.database import db
from app.shared.application.database_health import DatabaseHealth

logger = logging.getLogger(__name__)


class PeeweeDatabaseHealth(DatabaseHealth):
    """Adapter: stuurt een kleine vraag (SELECT 1) naar de database."""

    def is_reachable(self) -> bool:
        # Is de verbinding nog niet open, dan openen we hem voor deze check en sluiten we hem daarna weer.
        was_closed = db.is_closed()
        try:
            if was_closed:
                db.connect()
            db.execute_sql("SELECT 1")
            return True
        except Exception as error:
            # Alleen de soort fout loggen. De tekst van de fout kan details van de verbinding bevatten.
            logger.warning("Database niet bereikbaar: %s", type(error).__name__)
            return False
        finally:
            if was_closed and not db.is_closed():
                db.close()
