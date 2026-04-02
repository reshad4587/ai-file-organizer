from pathlib import Path

def scan_folder(path: str):
    root = Path(path)
    return [str(p) for p in root.rglob("*") if p.is_file()]