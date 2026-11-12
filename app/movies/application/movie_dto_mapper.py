from app.movies.domain.domain_movie import DomainMovie
from app.movies.application.movie_dtos import MovieInput
from app.movies.application.movie_dtos import MovieOutput

class MovieDTOMapper:
    """Zet Movie entiteit om in DTO, en andersom."""

    @staticmethod
    def to_entity(data: MovieInput, movie_id: int | None = None) -> DomainMovie:
        pass

    @staticmethod
    def to_output(movie: DomainMovie) -> MovieOutput:
        pass
