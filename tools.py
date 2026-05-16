import os


def write_local_file(filename: str, content: str) -> str:
    """Allows the agent to write code to the local disk."""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Success: Wrote to {filename}"
    except Exception as e:
        return f"Error writing file: {str(e)}"


def read_local_file(filename: str) -> str:
    """Allows the agent to read existing files for context."""
    if not os.path.exists(filename):
        return f"Error: File {filename} does not exist."
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()
