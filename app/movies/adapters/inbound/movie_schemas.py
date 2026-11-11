from pydantic import BaseModel, ConfigDict
from pydantic import BaseModel, Field
from typing import Literal

class MovieResponse(BaseModel):
    """Wat de API teruggeeft over een film."""

    # Hiermee kan Pydantic de velden uit een Peewee-model lezen.
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str|None
    release_year: int
    duration_minutes: int
    minimum_age: int


class MovieCreate(BaseModel):
    """Wat de API binnenkrijgt bij aanmaken van een film."""

    #valideer de waardes van opgegeven informatie
    title: str = Field(min_length=1, max_length=200)
    description: str|None
    release_year: int = Field(gt=1887, lt=2027) #does not look at current year, only correct in 2026
    duration_minutes: int = Field(gt=0)
    minimum_age: Literal[0, 6, 9, 12, 14, 16, 18] = Field()


class MovieUpdate(MovieCreate):
    pass