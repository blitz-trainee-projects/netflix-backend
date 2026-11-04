from decimal import Decimal

from app.models.subscription_plan import SubscriptionPlan


class PlanRepository:
    """Alle queries op abonnementen. Hier staan geen regels en geen HTTP."""

    def list_all(self) -> list[SubscriptionPlan]:
        return list(SubscriptionPlan.select().order_by(SubscriptionPlan.id))

    def get_by_id(self, plan_id: int) -> SubscriptionPlan | None:
        return SubscriptionPlan.get_or_none(SubscriptionPlan.id == plan_id)

    def is_empty(self) -> bool:
        return not SubscriptionPlan.select().exists()

    def create(self, name: str, monthly_price: Decimal, max_profiles: int) -> SubscriptionPlan:
        return SubscriptionPlan.create(
            name=name,
            monthly_price=monthly_price,
            max_profiles=max_profiles,
        )
