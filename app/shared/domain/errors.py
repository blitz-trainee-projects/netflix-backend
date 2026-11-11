class AppError(Exception):
    """Basisclass voor alle fouten die de services zelf gooien."""


class NotFoundError(AppError):
    """Het gevraagde bestaat niet. main.py maakt hier een 404 van."""
