from decimal import Decimal

from app.models.movie import Movie
from app.schemas.moviecreate import MovieCreate
from app.schemas.movieupdate import MovieUpdate


class MovieRepository:
    """Alle queries op abonnementen. Hier staan geen regels en geen HTTP."""

    def list_all(self) -> list[Movie]:
        return list(Movie.select().order_by(Movie.id))

    def get_by_id(self, movie_id: int) -> Movie | None:
        return Movie.get_or_none(Movie.id == movie_id)

    def create(self, movie_details: MovieCreate) -> Movie:
        return Movie.create(
            title=movie_details.title,
            description=movie_details.description,
            release_year=movie_details.release_year,
            duration_minutes=movie_details.duration_minutes,
            minimum_age = movie_details.minimum_age,
        )

    def update(self,movie_details: MovieUpdate):
        return Movie.update(title=movie_details.title,
                            description=movie_details.new_description,
                            release_year=movie_details.new_release_year,
                            duration_minutes=movie_details.new_duration_minutes,
                            minimum_age =movie_details.new_minimum_age
                            ).where(Movie.title == movie_details.title)
        #gebruik .where om juiste rij te vinden. pas alles aan behalve ID #normaal zou je ook deel kunnen wijzigen, maar staat niet in opdracht

    def delete(self,movie_id: int):
        return Movie.delete_by_id(movie_id)