from organizer.cli import build_parser
from organizer.scanner import scan_folder
from organizer.rules import categorize_file
from organizer.mover import move_file
from pathlib import Path

def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "scan":
        files = scan_folder(args.path)
        print(f"Found {len(files)} files")
        for f in files:
            print(f)

    elif args.command == "sort":
        files = scan_folder(args.path)
        print(f"Found {len(files)} files")

        for f in files:
            file_path = Path(f)
            category = categorize_file(file_path)
            move_file(file_path, args.path, category, dry_run=args.dry_run)


if __name__ == "__main__":
    main()