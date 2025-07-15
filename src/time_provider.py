from datetime import datetime

"""Returns the current local datetime."""
def now():
    return datetime.now()

"""Returns the current day (Mon). """
def day_letter():
    date = datetime.now()
    return date.strftime("%a")

"""Returns the current day (12). """
def day_number():
    date = datetime.now()
    return date.strftime("%d")

"""Returns the current month. """
def month():
    date = datetime.now()
    return date.strftime("%b")

"""Returns the current year. """
def year():
    date = datetime.now()
    return date.year

# print(now())
# print(day_letter())
# print(day_number())
# print(year())
