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
        row = MovieModel.get_or_none(MovieModel.id == movie_id)
        if row is None:
            return None
        return MovieModelMapper.to_entity(row, movie_id)

    def create(self, movie: DomainMovie) -> DomainMovie:
        ## Maak een random ID van 6 cijfers aan
        movie_id = randint(100000,999999)
        newMovie :MovieModel = MovieModel.create(
            id=movie_id,
            title=movie.title,
            description=movie.description,
            release_year=movie.release_year,
            duration_minutes=movie.duration_minutes,
            minimum_age=movie.minimum_age
        )
        return MovieModelMapper.to_entity(newMovie, movie_id)


    def update(self, movie: DomainMovie, movie_id: int):
        row: MovieModel = MovieModel.get_by_id(movie_id)
        # Mag je hier error gooien voor ID die niet bestaat?
        row.title = movie.title
        row.description = movie.description
        row.release_year = movie.release_year
        row.duration_minutes = movie.duration_minutes
        row.minimum_age = movie.minimum_age
        row.save()

    def delete(self, movie_id: int):
        row: MovieModel = MovieModel.get_by_id(movie_id)
        row.delete_by_id(movie_id)