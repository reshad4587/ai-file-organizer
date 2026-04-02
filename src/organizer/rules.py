from pathlib import Path
from organizer.config import EXTENSION_MAP, DEFAULT_CATEGORY

def categorize_file(file_path: Path) -> str:
    ext = file_path.suffix.lower()
    return EXTENSION_MAP.get(ext, DEFAULT_CATEGORY)