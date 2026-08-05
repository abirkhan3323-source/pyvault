# 🔐 PyVault — Developer CLI Toolkit

Multi-tool command-line utility for developers. Organize files, encrypt data, convert formats, batch rename, and compute hashes — all from one CLI.

## 🚀 Install

```bash
pip install -e .

# Optional: encryption support
pip install -e ".[crypto]"
```

## 🛠️ Commands

### 📂 Organize
Sort messy directories into categorized folders by file type.

```bash
pyvault organize ~/Downloads
pyvault organize . --dry-run   # Preview without touching files
```

Creates folders: `Images/`, `Documents/`, `Code/`, `Archives/`, `Audio/`, `Video/`, `Fonts/`, `Other/`

### 🔐 Encrypt / Decrypt
AES-256-CBC file encryption.

```bash
pyvault encrypt secret.txt --key "my-32-byte-key-here"
pyvault decrypt secret.txt.enc --key "my-32-byte-key-here"

# Or use env var
export PYVAULT_KEY="my-secret-key"
pyvault encrypt secret.txt
```

Requires: `pip install cryptography`

### 🔄 Convert
Convert between common formats.

```bash
pyvault convert README.md README.html          # Markdown → HTML
pyvault convert data.csv data.json              # CSV → JSON
pyvault convert config.json config.csv           # JSON → CSV
```

### 📝 Batch Rename
Rename files in bulk.

```bash
pyvault batch ./photos lower              # All lowercase
pyvault batch ./photos upper              # ALL UPPERCASE
pyvault batch ./docs prefix-ch1-          # Add prefix
pyvault batch ./exports suffix-_final     # Add suffix
pyvault batch ./downloads trim-spaces     # spaces → underscores
pyvault batch . lower --dry-run           # Preview only
```

### 🔑 Hash
Compute file checksums.

```bash
pyvault hash file.zip                     # SHA-256 (default)
pyvault hash file.zip --algo md5
pyvault hash file.zip --algo sha1
```

## 📁 Structure

```
pyvault/
├── pyvault/
│   ├── __init__.py
│   ├── __main__.py          # CLI entry point
│   └── commands/
│       ├── __init__.py
│       ├── organize.py      # File organizer
│       ├── encrypt.py       # AES encrypt/decrypt
│       ├── convert.py       # Format converter
│       ├── batch.py         # Batch renamer
│       └── hashing.py       # File hashing
├── pyproject.toml
└── README.md
```

## 📄 License

MIT

## Status
![GitHub stars](https://img.shields.io/github/stars/abirkhan3323-source/pyvault?style=social)
