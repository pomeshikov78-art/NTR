#!/usr/bin/env python3
"""Extract readable text from DOCX files into UTF-8 staging files (stdlib only)."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import argparse, re

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

def extract(path: Path) -> str:
    with ZipFile(path) as z:
        names = set(z.namelist())
        parts = []
        for member in ("word/document.xml", "word/footnotes.xml", "word/endnotes.xml", "word/comments.xml"):
            if member not in names:
                continue
            root = ET.fromstring(z.read(member))
            for node in root.findall(".//w:p", NS):
                text = "".join(t.text or "" for t in node.findall(".//w:t", NS))
                if text.strip():
                    parts.append(text)
            if member == "word/document.xml":
                for table in root.findall(".//w:tbl", NS):
                    for row in table.findall("./w:tr", NS):
                        cells = []
                        for cell in row.findall("./w:tc", NS):
                            cells.append(" ".join("".join(t.text or "" for t in p.findall(".//w:t", NS)) for p in cell.findall(".//w:p", NS)))
                        if any(cells):
                            parts.append(" | ".join(cells))
        return "\n".join(parts)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", help="DOCX files")
    ap.add_argument("--out", default="03_База_знаний/staging", help="Output directory")
    args = ap.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    for raw in args.files:
        src = Path(raw)
        text = extract(src)
        target = out / (src.stem + ".txt")
        target.write_text(text, encoding="utf-8")
        print(f"{src}\t{len(text)} chars\t{target}")
if __name__ == "__main__":
    main()
