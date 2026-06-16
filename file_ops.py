import os

def save_to_file(filename, data):
    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(data + "\n")
        return True
    except Exception:
        return False