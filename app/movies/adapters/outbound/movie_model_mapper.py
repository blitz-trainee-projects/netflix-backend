from app.movies.adapters.outbound.movie_model import MovieModel
from app.movies.domain.domain_movie import DomainMovie

class MovieModelMapper:
    """Zet Movie entiteit om in Peewee model MovieModel, en andersom."""""

    @staticmethod
    def to_entity(row: MovieModel, movie_id: int) -> DomainMovie:
        #entity heeft een ID nodig, kan None zijn als nog niet in db, maar moet waarde zijn als al opgeslagen
        return DomainMovie(id=movie_id,
                           title=row.title,
                           description=row.description,
                           release_year=row.release_year,
                           duration_minutes=row.duration_minutes,
                           minimum_age=row.minimum_age
                           )

    @staticmethod
    def to_model(movie: DomainMovie) -> MovieModel:
        return MovieModel(title =movie.title,
                          description =movie.description,
                          release_year = movie.release_year,
                          duration_minutes = movie.duration_minutes,
                          minimum_age = movie.minimum_age
                          )
