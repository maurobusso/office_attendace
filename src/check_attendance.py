import numpy as np
import calendar
from datetime import datetime
from .config import MINIMUM_ATTENDANCE

class CheckAverage:
    def __init__(self, MINIMUM_ATTENDANCE):
        self.minimum_attendance = MINIMUM_ATTENDANCE

    def get_working_days(self):
        # does not keep in account bank holidays
        current_month = datetime.now().month
        current_year = datetime.now().year
        weekday_count = 0
        cal = calendar.Calendar()

        for week in cal.monthdayscalendar(current_year, current_month):
            for i, day in enumerate(week):
                if day == 0 or i >= 5:
                    continue
                weekday_count += 1

        return weekday_count

    def get_days_in(self):
        # get relevant path
        days_in = 0
        file_path = '/Users/mauro.busso/office_attendace/2025/Jul_2025.txt'
        # needs to change every month
        # from "/Users/mauro.busso/office_attendace/2025/Jul_2025.txt"
        # to ex "/Users/mauro.busso/office_attendace/2026/sept_2025.txt"
        with open(file_path, "r") as file:
            for line in file:
                days_in += 1
        return days_in


    def meeting_attendance(self):
        days_in = self.get_days_in()
        working_days = self.get_working_days()
        average = (days_in / working_days) * 100

        return average

check = CheckAverage(40)
print(check.meeting_attendance())
