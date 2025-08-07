import os
from typing import List

def read_file(path: str) -> str:
    """
    Reads the contents of a file.
    """
    try:
        with open(path, "r") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

def write_file(path: str, content: str) -> str:
    """
    Writes content to a file.
    """
    try:
        with open(path, "w") as f:
            f.write(content)
        return f"File {path} written successfully."
    except Exception as e:
        return f"Error writing file: {e}"

def list_files(path: str) -> List[str]:
    """
    Lists the files in a directory.
    """
    try:
        return os.listdir(path)
    except Exception as e:
        return [f"Error listing files: {e}"]
