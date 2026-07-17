from pathlib import Path
import shutil

def move_file(file: Path, destination: Path) -> None:
    shutil.move(file, destination / file.name)