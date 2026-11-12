from app.movies.application.movie_dtos import MovieInput
from app.movies.application.movie_dtos import MovieOutput

from app.movies.adapters.inbound.movie_schemas import MovieResponse
from app.movies.adapters.inbound.movie_schemas import MovieCreate
from app.movies.adapters.inbound.movie_schemas import MovieUpdate

class MovieSchemaMapper:
    """Zet pydantic schema om in DTO, en andersom."""

    @staticmethod
    def to_input(schema: MovieCreate | MovieUpdate) -> MovieInput:
        pass

    @staticmethod
    def to_response(output: MovieOutput) -> MovieResponse:
        pass