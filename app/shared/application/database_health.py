from abc import ABC, abstractmethod


class DatabaseHealth(ABC):
    """Port: kan de app de database bereiken? De kern weet niet hoe dat gebeurt."""

    @abstractmethod
    def is_reachable(self) -> bool: ...
