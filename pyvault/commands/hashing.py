"""File hashing — MD5, SHA-1, SHA-256."""

import hashlib
from pathlib import Path


def run(filepath: str, algo: str) -> None:
    path = Path(filepath).resolve()
    if not path.is_file():
        print(f"❌ File not found: {path}")
        return

    h = hashlib.new(algo)
    chunk_size = 8192
    size = path.stat().st_size
    read = 0

    with path.open("rb") as f:
        while chunk := f.read(chunk_size):
            h.update(chunk)
            read += len(chunk)
            pct = int(read / size * 100) if size else 100
            print(f"\r⏳ Hashing... {pct}%", end="", flush=True)

    print(f"\r✅ {algo.upper()}: {h.hexdigest()}  ")
