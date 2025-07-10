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

    def make_file_path(self, date, file_name):
        year = date.year

        return f"{self.base_dir}/{year}/{file_name}"

    def make_format_date(self, date):
        day = date.strftime("%a")
        number = date.strftime("%d")
        month = date.strftime("%b")

        return f"{day}-{number}-{month}\n"

    def make_alredy_logged_message(self, date):
        return(f" Attendace alredy logged for {date}'.")

    def log_attendance(self):
        current_date = datetime.now()

        file_name = self.make_file_name(current_date)
        file_path = self.make_file_path(current_date, file_name)
        date_formated = self.make_format_date(current_date)
        message = self.make_alredy_logged_message(date_formated)

        os.makedirs(file_path, exist_ok=True)

        # with open(file_path, "a").close()

        if self.check_log_date(date_formated, file_path):
            return message
        else:
            with open(file_path, "a") as file:
                file.write(f"You were in the office on {date_formated}\n")
            print(f"Logged attendance for {date_formated}.")

    def check_log_date(self, date, path):
        with open(path, "r") as file:
            for line in file:
                if str(date) in line:
                    return True
        return False

    # def check_log_date(self):
    #     current_date = datetime.now()

    #     file_name = self.make_file_name(current_date)
    #     file_path = self.make_file_path(current_date, file_name)
    #     date_formated = self.make_format_date(current_date)
    #     message = self.make_alredy_logged_message(date_formated)

    #     # print(
    #     #     f"""
    #     #         file name': {file_name},
    #     #         'file path': {file_path},
    #     #         'date format': {date_formated},
    #     #         'message': {message}
    #     #     """
    #     #     )

    #     # Pass this datetime object to the helper methods
    #     log_file_path = self._get_log_file_path(current_date)
    #     formatted_date_for_log = self._format_date_for_logging(current_date)

    #     # Ensure the directory exists
    #     log_directory = os.path.dirname(log_file_path)

    #     with open(file_path, "r") as file:
    #         for line in file:
    #             if str(date) in line:
    #                 return True
    #     return False


logger = Logger()
logger.log_attendance()
