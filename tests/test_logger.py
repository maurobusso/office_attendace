import pytest
from unittest.mock import patch, mock_open, MagicMock
from datetime import datetime
from src.logger import Logger

MOCKED_DATE = datetime(2025, 7, 26)
MOCKED_FORMATTED_DATE = "Sat-26-Jul"
MOCKED_FILE_NAME = "Jul_2025.txt"
MOCKED_BASE_DIR = "/User/office_attendance"
MOCKED_FILE_DIR = "/User/office_attendance/2025"
MOCKED_FILE_PATH = f"{MOCKED_FILE_DIR}/{MOCKED_FILE_NAME}"
MOCKED_ALREADY_LOGGED_MESSAGE = "Attendance already logged for Sat-26-Jul \n"


def test_make_file_name():
    logger = Logger(MOCKED_BASE_DIR)
    file_name = logger.make_file_name(MOCKED_DATE)

    assert file_name == "Jul_2025.txt"

def test_make_file_dir():
    logger = Logger(MOCKED_BASE_DIR)
    dir = logger.make_file_dir(MOCKED_DATE)

    assert dir == "/User/office_attendance/2025"

def test_format_date():
    logger = Logger(MOCKED_BASE_DIR)
    date = logger.make_format_date(MOCKED_DATE)

    assert date == "Sat-26-Jul"

def test_make_already_logged_message():
    logger = Logger(MOCKED_BASE_DIR)
    message = logger.make_already_logged_message(MOCKED_FORMATTED_DATE)

    assert message == "Attendace alredy logged for Sat-26-Jul \n"

@patch('builtins.print')
@patch('src.logger.Logger.make_file_dir')
@patch('src.logger.Logger.make_format_date')
@patch('builtins.open', new_callable=mock_open)
def test_write_to_file(mock_open, mock_make_format_date,mock_make_file_dir, mock_print):
    logger = Logger(MOCKED_BASE_DIR)

    mock_make_file_dir.return_value = MOCKED_FILE_DIR
    mock_make_format_date.return_value = MOCKED_FORMATTED_DATE

    result = logger.write_to_file(MOCKED_FILE_DIR, MOCKED_FORMATTED_DATE)

    mock_open().write.assert_called_once_with(
        f"You were in the office on {MOCKED_FORMATTED_DATE}\n"
    )

@patch('os.makedirs')
@patch('builtins.print')
@patch('src.logger.datetime')
@patch('src.logger.Logger.make_file_dir')
@patch('src.logger.Logger.make_file_name')
@patch('src.logger.Logger.check_log_date')
@patch('src.logger.Logger.make_format_date')
@patch('builtins.open', new_callable=mock_open)
@patch('src.logger.Logger.make_already_logged_message')
def test_log_attendance_successfully_log_date(
    mock_make_already_logged_message,
    mock_open,
    mock_make_format_date,
    mock_check_log_date,
    mock_make_file_name,
    mock_make_file_dir,
    mock_datetime,
    mock_print,
    mock_makedir,):
    logger = Logger(MOCKED_BASE_DIR)

    mock_datetime.now.return_value = MOCKED_DATE
    mock_make_file_name.return_value = MOCKED_FILE_NAME
    mock_make_file_dir.return_value = MOCKED_FILE_DIR
    mock_make_format_date.return_value = MOCKED_FORMATTED_DATE
    mock_make_already_logged_message.return_value = MOCKED_ALREADY_LOGGED_MESSAGE

    mock_check_log_date.return_value = False

    result = logger.log_attendance()

    mock_datetime.now.assert_called_once()
    mock_make_file_name.assert_called_once_with(MOCKED_DATE)
    mock_make_file_dir.assert_called_once_with(MOCKED_DATE)
    mock_make_format_date.assert_called_once_with(MOCKED_DATE)
    mock_make_already_logged_message.assert_called_once_with(MOCKED_FORMATTED_DATE)

    mock_makedir.assert_called_once_with(MOCKED_FILE_DIR, exist_ok=True)
    mock_open.assert_any_call(MOCKED_FILE_PATH, "a")
    mock_open.assert_called_with(MOCKED_FILE_PATH, "a")

    mock_open().write.assert_called_once_with(
        f"You were in the office on {MOCKED_FORMATTED_DATE}\n"
    )

    mock_check_log_date.assert_called_once_with(MOCKED_FORMATTED_DATE, MOCKED_FILE_PATH)

    assert result == True
    mock_print.assert_called_once_with(f"Logged attendance for {MOCKED_FORMATTED_DATE}\n")
