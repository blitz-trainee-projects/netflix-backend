## mag geen pydantic of andere library kennen, dus wat kan je importeren om werkend te krijgen?
#from pydantic import BaseModel


class MovieInput:
    #id: int
    title: str
    description: str|None
    release_year: int
    duration_minutes: int
    minimum_age: int

class MovieOutput:
    id: int
    title: str
    description: str|None
    release_year: int
    duration_minutes: int
    minimum_age: int