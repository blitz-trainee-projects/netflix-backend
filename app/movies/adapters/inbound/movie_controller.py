from fastapi import APIRouter

#from app.schemas.movie_schema import MovieResponse
#from app.schemas.moviecreate import MovieCreate
#from app.schemas.movieupdate import MovieUpdate
from app.movies.adapters.inbound.movie_schemas import MovieResponse
from app.movies.adapters.inbound.movie_schemas import MovieCreate
from app.movies.adapters.inbound.movie_schemas import MovieUpdate

from app.movies.application.movie_service import MovieService


class MovieController:
    """De HTTP-kant van abonnementen. Hier staan geen regels en geen queries."""

    def __init__(self, service: MovieService):
        self._service = service
        self.router = APIRouter(prefix="/movies", tags=["movies"])

        #maak 5 paden
        self.router.add_api_route("", self.list_movies, methods=["GET"], response_model=list[MovieResponse])
        self.router.add_api_route("/{movie_id}", self.get_movie, methods=["GET"], response_model=MovieResponse)

        self.router.add_api_route("", self.make_movie, methods=["POST"], response_model =MovieResponse, status_code=201)
        self.router.add_api_route("/{movie_id}", self.update_movie, methods=["PUT"])
        self.router.add_api_route("/{movie_id}", self.delete_movie, methods=["DELETE"], status_code=204)

    # Gebruik `def` en geen `async def`. Zie docs/csr-en-oop.md.
    def list_movies(self) -> list[MovieResponse]:
        return self._service.list_movies()

    def get_movie(self, movie_id: int) -> MovieResponse:
        return self._service.get_movie(movie_id)

    def make_movie(self,movie_details: MovieCreate) -> MovieResponse:
        ## zet hier schema om in DTO
        return self._service.make_movie(movie_details) #maak schema van DTO

    def update_movie(self, movie_details: MovieUpdate, movie_id: int) -> None:
        self._service.update_movie(movie_details, movie_id)

    def delete_movie(self,movie_id: int) -> None:
        self._service.delete_movie(movie_id)
