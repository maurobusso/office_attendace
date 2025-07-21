import calendar
from .utils.date_formatter import get_file_path, get_month_number, get_year
from .utils.time_provider import now
from .config import MINIMUM_ATTENDANCE
# from datetime import datetime


class CheckAverage:
    def __init__(self, minimum=MINIMUM_ATTENDANCE):
        self.minimum = minimum
        self.date = now()
        self.file_path = get_file_path(self.date)
        self.month = get_month_number(self.date)
        self.year = get_year(self.date)

    def get_working_days(self):
        # does not keep in account bank holidays
        weekday_count = 0
        cal = calendar.Calendar()
        year = int(self.year)
        month = int(self.month)

        for week in cal.monthdayscalendar(year, month):
            for i, day in enumerate(week):
                if day == 0 or i >= 5:
                    continue
                weekday_count += 1
        return weekday_count

    def get_days_in(self):
        days_in = 0
        # make sure to count only ines with the content no empty lines
        with open(self.file_path, "r") as file:
            for line in file:
                days_in += 1
        return days_in

    def meeting_attendance(self):
        days_in = self.get_days_in()
        working_days = self.get_working_days()
        average = (days_in / working_days) * 100

        return average

    def _make_summary(self):
        working_days = self.get_working_days()
        days_in = self.get_days_in()
        attendace = self.meeting_attendance()

        summary = f"""
                    ---------------------------------------
                    You have been in the office : {days_in}\n
                    Working days this month     : {working_days}\n
                    Percentage                  : {attendace}\n
                    """

        return summary

    def write_summary_to_file(self):
        line_number = 24
        summary = self._make_summary()
        lines = []
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
        except FileNotFoundError:
            return

        # Adjust line_number to 0-based index
        target_index = line_number - 1

        # If the target line is beyond the current end of the file,
        # pad with empty lines until the target index
        padding_needed = target_index - len(lines)
        lines.extend(['\n'] * padding_needed)  # Add empty lines
        lines.append(summary + '\n')

        # Step 3: Write the entire modified content back to the file
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                f.writelines(lines)
            print(f"Successfully wrote to line {line_number} in '{self.file_path}'.")
        except Exception as e:
            print(f"Error writing to file: {e}")

            print("summary updated")

    # def check_if_summary is alredy written then update it

# check = CheckAverage(datetime(2025, 7, 18))
# check.write_summary_to_file()
