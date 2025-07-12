import subprocess
from subprocess import PIPE
from datetime import datetime
from .config import WORK_WIFI
from .logger import Logger


class AttendanceChecker:
    def __init__(self, wifi_interface="en0", wifi_name=WORK_WIFI):
        self.wifi_interface = wifi_interface
        self.wifi_name = wifi_name

    def get_wifi_list(self):
        wifi_list = subprocess.check_output(
            ["networksetup", "-listpreferredwirelessnetworks", self.wifi_interface],
            encoding="utf8",
            stderr=PIPE,
        )
        lines = [line.strip() for line in wifi_list.strip().split("\n")]
        return lines

    def get_connected_wifi_ssid(self):
        wifi_list = self.get_wifi_list()
        if len(wifi_list) < 2:
            return "Warning: no wifi available to connect."
        else:
            current_network_ssid = wifi_list[1].replace("\t", "")
            # Remove any tab characters from the line (like 'tr -d "\t"')
            return current_network_ssid

    def check_wifi(self):
        # current_wifi = self.get_current_wifi_ssid()
        date_time = datetime.now()
        current_wifi = self.get_connected_wifi_ssid()

        if current_wifi.strip() == self.wifi_name.strip():
            logger = Logger()
            logger.log_attendance()

            return "Attendance logged successfully."
        else:
            # add date at the end of this string
            return f"Looks like your are not in the office today"
