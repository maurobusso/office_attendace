import pytest
from unittest.mock import patch, mock_open, MagicMock
from datetime import datetime
from src.logger import Logger

MOCKED_DATE = datetime(2025, 7, 18)

@patch('src.logger.get_filename', return_value="Jul_2025.txt")
@patch('src.logger.get_file_path', return_value="/fake/path/Jul_2025.txt")
@patch('src.logger.format_date', return_value="Fri-18-Jul")
@patch('src.logger.get_dir_path')
class TestLogger:

    def test_logger_initialization(self, mock_get_dir_path, mock_format_date, mock_get_file_path, mock_get_filename):
        logger = Logger(date=MOCKED_DATE)

        assert logger.date == MOCKED_DATE
        assert logger.file_name == "Jul_2025.txt"
        assert logger.file_path == "/fake/path/Jul_2025.txt"
        assert logger.date_formatted == "Fri-18-Jul"


    def test_log_attendance_writes_new_entry(self, mock_get_dir, mock_format_date, mock_get_path, mock_get_filename):
        m = mock_open()
        with patch("builtins.open", m):
            logger = Logger(date=MOCKED_DATE)
            logger.log_attendance()

        m.assert_called_with("/fake/path/Jul_2025.txt", "a")

        handle = m()
        handle.write.assert_called_once_with("You were in the office on Fri-18-Jul\n")


    def test_log_attendance_successfully_log_date(self, mock_get_dir, mock_format_date, mock_get_path, mock_get_filename):
        existing_content = "Some other log\nYou were in the office on Fri-18-Jul\n"
        m = mock_open(read_data=existing_content)

        with patch("builtins.open", m):
            logger = Logger(date=MOCKED_DATE)
            logger.log_attendance()

        m.assert_called_once_with("/fake/path/Jul_2025.txt", "r")

        handle = m()
        handle.write.assert_not_called()