from decimal import Decimal

from dns.name import empty

from app.database import db
from app.exceptions import NotFoundError
from app.repositories.plan_repository import PlanRepository
from app.schemas.plan_schema import PlanResponse

DEFAULT_PLANS = [
    ("Basis", Decimal("7.99"), 2),
    ("Standaard", Decimal("13.99"), 4),
    ("Premium", Decimal("19.99"), 6),
]


class PlanService:
    """De regels rond abonnementen. Hier staan geen queries en geen HTTP."""

    def __init__(self, repository: PlanRepository):
        self._repository = repository

    def list_plans(self) -> list[PlanResponse]:
        # `with db:` opent de verbinding, start een transactie en sluit alles weer af.
        with db:
            plans = self._repository.list_all()
            return [PlanResponse.model_validate(plan) for plan in plans]

    def get_plan(self, plan_id: int) -> PlanResponse:
        with db:
            plan = self._repository.get_by_id(plan_id)
            if plan is None:
                raise NotFoundError(f"Abonnement {plan_id} bestaat niet")
            return PlanResponse.model_validate(plan)

    def get_cheapest_plan(self) -> PlanResponse:
        with db:
            plans = self._repository.list_all()

            if not plans:   #checks if list is empty
                raise NotFoundError(f"Er zijn geen abonnementen beschikbaar.")

            cheapest_price = 10000             #arbitrarily high price
            cheapest_plan = plans[0]           #just pick the first as arbitrary starting point
            for plan in plans:
                if plan.monthly_price < cheapest_price:
                    cheapest_price = plan.monthly_price
                    cheapest_plan = plan
            return PlanResponse.model_validate(cheapest_plan)

    def seed_default_plans(self) -> None:
        """Vult de tabel bij de eerste start. Daarna doet deze methode niets meer."""
        with db:
            if self._repository.is_empty():
                for name, monthly_price, max_profiles in DEFAULT_PLANS:
                    self._repository.create(name, monthly_price, max_profiles)
