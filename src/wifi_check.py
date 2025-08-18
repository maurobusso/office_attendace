import subprocess
from subprocess import PIPE
from .config import WORK_WIFI
from .logger import Logger
from .utils.time_provider import now

class WifiCheck:
    def __init__(self, wifi_interface="en0", wifi_name=WORK_WIFI):
        self.wifi_interface = wifi_interface
        self.wifi_name = wifi_name
        self.date = now()

    def get_wifi_list(self):
        wifi_list = subprocess.check_output(
            ["networksetup", "-listpreferredwirelessnetworks", self.wifi_interface],
            encoding="utf8",
            stderr=PIPE,
        )
        lines = [line.strip() for line in wifi_list.strip().split("\n")]
        return lines

    def check_wifi(self):
        wifi_list = self.get_wifi_list()
        # is not ideal but is a safer way to check wifi ssid witout using sudo wdutil info
        # which allows the app to access the location pretty much
        if self.wifi_name in wifi_list:
            logger = Logger(self.date)
            logger.log_attendance()
            return "Attendance logged successfully."
        else:
            return f"Looks like your are not in the office today {self.date}"

    # def get_connected_wifi_ssid(self):
    #     wifi_list = self.get_wifi_list()

    #     if len(wifi_list) < 2:
    #         return "Warning: no wifi available to connect."
    #     else:
    #         current_network_ssid = wifi_list[1].replace("\t", "")
    #         return current_network_ssid

    # def check_wifi(self):
    #     current_wifi = self.get_connected_wifi_ssid()

    #     if current_wifi.strip() == self.wifi_name.strip():
    #         logger = Logger(self.date)
    #         logger.log_attendance()
    #         return "Attendance logged successfully."
    #     else:
    #         return f"Looks like your are not in the office today {self.date}"
