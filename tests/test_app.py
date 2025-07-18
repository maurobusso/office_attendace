import pytest
import subprocess
from datetime import datetime
from unittest.mock import patch, MagicMock
from src.app import AttendanceChecker

MOCKED_DATE = datetime(2025, 7, 15, 10, 0, 0)


@patch('src.app.now', return_value=MOCKED_DATE)
def test_attendance_checker_initialization(mock_now):
    checker = AttendanceChecker(wifi_name="TestWifi")

    assert checker.wifi_name == "TestWifi"
    assert checker.wifi_interface == "en0"
    assert checker.date == MOCKED_DATE

def test_get_wifi_list_successfully(monkeypatch):
    fake_output = (
        "List of wifi networks available:\n"
        "\tMyAwesomeWifi\n"
        "\tWifi_number_2\n"
        "\tWifi_number_3\n"
        "\tWifi_number_4\n"
    )
    def mock_check_output(*args, **kwargs):
        return fake_output

    monkeypatch.setattr(subprocess, "check_output", mock_check_output)

    manager = AttendanceChecker()
    ssid = manager.get_wifi_list()

    assert ssid[1] == "MyAwesomeWifi"
    assert ssid[2] == "Wifi_number_2"
    assert ssid[3] == "Wifi_number_3"
    assert ssid[4] == "Wifi_number_4"

# Tests the unhappy path where a no network is found.
def test_get_conected_wifi_ssid_fails(monkeypatch):
    fake_list = ["Wifi list:"]

    with patch('src.app.AttendanceChecker.get_wifi_list', return_value=fake_list):
        manager = AttendanceChecker()
        result = manager.get_connected_wifi_ssid()

    assert result == "Warning: no wifi available to connect."

def test_get_conected_wifi_ssid_return_sucessfully(monkeypatch):
    fake_list = ["Wifi list:","My Wifi","Some other wifi"]

    with patch('src.app.AttendanceChecker.get_wifi_list', return_value=fake_list):
        manager = AttendanceChecker()
        result = manager.get_connected_wifi_ssid()

    assert result == "My Wifi"

def test_check_wifi_matches_WORK_WIFI(monkeypatch):
    with patch("src.app.WORK_WIFI", "My Wifi"), \
        patch.object(AttendanceChecker, "get_connected_wifi_ssid", return_value="My Wifi"), \
        patch("src.app.Logger") as MockLogger:

        checker = AttendanceChecker(wifi_name="My Wifi")
        result = checker.check_wifi()

        MockLogger.return_value.log_attendance.assert_called_once()
        assert result == "Attendance logged successfully."

@patch('src.app.now', return_value=MOCKED_DATE)
def test_check_wifi_does_not_matches_WORK_WIFI(mock_datetime):
    mock_datetime.now.return_value = MOCKED_DATE
    with patch.object(AttendanceChecker, "get_connected_wifi_ssid", return_value="My Wifi"):
        with patch("src.app.Logger") as MockLogger:

            checker = AttendanceChecker(wifi_name="Some Other Wifi")
            result = checker.check_wifi()

            MockLogger.return_value.log_attendance.assert_not_called()
            assert result == f"Looks like your are not in the office today {MOCKED_DATE}"