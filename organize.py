#!/usr/bin/env python3
"""File Organizer — sort a messy folder into category subfolders by extension."""

from __future__ import annotations

import argparse
import shutil
import sys
from collections import defaultdict
from pathlib import Path

CATEGORIES: dict[str, tuple[str, ...]] = {
    "Images":    (".jpg", ".jpeg", ".png", ".gif", ".webp", ".heic", ".bmp", ".svg", ".tiff"),
    "Videos":    (".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v", ".flv"),
    "Audio":     (".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac", ".opus"),
    "Documents": (".pdf", ".docx", ".doc", ".odt", ".rtf", ".txt", ".md", ".pages"),
    "Sheets":    (".xlsx", ".xls", ".csv", ".tsv", ".numbers", ".ods"),
    "Slides":    (".pptx", ".ppt", ".key", ".odp"),
    "Archives":  (".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".dmg", ".iso"),
    "Code":      (".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java", ".c", ".cpp",
                  ".h", ".hpp", ".rb", ".php", ".swift", ".kt", ".sh", ".html", ".css", ".json"),
    "Installers": (".exe", ".msi", ".pkg", ".deb", ".rpm", ".apk", ".appimage"),
    "Fonts":     (".ttf", ".otf", ".woff", ".woff2"),
    "Torrents":  (".torrent",),
}

EXT_TO_CATEGORY: dict[str, str] = {
    ext: cat for cat, exts in CATEGORIES.items() for ext in exts
}


def categorize(path: Path) -> str:
    return EXT_TO_CATEGORY.get(path.suffix.lower(), "Other")


def unique_target(target: Path) -> Path:
    if not target.exists():
        return target
    stem, suffix, parent = target.stem, target.suffix, target.parent
    counter = 1
    while True:
        candidate = parent / f"{stem} ({counter}){suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def organize(root: Path, dry_run: bool) -> tuple[int, dict[str, int]]:
    moved = 0
    by_category: dict[str, int] = defaultdict(int)

    for item in sorted(root.iterdir()):
        if item.is_dir() or item.name.startswith("."):
            continue
        if item.name == Path(__file__).name:
            continue

        category = categorize(item)
        dest_dir = root / category
        dest = unique_target(dest_dir / item.name)

        action = "would move" if dry_run else "moved"
        print(f"  [{category:10s}] {action}: {item.name} -> {dest.relative_to(root)}")

        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest))

        by_category[category] += 1
        moved += 1

    return moved, dict(by_category)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sort files in a folder into category subfolders.")
    parser.add_argument("path", nargs="?", default=".", help="folder to organize (default: cwd)")
    parser.add_argument("--dry-run", action="store_true", help="show plan without moving")
    args = parser.parse_args()

    root = Path(args.path).expanduser().resolve()
    if not root.is_dir():
        print(f"error: {root} is not a directory", file=sys.stderr)
        return 1

    print(f"organizing: {root}")
    print(f"mode: {'DRY RUN' if args.dry_run else 'LIVE'}")
    print()

    total, by_cat = organize(root, args.dry_run)

    print()
    print(f"summary: {total} files {'would be ' if args.dry_run else ''}sorted")
    for cat, n in sorted(by_cat.items(), key=lambda kv: -kv[1]):
        print(f"  {cat:10s} {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
