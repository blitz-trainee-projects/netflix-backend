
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