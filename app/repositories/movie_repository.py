from decimal import Decimal

from app.models.movie import Movie


class MovieRepository:
    """Alle queries op abonnementen. Hier staan geen regels en geen HTTP."""

    def list_all(self) -> list[Movie]:
        return list(Movie.select().order_by(Movie.id))

    def get_by_id(self, movie_id: int) -> Movie | None:
        return Movie.get_or_none(Movie.id == movie_id)

    def create(self, title: str, description: str|None, release_year: int, duration_minutes: int, minimum_age: int) -> Movie:
        return Movie.create(
            title=title,
            description=description,
            release_year=release_year,
            duration_minutes=duration_minutes,
            minimum_age =minimum_age,
        )

    def update(self,movie_id: int, new_title: str, new_description: str|None, new_release_year: int, new_duration_minutes: int, new_minimum_age: int):
        return Movie.update(title=new_title,description=new_description,release_year=new_release_year,duration_minutes=new_duration_minutes,minimum_age =new_minimum_age
                            ).where(Movie.id == movie_id)
        #gebruik .where om juiste rij te vinden. pas alles aan behalve ID #normaal zou je ook deel kunnen wijzigen, maar staat niet in opdracht

    def delete(self,movie_id: int):
        return Movie.delete_by_id(movie_id)