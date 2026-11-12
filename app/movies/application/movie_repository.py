from abc import ABC, abstractmethod

from app.movies.domain.movie import Movie


class MovieRepository(ABC):
    """Wat de kern nodig heeft om met films te werken. Kern weet niet hoe dat gebeurt."""

    @abstractmethod
    def list_all(self) -> list[Movie]: ...

    @abstractmethod
    def get_by_id(self, movie_id: int) -> Movie | None: ...

    @abstractmethod
    def create(self, movie: Movie) -> Movie: ...

    @abstractmethod
    def update(self, movie: Movie, movie_id: int) -> None: ...

    @abstractmethod
    def delete(self, movie_id) -> None: ...

