import subprocess
from typing import Optional
from .config import WORK_WIFI
from .logger import Logger
from .utils.time_provider import now


class WifiCheck:
    def __init__(self, wifi_interface: str = "en0", wifi_name: str = WORK_WIFI) -> None:
        self.wifi_interface = wifi_interface
        self.wifi_name = wifi_name
        self.date = now()

    def get_current_ssid(self):
        # this will work now
        command = """en="$(networksetup -listallhardwareports | awk '/Wi-Fi|AirPort/{getline; print $NF}')"; ipconfig getsummary "$en" | grep -Fxq "  Active : FALSE" || networksetup -listpreferredwirelessnetworks "$en" | sed -n '2s/^\t//p'"""
        # command = "system_profiler SPAirPortDataType | awk '/Current Network/ {getline;$1=$1;print $0 | \"tr -d ':'\";exit}'"

        try:
            result = subprocess.run(
                command,
                shell=True,  # Necessary for pipes and complex commands
                capture_output=True,  # Captures stdout and stderr
                text=True,  # Decodes stdout/stderr as text
                check=True,  # Raises an exception if the command fails
            )
            # print(f"Result from the awk command: {result}")
            return result.stdout.strip()
        except subprocess.CalledProcessError:
            # this never runs because if not connected awk return an empty string i think
            return "Not connected to wifi"

    def check_wifi(self) -> str:
        current_wifi = self.get_current_ssid()

        if current_wifi.strip() == self.wifi_name.strip():
            logger = Logger(self.date)
            logger.log_attendance()
            return f"current_wifi matches {self.wifi_name.strip()}"
        else:
            return f"current_wifi is {current_wifi} so looks like your are not in the office today {self.date}"
