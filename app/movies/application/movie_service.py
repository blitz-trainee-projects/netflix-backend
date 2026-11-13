from app.shared.domain.errors import NotFoundError
from app.movies.domain.domain_movie import DomainMovie

from app.movies.application.movie_dtos import MovieInput
from app.movies.application.movie_dtos import MovieOutput
from app.movies.application.movie_dto_mapper import MovieDTOMapper

#ports
from app.movies.application.movie_repository import MovieRepository
from app.shared.application.unit_of_work import UnitOfWork


class MovieService:
    """De regels rond abonnementen. Hier staan geen queries en geen HTTP."""

    def __init__(self, repository: MovieRepository, uow: UnitOfWork):
        self._repository = repository
        self._uow = uow

    def list_movies(self) -> list[MovieOutput]:
        # `self._uow` opent de verbinding, start een transactie en sluit alles weer af.
        with self._uow:
            movies :list[DomainMovie] = self._repository.list_all()
            return [MovieDTOMapper.to_output(movie) for movie in movies]

    def get_movie(self, movie_id: int) -> MovieOutput:
        with self._uow:
            movie :DomainMovie|None = self._repository.get_by_id(movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            return MovieDTOMapper.to_output(movie)

    def make_movie(self,movie_details: MovieInput ) -> MovieOutput:
        with self._uow:
            movie_details: DomainMovie = MovieDTOMapper.to_entity(movie_details, None) ## maak hier een nieuwe film aan, ID wordt toegeschreven in repository
            movie = self._repository.create(movie_details)
            return MovieDTOMapper.to_output(movie)

    def update_movie(self,movie_details: MovieInput, movie_id: int) -> None:
        with self._uow:
            # Check of de ID bestaat
            movie: DomainMovie | None = self._repository.get_by_id(movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")

            new_movie_details :DomainMovie = MovieDTOMapper.to_entity(movie_details, movie_id)
            self._repository.update(new_movie_details, movie_id)

    def delete_movie(self, movie_id: int) -> None:
        with self._uow:
            movie: DomainMovie | None = self._repository.get_by_id(movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            self._repository.delete(movie_id)