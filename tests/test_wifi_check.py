import subprocess
from datetime import datetime
from unittest.mock import patch, MagicMock
from src.wifi_check import WifiCheck

MOCKED_DATE = datetime(2025, 7, 15, 10, 0, 0)
MOCKED_WIFI_SSID = "TestWifi"

class TestWifiCheck:

    @patch('src.wifi_check.now', return_value=MOCKED_DATE)
    def test_attendance_checker_initialization(self, mock_now):
        checker = WifiCheck(wifi_name=MOCKED_WIFI_SSID)

        assert checker.wifi_interface == "en0"
        assert checker.date == MOCKED_DATE
        assert checker.wifi_name == "TestWifi"

    @patch('src.wifi_check.subprocess.run')
    def test_get_current_ssid_parses_correctly(self, mock_subprocess_run):
        # --- Arrange ---
        # 1. Create a mock object to simulate the result of subprocess.run
        mock_result = MagicMock()
        # 2. Set its stdout attribute to our fake command output
        mock_result.stdout = MOCKED_WIFI_SSID
        # 3. Tell the mock to return our fake result object
        mock_subprocess_run.return_value = mock_result

        # 4. Create an instance of the class
        wifi_checker = WifiCheck()

        # --- Act ---
        # 5. Call the method we want to test
        ssid = wifi_checker.get_current_ssid()

        # --- Assert ---
        # 6. Check that the method returned the correctly parsed SSID
        assert ssid == "TestWifi"

    @patch('src.wifi_check.subprocess.run')
    def test_get_current_ssid_when_not_connected_to_work_wifi(self, mock_subprocess_run):
        mock_subprocess_run.side_effect = subprocess.CalledProcessError(
            returncode=1, cmd="failed command"
        )

        # 2. Create an instance of the class.
        wifi_checker = WifiCheck()

        # --- Act ---
        # 3. Call the method. The exception will be raised and caught internally.
        result = wifi_checker.get_current_ssid()

        # --- Assert ---
        # 4. Check that the method returned the expected error string from the 'except' block.
        assert result == "Not connected to wifi"
