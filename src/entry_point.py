from .app import AttendanceChecker
from .check_attendance import CheckAverage


def main():
    print("Checking attendance...")
    checker = AttendanceChecker()
    result = checker.check_wifi()
    print(f"Result: {result}")
    check = CheckAverage()
    print(check.meeting_attendance())


if __name__ == "__main__":
    main()
