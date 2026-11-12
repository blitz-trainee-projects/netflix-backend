from app.movies.domain.domain_movie import DomainMovie
from app.movies.application.movie_dtos import MovieInput
from app.movies.application.movie_dtos import MovieOutput

class MovieDTOMapper:
    """Zet Movie entiteit om in DTO, en andersom."""

    @staticmethod
    def to_entity(data: MovieInput, movie_id: int | None = None) -> DomainMovie:
        return DomainMovie(id=movie_id,
                           title=data.title,
                           description=data.description,
                           release_year=data.release_year,
                           duration_minutes=data.duration_minutes,
                           minimum_age=data.minimum_age
                           )

    @staticmethod
    def to_output(movie: DomainMovie) -> MovieOutput:
        return MovieOutput(id=movie.id,
                           title=movie.title,
                           description=movie.description,
                           release_year=movie.release_year,
                           duration_minutes=movie.duration_minutes,
                           minimum_age=movie.minimum_age
                           )
