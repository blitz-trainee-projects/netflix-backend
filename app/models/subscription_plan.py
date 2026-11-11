from peewee import CharField, DecimalField, IntegerField

from app.shared.adapters.database_model import DatabaseModel


class SubscriptionPlan(DatabaseModel):
    name = CharField(unique=True)
    monthly_price = DecimalField(max_digits=6, decimal_places=2)
    max_profiles = IntegerField()
