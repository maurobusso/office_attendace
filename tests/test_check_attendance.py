from datetime import datetime
from unittest.mock import patch, mock_open
from src.check_attendance_percentage import CheckAttendancePercentage

MINIMUM = 40
FAKE_FILE_CONTENT = (
    "You were in the office on Mon\n"
    "Some other random line\n"
    "You were in the office on Wed\n"
)

FAKE_FILE_CONTENT_ZERO = "Some other random line\n"
MOCKED_DATE = datetime(2025, 7, 15, 10, 0, 0)


class TestCheckAttendancePercentage:

    @patch('src.check_attendance_percentage.get_month_number', return_value="07")
    @patch('src.check_attendance_percentage.get_file_path', return_value="/fake/path/Jul_2025.txt")
    @patch('src.check_attendance_percentage.get_year', return_value="2025")
    def test_initialization(self, mock_get_year, mock_get_file_path, mock_get_month_number):
        check_attendance = CheckAttendancePercentage(minimum=MINIMUM)

        assert check_attendance.minimum == 40
        assert check_attendance.file_path == "/fake/path/Jul_2025.txt"
        assert check_attendance.month == "07"
        assert check_attendance.year == "2025"

    @patch('src.check_attendance_percentage.now', return_value=MOCKED_DATE)
    def test_get_working_days(self, mock_now):
        check_attendance = CheckAttendancePercentage(minimum=MINIMUM)
        result = check_attendance.get_working_days()

        assert result == 23

    def test_get_days_in_zero(self):
        with patch('src.check_attendance_percentage.open', mock_open(read_data=FAKE_FILE_CONTENT_ZERO)):
            checker = CheckAttendancePercentage()
            days_in = checker.get_days_in()

            assert days_in == 0

    def test_get_days_in(self):
        with patch('src.check_attendance_percentage.open', mock_open(read_data=FAKE_FILE_CONTENT)):
            checker = CheckAttendancePercentage()
            days_in = checker.get_days_in()

            assert days_in == 2

    @patch('src.check_attendance_percentage.CheckAttendancePercentage.get_days_in', return_value=7)
    @patch('src.check_attendance_percentage.CheckAttendancePercentage.get_working_days', return_value=20)
    def test_meeting_attendance(self, mock_get_days_in, mock_get_working_days):
        checker = CheckAttendancePercentage()
        percentage = checker.meeting_attendance()

        assert percentage == 35

    @patch('src.check_attendance_percentage.CheckAttendancePercentage.get_days_in', return_value=7)
    @patch('src.check_attendance_percentage.CheckAttendancePercentage.get_working_days', return_value=20)
    @patch('src.check_attendance_percentage.CheckAttendancePercentage.meeting_attendance', return_value=35)
    def test_make_summary(self, mock_get_days_in, mock_get_working_days, mock_meeting_attendance):
        checker = CheckAttendancePercentage()
        summary = checker._make_summary()

        assert "You have been in the office : 7" in summary
        assert "Working days this month     : 20" in summary
        assert "Percentage                  : 35" in summary
