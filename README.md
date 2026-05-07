# Office Attendance Tracker

## What is this project?

This is a personal project I created to automate office attendance tracking without relying on manual check-ins (e.g., Google Calendar). It runs as a background daemon on macOS, checks WiFi connectivity to detect office presence, and logs attendance data for monthly reporting.

**Key Technologies**: Python 3.12+, macOS LaunchD, pathlib (stdlib-only for portability).

## Features

- **Automated Detection**: Checks WiFi SSID to determine if you're in the office.
- **Daily Logging**: Records presence with timestamps.
- **Monthly Reporting**: Calculates attendance percentage, excluding weekends.
- **Cross-Platform Path Handling**: Uses `pathlib` for robust file operations.
- **Testable Design**: Dependency injection and time abstraction for easy testing.
- **CI/CD Pipeline**: Automated testing, linting, and formatting via GitHub Actions.

## Architecture

The project follows a modular, single-responsibility design:

- **`main.py`**: Entry point that orchestrates WiFi check, logging, and reporting.
- **`wifi_check.py`**: Handles WiFi SSID detection via shell commands.
- **`logger.py`**: Manages file-based attendance logging.
- **`check_attendance_percentage.py`**: Computes monthly metrics.
- **`file_handler.py`**: Utility for directory/file creation.
- **`utils/`**: Date formatting and time provider (abstracted for testability).
- **`config.py`**: Centralized configuration (you create this file).
- **`tests/`**: Unit tests with mocking for isolation.

**Design Decisions** (Interview-Worthy):

- **File-Based Storage**: Simple and dependency-free, but not scalable for large datasets (consider SQLite for future).
- **Stdlib-Only**: No external runtime deps for portability; dev tools separated.
- **LaunchD Integration**: macOS-native scheduling; not cross-platform (Windows alternative: Task Scheduler).
- **Error Handling**: Basic; could be improved with retries and logging.

## Setup

1. **Clone and Install Dependencies**:
   ```bash
   git clone <repo-url>
   cd office_attendance
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   pip install -r requirements.txt  # Empty (stdlib-only)
   pip install -r requirements-dev.txt  # For development
   ```

# Set up

runs
`pip install -r requirements.txt`

create your venv
`python -m venv venv`

First thing you need to do is to create a `config.py` file in the src folder
I set 2 constant:
WORK_WIFI -> The name of the wifi of your workplace
BASE_DIR -> The directory where the logged attendance dates will be recorded

# Create Configuration

Copy or create `src/config.py` with

```
WORK_WIFI = "YourOfficeWiFiSSID"  # Replace with your office WiFi name
BASE_DIR = "/path/to/your/logs"     # Directory for attendance logs
MINIMUM_ATTENDANCE = 80             # Minimum attendance percentage
```

# Launcd

To run this program automatically I used LaunchD [https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html]
(Unfortunatelly this means it would not work on a windows machine.)

To change the schedule go on `/schedule/com.mauro.attendance.plist` and make all the necessary changes for when you want it to run.

The `com.mauro.attendance.plist` is on this repo only for version control, when you want to actually schedule it you need to copy it to `~/Library/LaunchAgents/`.
I created a script for that so you can simply run `bin/reload`.

At the moment `com.mauro.attendance.plist` will run Run every weekday Mon to Fri at 11am.

I you want to manually trigger an execution, run this command `launchctl start com.mauro.attendance`

this is where i found the commnad to get the SSID
https://stackoverflow.com/questions/78994709/how-to-get-the-current-wi-fi-ssid-in-swift-on-macos

Similar thing for testing but remeber to unload the job after.

To check the list of processes run `launchctl list | grep com.mauro.attendance`

-       1       com.mauro.attendance.test
-       0       com.mauro.attendance

A positive number (like 1 for com.mauro.attendance.test): This is the Process ID (PID) of the running process. It means the service is currently loaded and actively running.
0 (like for com.mauro.attendance): This is a status code, not a PID. It usually means the service is loaded but not currently running. It might be stopped, or it's a "LaunchAgent" that runs on demand (e.g., when an event occurs, or at a specific time) but isn't active right now.

# Tests

To run the test remeber to

activate venv with `source venv/bin/activate`
run `pytest`
then `deactivate`

to check if venv is active `echo $VIRTUAL_ENV`

to run manually the program run `python3 -m src.main`

To have a better view of logs go on Console.app -> log reports -> launchd.log

# Usage Examples

View Logs: Check files in BASE_DIR (e.g., 2023/10/attendance_2023_10.txt).
Monthly Report: Run python -m src.main on the last day of the month.
Debug WiFi: Manually run python -c "from src.wifi_check import WifiCheck; print(WifiCheck().get_current_ssid())".

# Troubleshooting

Import Error: Ensure logger.py imports from .file_handler (not .path_handler).
WiFi Not Detected: Check SSID in config; test with airport -I | awk '/ SSID/ {print substr($0, index($0, $2))}'.
Permissions: Ensure BASE_DIR is writable; run with sudo if needed.
LaunchD Issues: Check launchctl list; reload with reload.
Tests Fail: Activate venv; ensure deps installed.

# Limitations

macOS-Only: LaunchD is Apple-specific.
WiFi Dependency: Assumes office WiFi is unique; may fail with VPNs or shared networks.
No Bank Holidays: Attendance calc doesn't account for holidays (inflates percentages).
File Scanning: Duplicate checks are O(n); slow for large logs.
No Multi-Device Sync: Single-device logging only.

# improvements

- Fix critical import bug - Correct the import in logger.py from .path_handler to .file_handler to prevent runtime errors.
- Add type hints throughout codebase - Implement PEP 484 type annotations for all functions and methods to improve readability and catch type errors.
- Extract magic strings - Create constants for repeated strings like attendance markers to follow DRY principles.
- Improve error handling - Add proper exception handling in WiFi detection and file operations, with custom exceptions where appropriate.
- Consolidate FileHandler methods - Merge redundant directory/file creation methods into a more flexible single method.
- Enhance WiFi detection reliability - Replace fragile shell command with more robust system_profiler approach and fix error handling.
- Add comprehensive docstrings - Implement Google-style docstrings for all public functions with Args, Returns, and Examples.
- Expand test coverage - Add integration tests, error scenario tests, and tests for FileHandler; improve duplicate detection efficiency.
- Update configuration management - Externalize hardcoded paths and make config more flexible for different environments.
- Implement proper logging - Replace print statements with logging module for better observability.
