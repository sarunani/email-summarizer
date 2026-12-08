
from pathlib import Path


def read_email(file_path: str) -> str:
    """
    Read email content from a text file.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Email file not found: {file_path}")

    content = path.read_text(encoding="utf-8").strip()

    if not content:
        raise ValueError("Email content is empty.")

    return content
