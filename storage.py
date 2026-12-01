# storage.py
# Read and write JSON files in the data/ folder.

import json
import os

# The data/ folder lives next to this file.
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


def data_path(filename):
    """Return the full path of a file inside the data/ folder."""
    return os.path.join(DATA_DIR, filename)


def load_json(filename, default):
    """Read a JSON file. Return `default` if the file is missing or broken."""
    path = data_path(filename)
    if not os.path.exists(path):
        return default

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return default


def save_json(filename, data):
    """Write `data` to a JSON file, creating the data/ folder if needed."""
    os.makedirs(DATA_DIR, exist_ok=True)
    path = data_path(filename)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
