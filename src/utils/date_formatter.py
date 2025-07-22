from src.config import BASE_DIR


# """Returns the current day (Mon). """
def get_day_letter(date):
    return date.strftime("%a")


# """Returns the current day (12). """
def get_day_number(date):
    return date.strftime("%d")


# """Returns the current month. """
def get_month(date):
    return date.strftime("%b")


# """Returns the current month number. """
def get_month_number(date):
    return date.strftime("%m")


# """Returns the current year. """
def get_year(date):
    return date.year


# """Formats date as 'Day-Num-Mon' """
def format_date(date) -> str:
    day_letters = get_day_letter(date)
    day_num = get_day_number(date)
    month = get_month(date)
    return f"{day_letters}-{day_num}-{month}"


# """Formats filename 'Jul_2025.txt' ."""
def get_filename(date) -> str:
    month = get_month(date)
    year = get_year(date)
    return f"{month}_{year}.txt"


# """create the dir to the file"""
def get_dir_path(date):
    year = get_year(date)
    return f"{BASE_DIR}/{year}"


# """create the full path to the file"""
def get_file_path(date):
    file_name = get_filename(date)
    file_dir = get_dir_path(date)
    return f"{file_dir}/{file_name}"
