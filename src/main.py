from .wifi_check import WifiCheck
from .check_attendance_percentage import CheckAttendancePercentage


def main():
    print("Checking attendance...")
    checker = WifiCheck()
    result = checker.check_wifi()
    print(f"Result: {result}")
    summary = CheckAttendancePercentage()
    summary.write_summary_to_file()


if __name__ == "__main__":
    main()
