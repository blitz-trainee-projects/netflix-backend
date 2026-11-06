from pydantic import BaseModel, ConfigDict


class MovieResponse(BaseModel):
    """Wat de API teruggeeft over een film."""

    # Hiermee kan Pydantic de velden uit een Peewee-model lezen.
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description = str|None
    release_year: int
    duration_minutes: int
    minimum_age: int
