from .wifi_check import WifiCheck
from .check_attendance_percentage import CheckAttendancePercentage
from .utils.date_formatter import get_file_path
from .utils.time_provider import now
from .file_handler import FileHandler


def main():
    print("\nChecking attendance...")

    # 1. Setup the environment immediately
    today = now()
    file_path = get_file_path(today)
    FileHandler.ensure_path_exists(file_path)

    # 2. Proceed with logic
    checker = WifiCheck()
    checker.check_wifi()

    # 3. This will no longer crash because FileHandler created the file!
    check_percentage = CheckAttendancePercentage()
    check_percentage.write_to_file()

    print("\nAll Done!!")


if __name__ == "__main__":
    main()
