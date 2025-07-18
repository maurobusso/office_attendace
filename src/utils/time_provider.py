from datetime import datetime


def now() -> datetime:
    """Returns the current local datetime."""
    return datetime.now()


# def utcnow() -> datetime:
#     """Returns the current UTC datetime."""
#     return datetime.now(timezone.utc)


def today() -> datetime:
    """Returns today's date (without time)."""
    return datetime.now().date()
