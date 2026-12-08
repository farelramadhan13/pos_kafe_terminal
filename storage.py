import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


def data_path(filename):
    return os.path.join(DATA_DIR, filename)


def load_json(filename, default):
    path = data_path(filename)
    if not os.path.exists(path):
        return default

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return default


def save_json(filename, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    path = data_path(filename)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
