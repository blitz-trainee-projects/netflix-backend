from app.shared.domain.errors import NotFoundError
#from app.movies.adapters.outbound.movie_model import MovieModel
from app.movies.domain.domain_movie import DomainMovie

#ports
from app.movies.application.movie_repository import MovieRepository
from app.database import db

#dit worden nog DTOs
from app.movies.adapters.inbound.movie_schemas import MovieResponse
from app.movies.adapters.inbound.movie_schemas import MovieCreate
from app.movies.adapters.inbound.movie_schemas import MovieUpdate

class MovieService:
    """De regels rond abonnementen. Hier staan geen queries en geen HTTP."""

    def __init__(self, repository: MovieRepository): ##krijgt nu port binnen, maar code nog niet aangepast om hiermee om te gaan
        self._repository = repository
        #self.uow

    def list_movies(self) -> list[MovieResponse]:
        # `with db:` opent de verbinding, start een transactie en sluit alles weer af.
        with db:
            movies = self._repository.list_all()
            return [MovieResponse.model_validate(movie) for movie in movies]
            ## werkt model validate wel met Movie entiteit? #moet uiteindelijk DTOs teruggeven #hoe dan valideren?

    def get_movie(self, movie_id: int) -> MovieResponse:
        with db:
            movie = self._repository.get_by_id(movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            return MovieResponse.model_validate(movie)

    def make_movie(self,movie_details: MovieCreate ) -> MovieResponse:
        with db:
            ## Zet hier DTO om in entity, waar repository mee kan werken
            movie = self._repository.create(movie_details)
            return MovieResponse.model_validate(movie) #zet entity om in DTO

    def update_movie(self,movie_details: MovieUpdate, movie_id: int) -> None:
        with db:
            movie = DomainMovie.get_or_none(DomainMovie.id == movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            self._repository.update(movie, movie_details)

    def delete_movie(self, movie_id: int) -> None:
        with db:
            movie = DomainMovie.get_or_none(DomainMovie.id == movie_id)
            if movie is None:
                raise NotFoundError(f"Film {movie_id} bestaat niet")
            self._repository.delete(movie)