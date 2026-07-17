from pathlib import Path

def create_category_folder(base_path: Path, category: Path) -> None:
    destination = base_path / category

    destination.mkdir(parents=True, exist_ok=True)
    return destination