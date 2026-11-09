from decimal import Decimal

from dns.name import empty

from app.database import db
from app.exceptions import NotFoundError
from app.repositories.movie_repository import MovieRepository
from app.schemas.movie_schema import MovieResponse

from app.schemas.moviecreate import MovieCreate
from app.schemas.movieupdate import MovieUpdate


#DEFAULT_MOVIES = [
#    ("Life of Brian",None,1997,94,6),
#    ("Holy Grail",None,1995,94,12)
#]


class MovieService:
    """De regels rond abonnementen. Hier staan geen queries en geen HTTP."""

    def __init__(self, repository: MovieRepository):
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
            #self._repository.update(movie_details, movie_id)
            movie = self._repository.get_by_id(movie_id)
            movie.title = movie_details.title
            movie.description = movie_details.description,
            movie.release_year = movie_details.release_year,
            movie.duration_minutes = movie_details.duration_minutes,
            movie.minimum_age = movie_details.minimum_age
            movie.save() #werkt niet als none -> bouw error handeling in

            #movie.update(
            #    title=movie_details.title,
            #    description=movie_details.description,
            #    release_year=movie_details.release_year,
            #    duration_minutes=movie_details.duration_minutes,
            #    minimum_age=movie_details.minimum_age)

    def delete_movie(self, movie_id: int) -> None:
        with db:
            movie = self._repository.get_by_id(movie_id)
            movie.delete_by_id(movie_id)
            #do something to give useful HTTP if movie does not exist


    #def seed_default_plans(self) -> None:
    #    """Vult de tabel bij de eerste start. Daarna doet deze methode niets meer."""
    #    with db:
    #        if self._repository.is_empty():
    #            for name, monthly_price, max_profiles in DEFAULT_PLANS:
    #                self._repository.create(name, monthly_price, max_profiles)
