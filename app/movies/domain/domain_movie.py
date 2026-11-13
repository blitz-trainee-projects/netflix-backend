from dataclasses import dataclass

from app.shared.domain.errors import BusinessRuleError
from datetime import date

@dataclass
class DomainMovie:

    id: int|None
    title: str
    description: str|None
    release_year: int
    duration_minutes: int
    minimum_age: int

    def __post_init__(self) -> None:
        # Draait direct na het aanmaken. Checkt of aan alle regels wordt voldaan.
        if self.release_year < 1888:
            raise BusinessRuleError("Deze film is te oud.")
        if self.release_year > (int(date.today().year)+1):
            raise BusinessRuleError("Deze film is te ver in de toekomst om te bekijken.")
        if self.duration_minutes < 0:
            raise BusinessRuleError("Film moet meer dan 0 minuten lang duren.")
        if self.minimum_age not in([0, 6, 9, 12, 14, 16, 18]):
            raise BusinessRuleError("Dit is geen geldige leeftijdscategorie.")
