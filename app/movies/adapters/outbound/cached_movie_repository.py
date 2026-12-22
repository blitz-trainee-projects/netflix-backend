import logging
import threading
import time

from app.movies.application.movie_repository import MovieRepository
from app.movies.domain.domain_movie import DomainMovie

logger = logging.getLogger(__name__)


class CachedMovieRepository(MovieRepository):
    """Cache-aside rond de lijst met films. Omhult een andere repository en heeft dezelfde port.

    Cache-aside: bij een lezing kijkt de cache eerst. Is die leeg of verouderd, dan haalt de
    cache de gegevens zelf uit de database, bewaart ze en geeft ze terug. Bij een wijziging
    wordt de cache leeg, zodat de volgende lezing verse gegevens uit de database haalt.
    De service weet hier niets van: die ziet alleen de port MovieRepository.
    """

    def __init__(self, repository: MovieRepository, ttl_seconds: float = 30):
        self._repository = repository
        self._ttl_seconds = ttl_seconds
        self._cached_movies: list[DomainMovie] | None = None
        self._cached_at: float = 0.0
        # FastAPI voert def-endpoints in aparte threads uit; het slot voorkomt dat twee threads tegelijk de cache vullen.
        self._lock = threading.Lock()

    def list_all(self) -> list[DomainMovie]:
        with self._lock:
            if self._cached_movies is not None and self._is_fresh():
                # Geef een kopie terug, zodat de aanroeper de cache niet per ongeluk verandert.
                logger.info("Cache hit: films uit de cache gehaald")
                return list(self._cached_movies)

            # Cache is leeg of verouderd: haal de films uit de database en bewaar ze.
            movies = self._repository.list_all()
            logger.info("Cache miss: films uit de database gehaald (%s films)", len(movies))
            self._cached_movies = list(movies)
            # monotonic loopt nooit terug, ook niet als de systeemklok wordt aangepast.
            self._cached_at = time.monotonic()
            return list(movies)

    def get_by_id(self, movie_id: int) -> DomainMovie | None:
        # Een enkele film wordt niet gecached: de cache gaat alleen over de lijst.
        return self._repository.get_by_id(movie_id)

    def create(self, movie: DomainMovie) -> DomainMovie:
        created = self._repository.create(movie)
        self._invalidate()
        return created

    def update(self, movie: DomainMovie, movie_id: int) -> None:
        self._repository.update(movie, movie_id)
        self._invalidate()

    def delete(self, movie_id: int) -> None:
        self._repository.delete(movie_id)
        self._invalidate()

    def _is_fresh(self) -> bool:
        return time.monotonic() - self._cached_at < self._ttl_seconds

    def _invalidate(self) -> None:
        # Maak de cache leeg, zodat de volgende lezing uit de database komt.
        with self._lock:
            self._cached_movies = None
            self._cached_at = 0.0
