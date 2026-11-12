from peewee import Model

from app.movies.adapters.outbound.movie_model import MovieModel

from app.movies.application.movie_repository import MovieRepository ##erven, niet importeren
from app.movies.domain.domain_movie import DomainMovie
from app.movies.adapters.outbound.movie_model_mapper import MovieModelMapper

from random import randint

class PeeweeMovieRepository(MovieRepository):
    """Alle queries op films. Hier staan geen regels en geen HTTP."""

    def list_all(self) -> list[DomainMovie]:
        allMovies :list[MovieModel] = list(MovieModel.select().order_by(MovieModel.id))
        return [MovieModelMapper.to_entity(movie, movie.id) for movie in allMovies]

    def get_by_id(self, movie_id: int) -> DomainMovie | None:
        row :MovieModel = MovieModel.get_by_id(movie_id)
        return MovieModelMapper.to_entity(row, movie_id)

    def create(self, movie: DomainMovie) -> DomainMovie:
        #create kan ook door DomainMovie instance om te zetten in MovieModel met mapper, maar onderstaande is simpeler
        newMovie :MovieModel = MovieModel.create(
            title=DomainMovie.title,
            description=DomainMovie.description,
            release_year=DomainMovie.release_year,
            duration_minutes=DomainMovie.duration_minutes,
            minimum_age=DomainMovie.minimum_age
        )
        #maak een ID aan ##vraag na of dit is wat bedoeld werd
        movie_id = randint(100000,999999)
        return MovieModelMapper.to_entity(newMovie, movie_id)


    def update(self, movie: DomainMovie, movie_id: int):
        row: MovieModel = MovieModel.get_by_id(movie_id)
        row.title = movie.title
        row.description = movie.description
        row.release_year = movie.release_year
        row.duration_minutes = movie.duration_minutes
        row.minimum_age = movie.minimum_age
        row.save()

    def delete(self, movie_id: int):
        row: MovieModel = MovieModel.get_by_id(movie_id)
        row.delete_by_id(movie_id)