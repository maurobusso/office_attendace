import pytest
from unittest.mock import patch, MagicMock
from src.logger import Logger


def test_log_attendance_successful():
    fake_info_object = {
        "now": now,
        "day": day,
        "month_letters": "Jan",
        "month_numbers": "01",
        "year": "2025",
        "file_name": "01(Jan)_2025.txt",
        "full_file_path": "/Users/mauro.busso/office_attendace/2025/01(Jan)_2025.txt",
    }
    with patch.object(Logger, "get_log_info", return_value=fake_info_object):


# def test_log_attendance_when_alredy_logged():
#     True

# def test_lo_attendance_unsuccessful():
#     True


# def test_check_log_for_date_true():
#     True

# def test_check_log_for_date_false():
#     True
