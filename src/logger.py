import os
from datetime import datetime
from .config import BASE_DIR


class Logger:
    def __init__(self, base_dir=BASE_DIR):
        self.base_dir = base_dir

    def make_file_name(self, date):
        month = date.strftime("%b")
        year = date.year

        return f"{month}_{year}.txt"

    def make_file_dir(self, date):
        year = date.year

        return f"{self.base_dir}/{year}"

    def make_format_date(self, date):
        day = date.strftime("%a")
        number = date.strftime("%d")
        month = date.strftime("%b")

        return f"{day}-{number}-{month}"

    def make_already_logged_message(self, date):
        return f"Attendace alredy logged for {date} \n"

    def write_to_file(self, file_path, date_formated):
        with open(file_path, "a") as file:
            file.write(f"You were in the office on {date_formated}\n")
            print(f"Logged attendance for {date_formated}\n")
            return True

    def log_attendance(self):
        current_date = datetime.now()

        file_name = self.make_file_name(current_date)
        file_dir = self.make_file_dir(current_date)
        file_path = f"{file_dir}/{file_name}"
        date_formated = self.make_format_date(current_date)

        os.makedirs(file_dir, exist_ok=True)

        open(file_path, "a").close()

        if self.check_log_date(date_formated, file_path):
            message = self.make_already_logged_message(date_formated)
            return message
        else:
            self.write_to_file(file_path, date_formated)
            return True

    def check_log_date(self, date, path):
        try:
            with open(path, "r") as file:
                for line in file:
                    if str(date) in line:
                        return True
            return False
        except FileNotFoundError
            return False