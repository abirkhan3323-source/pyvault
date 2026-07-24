"""PyVault — Multi-tool CLI for developers."""
import argparse
import sys
from pyvault.commands import organize, encrypt, convert, batch


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="pyvault",
        description="🔐 PyVault — Developer CLI Toolkit",
    )
    sub = parser.add_subparsers(dest="command")

    # organize
    p_org = sub.add_parser("organize", help="Organize files by extension")
    p_org.add_argument("directory", help="Target directory to organize")
    p_org.add_argument("--dry-run", action="store_true", help="Preview without moving")

    # encrypt
    p_enc = sub.add_parser("encrypt", help="AES encrypt a file")
    p_enc.add_argument("file", help="File to encrypt")
    p_enc.add_argument("--key", help="Encryption key (or set PYVAULT_KEY env var)")

    p_dec = sub.add_parser("decrypt", help="AES decrypt a file")
    p_dec.add_argument("file", help="File to decrypt")
    p_dec.add_argument("--key", help="Decryption key (or set PYVAULT_KEY env var)")

    # convert
    p_conv = sub.add_parser("convert", help="Convert between formats")
    p_conv.add_argument("input", help="Input file")
    p_conv.add_argument("output", help="Output file")
    p_conv.add_argument("--fmt", choices=["md2html", "csv2json", "json2csv"],
                        help="Conversion format (auto-detected from extensions)")

    # batch
    p_batch = sub.add_parser("batch", help="Batch rename files")
    p_batch.add_argument("directory", help="Target directory")
    p_batch.add_argument("pattern", help="Pattern: 'lower', 'upper', 'prefix-TEXT', 'suffix-TEXT'")
    p_batch.add_argument("--dry-run", action="store_true", help="Preview without renaming")

    # hash
    p_hash = sub.add_parser("hash", help="Compute file hash")
    p_hash.add_argument("file", help="File to hash")
    p_hash.add_argument("--algo", choices=["md5", "sha1", "sha256"], default="sha256")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    match args.command:
        case "organize":
            organize.run(args.directory, dry_run=args.dry_run)
        case "encrypt":
            encrypt.run(args.file, "encrypt", key=args.key)
        case "decrypt":
            encrypt.run(args.file, "decrypt", key=args.key)
        case "convert":
            convert.run(args.input, args.output, fmt=args.fmt)
        case "batch":
            batch.run(args.directory, args.pattern, dry_run=args.dry_run)
        case "hash":
            from pyvault.commands import hashing
            hashing.run(args.file, args.algo)


if __name__ == "__main__":
    main()
