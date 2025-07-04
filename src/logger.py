import os
from datetime import datetime
from .config import BASE_DIR


class Logger:
    def __init__(self, base_dir=BASE_DIR):
        self.base_dir = base_dir

    def get_log_info(self):
        now = datetime.now()
        day = now.strftime("%d")
        month_letters = now.strftime("%b")
        month_numbers = now.strftime("%m")
        year = now.year
        file_name = f"{month_numbers}({month_letters})_{year}.txt"
        full_file_path = f"{self.base_dir}/{year}/{file_name}"
        return {
            "now": now,
            "day": day,
            "month_letters": month_letters,
            "month_numbers": month_numbers,
            "year": year,
            "file_name": file_name,
            "full_file_path": full_file_path,
        }

    def log_attendance(self):
        infos = self.get_log_info()
        os.makedirs(f"{self.base_dir}/{infos['year']}", exist_ok=True)
        open(infos["full_file_path"], "a").close()

        if self.check_log_date():
            print(
                f"""
                    Attendace alredy logged for
                    {infos['day']}/{infos['month_numbers']}'.
                    """
            )
        else:
            with open(infos["full_file_path"], "a") as file:
                file.write(
                    f"""
                            You were in the office on the
                            {infos['day']}/{infos['month_numbers']}\n
                            """
                )
            print(
                f"""
                    Logged attendance for
                    {infos['day']}/{infos['month_numbers']}'.
                    """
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
