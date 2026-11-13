from app.shared.application.unit_of_work import UnitOfWork
from app.database import db

class PeeWeeUnitOfWork(UnitOfWork):
    """Adapter voor Unit of work."""

    def __enter__(self) -> "UnitOfWork":
        db.__enter__()

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        db.__exit__(exc_type, exc_value, traceback)