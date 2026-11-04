from pydantic import BaseModel, ConfigDict


class PlanResponse(BaseModel):
    """Wat de API teruggeeft over een abonnement."""

    # Hiermee kan Pydantic de velden uit een Peewee-model lezen.
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    monthly_price: float  # In de database exact, in JSON een gewoon getal.
    max_profiles: int
