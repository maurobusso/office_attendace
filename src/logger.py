import os
from datetime import datetime
from .utils.time_provider import *
from .utils.date_formatter import *


class Logger:
    def __init__(self, date):
        self.date = date
        self.file_name = get_filename(date)
        self.file_dir = get_dir_path(date)
        self.file_path = get_file_path(date)
        self.date_formatted = format_date(date)

    def _write_to_file(self):
        with open(self.file_path, "a") as file:
            file.write(f"You were in the office on {self.date_formatted}\n")
            print(f"Logged attendance for {self.date_formatted}\n")

    def log_attendance(self):
        if self._is_already_logged():
            print(f"Attendance already logged for {self.date_formatted}")
            return
        self._write_to_file()

    def _is_already_logged(self):
        try:
            with open(self.file_path, "r") as file:
                for line in file:
                    if str(self.date_formatted) in line:
                        return True
            return False
        except FileNotFoundError:
            return False