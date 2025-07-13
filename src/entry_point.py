from .app import AttendanceChecker


def main():
    print("Checking attendance...")
    checker = AttendanceChecker()
    result = checker.check_wifi()
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
