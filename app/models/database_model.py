from peewee import Model

from app.database import db


class DatabaseModel(Model):
    """Basisclass voor alle modellen, zodat ze allemaal dezelfde database gebruiken."""

    class Meta:
        database = db
