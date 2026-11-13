from app.movies.application.movie_dtos import MovieInput
from app.movies.application.movie_dtos import MovieOutput

from app.movies.adapters.inbound.movie_schemas import MovieResponse
from app.movies.adapters.inbound.movie_schemas import MovieCreate
from app.movies.adapters.inbound.movie_schemas import MovieUpdate

class MovieSchemaMapper:
    """Zet pydantic schema om in DTO, en andersom."""

    @staticmethod
    def to_input(schema: MovieCreate | MovieUpdate) -> MovieInput:
        return MovieInput(title=schema.title,
                          description=schema.description,
                          release_year=schema.release_year,
                          duration_minutes=schema.duration_minutes,
                          minimum_age=schema.minimum_age
                          )

    @staticmethod
    def to_response(output: MovieOutput) -> MovieResponse:
        return MovieResponse(id=output.id,
                            title=output.title,
                            description=output.description,
                            release_year=output.release_year,
                            duration_minutes=output.duration_minutes,
                            minimum_age=output.minimum_age
                            )