"""Batch file renamer."""

from pathlib import Path


def run(directory: str, pattern: str, dry_run: bool = False) -> None:
    target = Path(directory).resolve()
    if not target.is_dir():
        print(f"❌ Directory not found: {target}")
        return

    files = sorted([f for f in target.iterdir() if f.is_file()])
    if not files:
        print("📂 No files to rename.")
        return

    renamed = 0
    for f in files:
        stem, ext = f.stem, f.suffix
        new_stem = stem

        if pattern == "lower":
            new_stem = stem.lower()
        elif pattern == "upper":
            new_stem = stem.upper()
        elif pattern.startswith("prefix-"):
            prefix = pattern.removeprefix("prefix-")
            new_stem = f"{prefix}{stem}"
        elif pattern.startswith("suffix-"):
            suffix = pattern.removeprefix("suffix-")
            new_stem = f"{stem}{suffix}"
        elif pattern == "trim-spaces":
            new_stem = stem.replace(" ", "_").replace("-", "_")
        else:
            print(f"❌ Unknown pattern: {pattern}")
            return

        new_name = f"{new_stem}{ext}"
        if new_name == f.name:
            continue

        if dry_run:
            print(f"  {f.name} → {new_name}")
        else:
            f.rename(target / new_name)
        renamed += 1

    action = "Would rename" if dry_run else "Renamed"
    print(f"✅ {action} {renamed} files")
