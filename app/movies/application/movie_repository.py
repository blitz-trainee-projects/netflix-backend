from abc import ABC, abstractmethod

from app.movies.domain.domain_movie import DomainMovie


class MovieRepository(ABC):
    """Wat de kern nodig heeft om met films te werken. Kern weet niet hoe dat gebeurt."""

    @abstractmethod
    def list_all(self) -> list[DomainMovie]: ...

    @abstractmethod
    def get_by_id(self, movie_id: int) -> DomainMovie | None: ...

    @abstractmethod
    def create(self, movie: DomainMovie) -> DomainMovie: ...

    @abstractmethod
    def update(self, movie: DomainMovie, movie_id: int) -> None: ...

    @abstractmethod
    def delete(self, movie_id) -> None: ...

