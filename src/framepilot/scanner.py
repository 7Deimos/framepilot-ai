"""Local media discovery and inventory generation."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

VIDEO = {".3g2", ".3gp", ".avi", ".flv", ".m2ts", ".m4v", ".mkv", ".mov", ".mp4", ".mpeg", ".mpg", ".mts", ".webm", ".wmv"}
AUDIO = {".aif", ".aiff", ".flac", ".m4a", ".mp3", ".ogg", ".wav", ".wma"}
IMAGE = {".bmp", ".gif", ".heic", ".jpeg", ".jpg", ".png", ".psd", ".tif", ".tiff", ".webp"}


def classify_file(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in VIDEO:
        return "video"
    if ext in AUDIO:
        return "audio"
    if ext in IMAGE:
        return "image"
    return "other"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scan_directory(directory: str | Path, *, include_hashes: bool = False) -> dict[str, Any]:
    """Inventory regular files under a directory. Symlinks are not followed."""
    root = Path(directory).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Directory does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Not a directory: {root}")

    records = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        try:
            stat = path.stat()
            record = {
                "name": path.name,
                "path": path.relative_to(root).as_posix(),
                "extension": path.suffix.lower(),
                "category": classify_file(path),
                "size_bytes": stat.st_size,
                "modified_time": stat.st_mtime,
            }
            if include_hashes:
                record["sha256"] = sha256_file(path)
            records.append(record)
        except OSError:
            continue

    counts = {kind: sum(r["category"] == kind for r in records)
              for kind in ("video", "audio", "image", "other")}
    return {
        "root": str(root),
        "file_count": len(records),
        "total_size_bytes": sum(r["size_bytes"] for r in records),
        "counts_by_category": counts,
        "files": records,
    }


def find_duplicates(files: list[dict[str, Any]]) -> list[list[str]]:
    """Group file paths with identical SHA-256 hashes."""
    groups: dict[str, list[str]] = {}
    for record in files:
        if record.get("sha256"):
            groups.setdefault(record["sha256"], []).append(record["path"])
    return [paths for paths in groups.values() if len(paths) > 1]
