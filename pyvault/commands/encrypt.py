"""AES file encryption/decryption via cryptography library."""

import os
import sys
from pathlib import Path


def _get_key(key: str | None) -> bytes:
    if key:
        raw = key.encode()
    else:
        raw = os.environ.get("PYVAULT_KEY", "").encode()
    if not raw:
        print("❌ No key provided. Use --key or set PYVAULT_KEY env var.")
        sys.exit(1)
    # Pad or truncate to 32 bytes for AES-256
    if len(raw) < 32:
        raw = raw.ljust(32, b"\x00")
    return raw[:32]


def run(filepath: str, mode: str, key: str | None = None) -> None:
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.backends import default_backend
    except ImportError:
        print("❌ Install cryptography: pip install cryptography")
        sys.exit(1)

    path = Path(filepath).resolve()
    if not path.is_file():
        print(f"❌ File not found: {path}")
        return

    key_bytes = _get_key(key)
    iv = b"\x00" * 16  # In production, use random IV per file

    data = path.read_bytes()

    if mode == "encrypt":
        # PKCS7 pad
        pad_len = 16 - (len(data) % 16)
        data += bytes([pad_len]) * pad_len

        cipher = Cipher(algorithms.AES(key_bytes), modes.CBC(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        result = encryptor.update(data) + encryptor.finalize()
        out_path = path.with_suffix(path.suffix + ".enc")
        out_path.write_bytes(result)
        print(f"🔐 Encrypted: {path.name} → {out_path.name}")
    else:
        cipher = Cipher(algorithms.AES(key_bytes), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        result = decryptor.update(data) + decryptor.finalize()
        # Remove PKCS7 padding
        result = result[: -result[-1]]
        out_path = path.with_suffix("").with_name(path.stem) if path.suffix == ".enc" else path.with_suffix(".dec")
        out_path.write_bytes(result)
        print(f"🔓 Decrypted: {path.name} → {out_path.name}")
