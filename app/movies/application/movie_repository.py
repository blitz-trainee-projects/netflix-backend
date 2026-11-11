from abc import ABC, abstractmethod

from app.movies.domain.movie import Movie


class MovieRepository(ABC):
    """Wat de kern nodig heeft om met films te werken. Kern weet niet hoe dat gebeurt."""

    @abstractmethod
    def list_all(self) -> list[Movie]: ...

    @abstractmethod
    def get_by_id(self, movie_id: int) -> Movie | None: ...

    @abstractmethod
    def create(self, movie_details: DTO) -> Movie: ...
        #maakt een movie entity, maar met welke input

    @abstractmethod
    def update(self, movie_details: DTO, movie_id: int): ...

    @abstractmethod
    def delete(self, movie_id): ...

