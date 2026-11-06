from pydantic import BaseModel, ConfigDict, Field
from typing import Literal

class MovieUpdate(BaseModel):
    """Wat de API binnenkrijgt bij updaten film. Volgens opdracht update je alle aspecten"""

    # Hiermee kan Pydantic de velden uit een Peewee-model lezen.
    model_config = ConfigDict(from_attributes=True)

    #valideer de waardes van opgegeven informatie
    title: str = Field(min_length=1, max_length=200)
    description: str|None
    release_year: int = Field(gt=1887, lt=2027) #does not look at current year, only correct in 2026
    duration_minutes: int = Field(gt=0)
    minimum_age: Literal[0, 6, 9, 12, 14, 16, 18] = Field() #andere syntax, niet zeker of werkt