from datetime import datetime


def now() -> datetime:
    """Returns the current local datetime."""
    return datetime.now()


def today() -> datetime:
    """Returns today's date (without time)."""
    return datetime.now().date()
