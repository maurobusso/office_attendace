from .app import AttendanceChecker

# check_attendance = AttendanceChecker()
# check_attendance.check_wifi()

def main():
    print("Checking attendance...")
    checker = AttendanceChecker()
    result = checker.check_wifi()
    print(f"Result: {result}")

if __name__ == "__main__":
    main()