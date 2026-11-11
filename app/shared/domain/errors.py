class AppError(Exception):
    """Basisclass voor alle fouten die de services zelf gooien."""


class NotFoundError(AppError):
    """Het gevraagde bestaat niet. main.py maakt hier een 404 van."""

class BusinessRuleError(AppError):
    """Er kwordt een regel overschreden. main.py maakt hier een 422 van."""