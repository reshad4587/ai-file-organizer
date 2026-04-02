from pathlib import Path
from organizer.rules import categorize_file

def test_categorize_pdf():
    assert categorize_file(Path("resume.pdf")) == "documents"

def test_categorize_unknown_extension():
    assert categorize_file(Path("file.xyz")) == "other"