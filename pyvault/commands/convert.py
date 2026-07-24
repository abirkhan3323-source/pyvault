"""Format converter: md2html, csv2json, json2csv."""

import csv
import json
import sys
from io import StringIO
from pathlib import Path


def run(input_path: str, output_path: str, fmt: str | None = None) -> None:
    inp = Path(input_path).resolve()
    out = Path(output_path).resolve()

    if not inp.is_file():
        print(f"❌ Input file not found: {inp}")
        return

    # Auto-detect format from extensions
    if fmt is None:
        in_ext = inp.suffix.lower()
        out_ext = out.suffix.lower()
        if in_ext == ".md" and out_ext in (".html", ".htm"):
            fmt = "md2html"
        elif in_ext == ".csv" and out_ext == ".json":
            fmt = "csv2json"
        elif in_ext == ".json" and out_ext == ".csv":
            fmt = "json2csv"
        else:
            print(f"❌ Could not detect conversion format. Use --fmt.")
            return

    match fmt:
        case "md2html":
            _md2html(inp, out)
        case "csv2json":
            _csv2json(inp, out)
        case "json2csv":
            _json2csv(inp, out)


def _md2html(inp: Path, out: Path) -> None:
    text = inp.read_text(encoding="utf-8")
    html = _basic_md_to_html(text)
    html = f"<!DOCTYPE html>\n<html>\n<head><meta charset='utf-8'><title>{inp.stem}</title></head>\n<body>\n{html}\n</body>\n</html>"
    out.write_text(html, encoding="utf-8")
    print(f"✅ Converted: {inp.name} → {out.name}")


def _basic_md_to_html(text: str) -> str:
    import re
    lines = text.split("\n")
    result = []
    in_code = False

    for line in lines:
        if line.startswith("```"):
            in_code = not in_code
            result.append("<pre><code>" if in_code else "</code></pre>")
            continue
        if in_code:
            result.append(line)
            continue
        if line.startswith("# "):
            result.append(f"<h1>{line[2:]}</h1>")
        elif line.startswith("## "):
            result.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith("### "):
            result.append(f"<h3>{line[4:]}</h3>")
        elif line.startswith("- "):
            result.append(f"<li>{line[2:]}</li>")
        elif line.strip() == "":
            result.append("<br>")
        else:
            line = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", line)
            line = re.sub(r"`(.+?)`", r"<code>\1</code>", line)
            line = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', line)
            result.append(f"<p>{line}</p>")

    return "\n".join(result)


def _csv2json(inp: Path, out: Path) -> None:
    reader = csv.DictReader(inp.open(encoding="utf-8"))
    rows = list(reader)
    out.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"✅ Converted: {inp.name} ({len(rows)} rows) → {out.name}")


def _json2csv(inp: Path, out: Path) -> None:
    data = json.loads(inp.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        print("❌ JSON must be an array of objects.")
        sys.exit(1)
    if not data:
        print("⚠️ Empty array, writing headers only.")
        return
    writer = csv.DictWriter(out.open("w", encoding="utf-8", newline=""), fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)
    print(f"✅ Converted: {inp.name} ({len(data)} rows) → {out.name}")
