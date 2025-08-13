# file_manager.py
import json
import os

DATA_FILE = "data.json"


def load_data():
    """JSON fayldan ma'lumotlarni yuklash."""
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


def save_data(data):
    """Ma'lumotlarni JSON faylga saqlash."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
