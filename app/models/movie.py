from peewee import CharField, DecimalField, IntegerField

from app.models.database_model import DatabaseModel


class Movie(DatabaseModel):
    title = CharField(unique=True)
    description = CharField(null=True)       #should also be able to be empty, dont know how yet
    release_year = IntegerField()
    duration_minutes = IntegerField()
    minimum_age = IntegerField()