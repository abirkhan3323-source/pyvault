"""File organizer — sorts files into folders by extension."""

import os
import shutil
from pathlib import Path


CATEGORIES: dict[str, str] = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp", ".bmp", ".ico"},
    "Documents": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".md", ".csv"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".yaml", ".yml", ".toml"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
    "Video": {".mp4", ".mkv", ".avi", ".mov", ".webm", ".flv"},
    "Fonts": {".ttf", ".otf", ".woff", ".woff2"},
}


def categorize(ext: str) -> str:
    ext = ext.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"


def run(directory: str, dry_run: bool = False) -> None:
    target = Path(directory).resolve()
    if not target.is_dir():
        print(f"❌ Directory not found: {target}")
        return

    files = [f for f in target.iterdir() if f.is_file() and not f.name.startswith(".")]
    if not files:
        print(f"📂 No files to organize in {target}")
        return

    moved = 0
    for f in files:
        category = categorize(f.suffix)
        dest_dir = target / category
        dest = dest_dir / f.name

        if dry_run:
            print(f"  {f.name} → {category}/")
        else:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(f), str(dest))
        moved += 1

    action = "Would organize" if dry_run else "Organized"
    print(f"✅ {action} {moved} files into {len(CATEGORIES) + 1} categories")
