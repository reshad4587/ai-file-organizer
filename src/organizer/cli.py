import argparse

def build_parser():
    parser = argparse.ArgumentParser(prog="organizer")
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan_parser = subparsers.add_parser("scan")
    scan_parser.add_argument("path")

    sort_parser = subparsers.add_parser("sort")
    sort_parser.add_argument("path")
    sort_parser.add_argument("--dry-run", action="store_true")

    return parser