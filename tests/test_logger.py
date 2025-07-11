import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime
from src.logger import Logger

FAKE_DATE = datetime(2025, 7, 26)
EXPECTED_FILE_PATH = "/User/office_attendance/2025/Jul_2025.txt"

@pytest.fixture
def temp_log_base_dir(tmp_path):
    return str(tmp_path / "test_logs")

@pytest.fixture
def logger_instance(temp_log_base_dir):
    return Logger(base_dir=temp_log_base_dir)


def test_make_file_name(logger_instance):
    file_name = logger_instance.make_file_name(FAKE_DATE)
    assert file_name == "Jul_2025.txt"

