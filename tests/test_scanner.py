from pathlib import Path
from organizer.scanner import scan_folder

def test_scan_folder(tmp_path):
    (tmp_path / "a.txt").write_text("hello")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.txt").write_text("world")

    files = scan_folder(str(tmp_path))

        assert len(files) == 2
        assert all(p.is_file() for p in files)