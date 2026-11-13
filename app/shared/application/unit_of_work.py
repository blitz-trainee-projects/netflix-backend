from abc import ABC, abstractmethod

class UnitOfWork(ABC):
    """Port voor openen verbinding. Kern weet niet hoe methodes uitgevoerd worden."""

    @abstractmethod
    def __enter__(self) -> "UnitOfWork": ...

    @abstractmethod
    def __exit__(self, exc_type, exc_value, traceback) -> None: ...
