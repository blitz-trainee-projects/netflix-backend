from app.shared.domain.errors import NotFoundError
#from app.movies.adapters.outbound.movie_model import MovieModel
from app.movies.domain.domain_movie import DomainMovie

#from app.movies.adapters.inbound.movie_schemas import MovieResponse
#from app.movies.adapters.inbound.movie_schemas import MovieCreate
#from app.movies.adapters.inbound.movie_schemas import MovieUpdate

from app.movies.application.movie_dtos import MovieInput
from app.movies.application.movie_dtos import MovieOutput
from app.movies.application.movie_dto_mapper import MovieDTOMapper

#ports
from app.movies.application.movie_repository import MovieRepository
from app.database import db


class MovieService:
    """De regels rond abonnementen. Hier staan geen queries en geen HTTP."""

    def __init__(self, repository: MovieRepository): ##krijgt nu port binnen, maar code nog niet aangepast om hiermee om te gaan
        self._repository = repository
        #self.uow

    def list_movies(self) -> list[MovieOutput]:
        # `with db:` opent de verbinding, start een transactie en sluit alles weer af.
        with db:
            movies :list[DomainMovie] = self._repository.list_all()
            return [MovieDTOMapper.to_output(movie) for movie in movies]
            ## Valideren gebeurt nu niet meer, is dat een probleem? ## Service mag geen pydantic kennen
            ## MovieResponse.model_validate(movie)

    def get_movie(self, movie_id: int) -> MovieOutput:
        with db:
            movie :DomainMovie|None = self._repository.get_by_id(movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            return MovieDTOMapper.to_output(movie)

    def make_movie(self,movie_details: MovieInput ) -> MovieOutput:
        with db:
            movie_details: DomainMovie = MovieDTOMapper.to_entity(movie_details, None) ## maak hier een nieuwe film aan, ID wordt toegeschreven in repository
            movie = self._repository.create(movie_details)
            return MovieDTOMapper.to_output(movie)

    def update_movie(self,movie_details: MovieInput, movie_id: int) -> None:
        with db:
            # Check of de ID bestaat
            movie: DomainMovie | None = self._repository.get_by_id(movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")

            new_movie_details :DomainMovie = MovieDTOMapper.to_entity(movie_details, movie_id)
            self._repository.update(new_movie_details, movie_id)

    def delete_movie(self, movie_id: int) -> None:
        with db:
            movie: DomainMovie | None = self._repository.get_by_id(movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            self._repository.delete(movie)