from fastapi import APIRouter

from app.schemas.plan_schema import PlanResponse
from app.services.plan_service import PlanService


class PlanController:
    """De HTTP-kant van abonnementen. Hier staan geen regels en geen queries."""

    def __init__(self, service: PlanService):
        self._service = service
        self.router = APIRouter(prefix="/plans", tags=["plans"])
        self.router.add_api_route("", self.list_plans, methods=["GET"], response_model=list[PlanResponse])
        self.router.add_api_route("/cheapest", self.get_cheapest_plan, methods=["GET"], response_model=PlanResponse)
        self.router.add_api_route("/{plan_id}", self.get_plan, methods=["GET"], response_model=PlanResponse)

    # Gebruik `def` en geen `async def`. Zie docs/csr-en-oop.md.
    def list_plans(self) -> list[PlanResponse]:
        return self._service.list_plans()

    def get_plan(self, plan_id: int) -> PlanResponse:
        return self._service.get_plan(plan_id)

    def get_cheapest_plan(self) -> PlanResponse:
        return self._service.get_cheapest_plan()


