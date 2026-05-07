import os
from pathlib import Path


class FileHandler:
    @staticmethod
    def ensure_path_exists(file_path: str):
        """
        Checks if the directory exists, creates it if not.
        Checks if the file exists, creates it if not.
        """
        # Convert string to Path object for easier manipulation
        path = Path(file_path)

        # 1. Get the parent directory (e.g., .../office_attendance/2026)
        directory = path.parent

        # 2. Create directory if it doesn't exist
        if not directory.exists():
            directory.mkdir(parents=True, exist_ok=True)
            print(f"Created directory: {directory}")

        # 3. Create the file if it doesn't exist
        if not path.exists():
            path.touch()  # Creates an empty file
            print(f"Created file: {path}")

    @staticmethod
    def get_safe_home_path(*args):
        """
        Dynamically builds a path starting from the user's home directory.
        Usage: get_safe_home_path("office_attendance", "2026", "May.txt")
        """
        return os.path.join(Path.home(), *args)
