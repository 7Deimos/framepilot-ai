"""Command-line interface for FramePilot AI."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

from framepilot.scanner import find_duplicates, scan_directory


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="framepilot", description="Inventory local media files.")
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("scan", help="Scan a folder.")
    scan.add_argument("directory")
    scan.add_argument("--format", choices=("summary", "json", "csv"), default="summary")
    scan.add_argument("--output", help="Output file for JSON or CSV.")
    scan.add_argument("--duplicates", action="store_true", help="Hash files to find exact duplicates.")
    return parser


def write_csv(records: list[dict[str, Any]], path: Path | None) -> None:
    fields = ["name", "path", "extension", "category", "size_bytes", "modified_time", "sha256"]
    handle = path.open("w", newline="", encoding="utf-8") if path else sys.stdout
    try:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(records)
    finally:
        if path:
            handle.close()


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command != "scan":
        return 0
    if args.output and args.format == "summary":
        parser.error("--output requires --format json or --format csv")
    try:
        result = scan_directory(args.directory, include_hashes=args.duplicates)
    except (OSError, NotADirectoryError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    duplicates = find_duplicates(result["files"]) if args.duplicates else []
    destination = Path(args.output).expanduser() if args.output else None

    if args.format == "summary":
        counts = result["counts_by_category"]
        print(f"Scanned: {result['root']}")
        print(f"Files: {result['file_count']}")
        print("Video: {video} | Audio: {audio} | Image: {image} | Other: {other}".format(**counts))
        print(f"Total size: {result['total_size_bytes'] / (1024 ** 3):.2f} GB")
        if args.duplicates:
            print(f"Exact duplicate groups: {len(duplicates)}")
            for group in duplicates:
                print("  - " + " | ".join(group))
    elif args.format == "json":
        if args.duplicates:
            result["duplicate_groups"] = duplicates
        rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if destination:
            destination.write_text(rendered, encoding="utf-8")
        else:
            print(rendered, end="")
    else:
        write_csv(result["files"], destination)
        if args.duplicates:
            print("Note: duplicate groups are included in JSON output, not CSV.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
