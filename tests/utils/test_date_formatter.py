from src.utils.date_formatter import get_day_letter, get_day_number, get_month, get_year, format_date, get_filename, get_dir_path, get_file_path
from datetime import datetime

MOCK_DATE = datetime(2025, 7, 18)

def test_get_day_letter():
    result = get_day_letter(MOCK_DATE)
    assert result == "Fri"

def test_get_day_number():
    result = get_day_number(MOCK_DATE)
    assert result == "18"

def test_get_month():
    result = get_month(MOCK_DATE)
    assert result == "Jul"

def test_get_year():
    result = get_year(MOCK_DATE)
    assert result == 2025

def test_format_date():
    result = format_date(MOCK_DATE)
    assert result == "Fri-18-Jul"

def test_get_filename():
    result = get_filename(MOCK_DATE)
    assert result == "Jul_2025.txt"

def test_get_dir_path(monkeypatch):
    monkeypatch.setattr('src.utils.date_formatter.BASE_DIR', "/fake/base")
    result = get_dir_path(MOCK_DATE)
    assert result == "/fake/base/2025"

def test_get_file_path(monkeypatch):
    monkeypatch.setattr('src.utils.date_formatter.BASE_DIR', "/fake/base")
    result = get_file_path(MOCK_DATE)
    assert result == "/fake/base/2025/Jul_2025.txt"
