from .wifi_check import WifiCheck
from .check_attendance_percentage import CheckAttendancePercentage


def main():
    print("\nChecking attendance...")
    checker = WifiCheck()
    checker.check_wifi()
    check_percentage = CheckAttendancePercentage()
    check_percentage.write_to_file()


if __name__ == "__main__":
    main()
