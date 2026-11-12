from app.movies.adapters.outbound.movie_model import MovieModel

#from app.schemas.moviecreate import MovieCreate
#from app.movies.adapters.inbound.movie_schemas import MovieCreate

from app.movies.application.movie_repository import MovieRepository ##erven, niet importeren
from app.movies.domain.movie import Movie

##gebruik MovieModel om te communiceren met de db. Zet Movie om in model, en zet weer terug voordat je teruggeeft aan port

class PeeweeMovieRepository(MovieRepository):
    """Alle queries op films. Hier staan geen regels en geen HTTP."""

    def list_all(self) -> list[Movie]:
        ## zet Movie om in MovieModel (maak hier ook een ID), en daarna weer terug
        ## Hoe verander je MovieModel in Movie
        return list(Movie.select().order_by(Movie.id))

    def get_by_id(self, movie_id: int) -> Movie | None:
        return Movie.get_or_none(Movie.id == movie_id)

    def create(self, movie_details: MovieCreate) -> Movie:
        return Movie.create(
            title=movie_details.title,
            description=movie_details.description,
            release_year=movie_details.release_year,
            duration_minutes=movie_details.duration_minutes,
            minimum_age=movie_details.minimum_age
        )

    def update(self,movie: Movie ,movie_details: MovieCreate):
        movie.title = movie_details.title
        movie.description = movie_details.description
        movie.release_year = movie_details.release_year
        movie.duration_minutes = movie_details.duration_minutes
        movie.minimum_age = movie_details.minimum_age
        movie.save()

    def delete(self, movie: Movie):
        movie.delete_by_id(movie.id)