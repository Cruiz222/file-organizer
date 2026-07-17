from pathlib import Path
from config import FILE_TYPES

def get_category(file: Path) -> str:
    extension = file.suffix.lower()

    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category
        
    return "Others"    