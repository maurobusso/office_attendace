from .utils.date_formatter import get_dir_path, get_file_path, format_date
from .file_handler import FileHandler

class Logger:
    def __init__(self, date):
        self.date = date
        self.file_path = get_file_path(date)
        self.date_formatted = format_date(date)

    def log_attendance(self):
        if self._is_already_logged():
            print(f"Attendance already logged for {self.date_formatted}")
            return
        self._write_entry_to_file()

    def _write_entry_to_file(self):
        with open(self.file_path, "a") as file:
            file.write(f"You were in the office on {self.date_formatted}\n")
            print(f"Logged attendance for {self.date_formatted}")

    def _is_already_logged(self):
        # We don't need try/except because main() ensures the file exists
        with open(self.file_path, "r") as file:
            return any(self.date_formatted in line for line in file)