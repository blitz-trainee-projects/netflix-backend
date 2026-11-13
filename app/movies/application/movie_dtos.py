from dataclasses import dataclass

@dataclass
class MovieInput():
    title: str
    description: str|None
    release_year: int
    duration_minutes: int
    minimum_age: int

@dataclass
class MovieOutput():
    id: int
    title: str
    description: str|None
    release_year: int
    duration_minutes: int
    minimum_age: int