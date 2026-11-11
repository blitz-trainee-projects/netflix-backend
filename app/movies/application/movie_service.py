from app.database import db
from app.shared.domain.errors import NotFoundError
from app.movies.adapters.outbound.movie_model import Movie

#from app.movies.adapters.outbound.peewee_movie_repository import PeeweeMovieRepository
from app.movies.application.movie_repository import MovieRepository

#from app.schemas.movie_schema import MovieResponse
from app.movies.adapters.inbound.movie_schemas import MovieResponse

#from app.schemas.moviecreate import MovieCreate
#from app.schemas.movieupdate import MovieUpdate
from app.movies.adapters.inbound.movie_schemas import MovieCreate #nieuwe plek van schemas
from app.movies.adapters.inbound.movie_schemas import MovieUpdate

class MovieService:
    """De regels rond abonnementen. Hier staan geen queries en geen HTTP."""

    def __init__(self, repository: MovieRepository): ##krijgt nu port binnen, maar code nog niet aangepast om hiermee om te gaan
        self._repository = repository

    def list_movies(self) -> list[MovieResponse]:
        # `with db:` opent de verbinding, start een transactie en sluit alles weer af.
        with db:
            movies = self._repository.list_all()
            return [MovieResponse.model_validate(movie) for movie in movies]

    def get_movie(self, movie_id: int) -> MovieResponse:
        with db:
            movie = self._repository.get_by_id(movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            return MovieResponse.model_validate(movie) #zet model om in schema van type MovieResponse

    def make_movie(self,movie_details: MovieCreate ) -> MovieResponse:
        with db:
            movie = self._repository.create(movie_details)
            # eigenlijk moet ik hierboven niet movie_details meegeven, omdat het nog een schema is.
            return MovieResponse.model_validate(movie)

    def update_movie(self,movie_details: MovieUpdate, movie_id: int) -> None:
        with db:
            movie = Movie.get_or_none(Movie.id == movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            self._repository.update(movie, movie_details)

    def delete_movie(self, movie_id: int) -> None:
        with db:
            movie = Movie.get_or_none(Movie.id == movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            self._repository.delete(movie)
            #do something to give useful HTTP if movie does not exist