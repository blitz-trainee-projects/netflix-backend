from peewee import CharField, DecimalField, IntegerField

from app.models.database_model import DatabaseModel


class Movie(DatabaseModel):
    title = CharField(unique=True)
    description = CharField(null=True)
    release_year = IntegerField()
    duration_minutes = IntegerField()
    minimum_age = IntegerField()