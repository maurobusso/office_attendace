import os
from datetime import datetime
from .config import BASE_DIR


class Logger:
    def __init__(self, base_dir=BASE_DIR):
        self.base_dir = base_dir

    def get_log_info(self):
        now = datetime.now()
        day = now.strftime("%d")
        day_letters = now.strftime("%a")
        month_letters = now.strftime("%b")
        year = now.year
        file_name = f"{month_letters}_{year}.txt"
        full_file_path = f"{self.base_dir}/{year}/{file_name}"
        return {
            "day": day,
            "day_letters": day_letters,
            "month_letters": month_letters,
            "year": year,
            "file_name": file_name,
            "full_file_path": full_file_path,
        }

    def make_file_name(self):
        return f"{infos["month_letters"]}_{infos["year"]}.txt"

    def make_file_path(self):
        file_name = self.make_file_name()
        year = infos["year"]

        return f"{self.base_dir}/{year}/{file_name}"

    def make_string(self):
        day = infos['day_letters']
        number = infos['day']
        month = infos['month_letters']

        return F"{day}/{number}/{month}\n"

    def make_alredy_logged_message(self):
        print(f" Attendace alredy logged for {make_string()}'.")

    def log_attendance(self):
        infos = self.get_log_info()
        file_path = make_file_path()
        os.makedirs(file_path, exist_ok=True)

        open(file_path, "a").close()

        if self.check_log_date():
            make_alredy_logged_message()
        else:
            with open(file_path, "a") as file:
                file.write(
<<<<<<< Updated upstream
                    f"""You were in the office on the
                    {infos['day']}/{infos['month_numbers']}\n"""
                )
            print(
                f"""Logged attendance for
                {infos['day']}/{infos['month_numbers']}'."""
=======
                    f"You were in the office on {make_string()}\n"
                )
            print(
                f"Logged attendance for {make_string()}."
>>>>>>> Stashed changes
            )

    def check_log_date(self):
        infos = self.get_log_info()
        date = infos["now"].date()
        file_path = infos["full_file_path"]

        with open(file_path, "r") as file:
            for line in file:
                if str(date) in line:
                    return True
        return False

logger = Logger()
print(logger.get_log_info())