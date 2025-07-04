import subprocess
import re
from .config import WORK_WIFI
from subprocess import CalledProcessError, PIPE
from .logger import Logger

class AttendanceChecker:
    def __init__(self, wifi_interface='en0', wifi_name=WORK_WIFI):
        self.wifi_interface = wifi_interface
        self.wifi_name = wifi_name

    def get_current_wifi_ssid(self):
        wifi_list = subprocess.check_output(
                ["networksetup", "-listpreferredwirelessnetworks", self.wifi_interface],
                encoding='utf8',
                stderr=PIPE
            )
        lines = [line.strip() for line in wifi_list.strip().split('\n')]

        # this is based on the fact that the wifi you are connected to is usually at the top
        if len(lines) < 2:
            return "Warning: no wifi available to connect."
            # this is never executed because even when not connected to wifi it still gives a list of wifis and take the first one
        else:
            current_network_ssid = lines[1].replace('\t', '')
            # Remove any tab characters from the line (like 'tr -d "\t"')
            return current_network_ssid

    def check_wifi(self):
        current_wifi = self.get_current_wifi_ssid()

        if current_wifi == WORK_WIFI:
            logger = Logger()
            logger.log_attendance()
        else:
            print('Looks like your are not in the office today')


# check_attendance = AttendanceChecker()
# check_attendance.check_wifi()