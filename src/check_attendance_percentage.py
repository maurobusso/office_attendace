import calendar
from .utils.date_formatter import get_file_path, get_month_number, get_year
from .utils.time_provider import now
from .config import MINIMUM_ATTENDANCE
import textwrap


class CheckAttendancePercentage:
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
        with open(self.file_path, "r") as file:
            for line in file:
                if "You were in the office on" in line:
                    days_in += 1
        return days_in

    def meeting_attendance(self):
        days_in = self.get_days_in()
        working_days = self.get_working_days()
        percentage = (days_in / working_days) * 100

        return percentage

    def _make_summary(self):
        working_days = self.get_working_days()
        days_in = self.get_days_in()
        attendace = self.meeting_attendance()

        # !!Calculation needs fixing
        summary = textwrap.dedent(
            f"""
            ------------- Summary -------------
            You have been in the office : {days_in}
            Working days this month     : {working_days}
            Percentage                  : {attendace}
            -----------------------------------
            """
        )

        return summary

    def write_summary_to_file(self):
        line_number = 24
        summary = self._make_summary()
        lines = []

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                lines = f.readlines()  # Read all lines once
        except FileNotFoundError:
            print(f"File '{self.file_path}' not found")
            lines = []  # Keep lines as empty to allow padding
        except Exception as e:
            print(f"Error reading file: {e}")
            return

        target_index = line_number - 1

        padding_needed = target_index - len(lines)
        lines.extend(["\n"] * padding_needed)  # Add empty line

        for i, line_content in enumerate(lines):
            if "Summary" in line_content:
                del lines[i:]
                lines[i - 1] = summary
                print("updated")
            else:
                lines[-1] = summary

        try:
            with open(self.file_path, "w", encoding="utf-8") as f:
                f.writelines(lines)
            print(f"Successfully wrote to line {line_number} in '{self.file_path}'.")
        except Exception as e:
            print(f"Error writing to file: {e}")
