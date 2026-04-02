from pathlib import Path
import shutil

def get_unique_path(target_path: Path) -> Path:
    if not target_path.exists():
        return target_path
    
    stem = target_path.stem
    suffix = target_path.suffix
    parent = target_path.parent

    i = 1
    while True:
        candidate = parent / f"{stem}_{i}{suffix}"
        if not candidate.exists():
            return candidate
        i += 1

def move_file(file_path: Path, base_path: str, category: str, dry_run: bool = False):
    destination_dir = Path(base_path) / category
    destination_dir.mkdir(parents=True, exist_ok=True)

    target_path = get_unique_path(destination_dir / file_path.name)

    if dry_run:
        print(f"Would move: {file_path} -> {target_path}")
        return

    shutil.move(str(file_path), str(target_path))
    print(f"Moved: {file_path} -> {target_path}")