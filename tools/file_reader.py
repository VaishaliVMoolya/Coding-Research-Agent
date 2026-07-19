from pathlib import Path
from tools.logger import logger


MAX_FILE_SIZE = 100 * 1024  # 100 KB


def read_file(file_path: str) -> str:
    """
    Read a text file and return its contents.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is larger than 100 KB.
    """
    logger.log("read_file", file_path)
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    file_size = path.stat().st_size

    if file_size > MAX_FILE_SIZE:
        raise ValueError("File exceeds the 100 KB size limit.")

    return path.read_text(encoding="utf-8")