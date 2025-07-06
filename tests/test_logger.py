import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime
from src.logger import Logger

FAKE_DATE = datetime(2025, 7, 26)
EXPECTED_FILE_PATH = "/var/logs/2025/07(Jul)_2025.txt"


def test_get_log_info_formats_date_correctly():
    mock_datetime = MagicMock()
    mock_datetime.now.return_value = FAKE_DATE

    with patch('src.logger.datetime', mock_datetime):
        logger = Logger(base_dir="/var/logs")
        log_info = logger.get_log_info()

    assert log_info["year"] == 2025
    assert log_info["day"] == "26"
    assert log_info["month_letters"] == "Jul"
    assert log_info["month_numbers"] == "07"
    assert log_info["file_name"] == "07(Jul)_2025.txt"
    assert log_info["full_file_path"] == EXPECTED_FILE_PATH



# def test_log_attendance_when_alredy_logged():
#     True

# def test_lo_attendance_unsuccessful():
#     True


# def test_check_log_for_date_true():
#     True

# def test_check_log_for_date_false():
#     True
