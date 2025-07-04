import pytest
import subprocess
from unittest.mock import patch, MagicMock
from src.app import AttendanceChecker

# Tests the happy path where a network is found.
def test_get_current_wifi_ssid_success(monkeypatch):

    fake_output = (
        "List of wifi networks available:\n"
        "\tMyAwesomeWifi\n"
        "\tSomeOtherWifi\n"
    )
    def mock_check_output(*args, **kwargs):
        return fake_output

    monkeypatch.setattr(subprocess, "check_output", mock_check_output)

    manager = AttendanceChecker()
    ssid = manager.get_current_wifi_ssid()

    assert ssid == "MyAwesomeWifi"

# Tests the unhappy path where a no network is found.
def test_get_current_wifi_ssid_fails(monkeypatch):
    fake_output = (
        "List of wifi networks available:\n"
    )
    def mock_check_output(*args, **kwargs):
        return fake_output

    monkeypatch.setattr(subprocess, "check_output", mock_check_output)

    manager = AttendanceChecker()
    ssid = manager.get_current_wifi_ssid()

    assert ssid == "Warning: no wifi available to connect."

def test_check_wifi_matches_WORK_WIFI(monkeypatch):
    # with patch.object(AttendanceChecker, "get_current_wifi_ssid", return_value="My Wifi"):
    #     with patch("src.app.Logger") as MockLogger:

    with patch("src.app.WORK_WIFI", "My Wifi"), \
         patch.object(AttendanceChecker, "get_current_wifi_ssid", return_value="My Wifi"), \
         patch("src.app.Logger") as MockLogger:

        checker = AttendanceChecker(wifi_name="My Wifi")

        checker.check_wifi()
        MockLogger.return_value.log_attendance.assert_called_once()


def test_check_wifi_does_not_matches_WORK_WIFI():
    with patch.object(AttendanceChecker, "get_current_wifi_ssid", return_value="My Wifi"):
        with patch("src.app.Logger") as MockLogger:

            checker = AttendanceChecker(wifi_name="Some Other Wifi")
            result = checker.check_wifi()

            MockLogger.return_value.log_attendance.assert_not_called()
            assert result == 'Looks like your are not in the office today'