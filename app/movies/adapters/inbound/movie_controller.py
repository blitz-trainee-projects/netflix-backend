#from time import sleep
from fastapi import APIRouter, Depends, Request, Response
from slowapi import Limiter

from app.shared.adapters.inbound.api_key_guard import ApiKeyGuard
from app.movies.adapters.inbound.movie_schemas import MovieResponse
from app.movies.adapters.inbound.movie_schemas import MovieCreate
from app.movies.adapters.inbound.movie_schemas import MovieUpdate
from app.movies.application.movie_dtos import MovieInput
from app.movies.application.movie_dtos import MovieOutput

from app.movies.adapters.inbound.movie_schema_mapper import MovieSchemaMapper
from app.movies.application.movie_service import MovieService


class MovieController:
    """De HTTP-kant van abonnementen. Hier staan geen regels en geen queries."""

    def __init__(self, service: MovieService, api_key_guard: ApiKeyGuard, limiter: Limiter):
        self._service = service
        self.router = APIRouter(prefix="/movies", tags=["movies"])

        #maak 5 paden
        self.router.add_api_route("", self.list_movies, methods=["GET"], response_model=list[MovieResponse])
        self.router.add_api_route("/{movie_id}", self.get_movie, methods=["GET"], response_model=MovieResponse)

        # POST is maximaal 10 keer per minuut per IP-adres. Daarboven antwoordt de app met 429.
        self.router.add_api_route("", limiter.limit("10/minute")(self.make_movie), methods=["POST"], response_model =MovieResponse, status_code=201)
        # PUT en DELETE vragen een geldige X-API-Key. GET en POST blijven open.
        self.router.add_api_route("/{movie_id}", self.update_movie, methods=["PUT"], dependencies=[Depends(api_key_guard)])
        self.router.add_api_route("/{movie_id}", self.delete_movie, methods=["DELETE"], status_code=204, dependencies=[Depends(api_key_guard)])

    # Gebruik `def` en geen `async def`. Zie docs/csr-en-oop.md.
    def list_movies(self, response: Response) -> list[MovieResponse]:
        # Stuur de header mee: de browser bewaart deze lijst 30 seconden zelf (HTTP-cache, een tweede cache naast die in de backend).
        response.headers["Cache-Control"] = "max-age=30"
        #sleep(10)
        return [MovieSchemaMapper.to_response(movie) for movie in self._service.list_movies()]

    def get_movie(self, movie_id: int) -> MovieResponse:
        return MovieSchemaMapper.to_response(self._service.get_movie(movie_id))

    # SlowAPI heeft de request nodig om het IP-adres te bepalen. Deze methode gebruikt hem zelf niet.
    def make_movie(self, request: Request, movie_details: MovieCreate) -> MovieResponse:
        movie_details = MovieSchemaMapper.to_input(movie_details)
        return MovieSchemaMapper.to_response(self._service.make_movie(movie_details))

    def update_movie(self, movie_details: MovieUpdate, movie_id: int) -> None:
        movie_details = MovieSchemaMapper.to_input(movie_details)
        self._service.update_movie(movie_details, movie_id)

    def delete_movie(self,movie_id: int) -> None:
        self._service.delete_movie(movie_id)
