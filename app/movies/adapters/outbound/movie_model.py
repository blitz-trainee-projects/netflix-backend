from peewee import CharField, IntegerField

from app.shared.adapters.database_model import DatabaseModel


class MovieModel(DatabaseModel):
    title = CharField()
    description = CharField(null=True)
    release_year = IntegerField()
    duration_minutes = IntegerField()
    minimum_age = IntegerField()