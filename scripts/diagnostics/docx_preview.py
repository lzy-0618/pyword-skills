from __future__ import annotations

from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
import argparse
from pathlib import Path
from zipfile import ZipFile

from lxml import etree


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}


def normalize_text(text: str) -> str:
    return " ".join((text or "").split())


def paragraph_text(paragraph) -> str:
    pieces: list[str] = []
    for node in paragraph.iter():
        if node.tag in {f"{{{W_NS}}}t", f"{{{W_NS}}}delText"} and node.text:
            pieces.append(node.text)
        elif node.tag == f"{{{W_NS}}}tab":
            pieces.append("\t")
        elif node.tag == f"{{{W_NS}}}br":
            pieces.append("\n")
    return normalize_text("".join(pieces))


def part_preview(zip_file: ZipFile, part_name: str) -> list[str]:
    if part_name not in zip_file.namelist():
        return []
    root = etree.fromstring(zip_file.read(part_name))
    lines: list[str] = []
    for paragraph in root.xpath(".//w:p", namespaces=NS):
        text = paragraph_text(paragraph)
        if text:
            lines.append(text)
    return lines


def preview_docx(
    docx_path: Path,
    include_headers: bool = False,
    include_comments: bool = False,
    max_lines: int | None = None,
) -> str:
    sections: list[tuple[str, list[str]]] = []
    with ZipFile(docx_path, "r") as zip_file:
        sections.append(("document", part_preview(zip_file, "word/document.xml")))

        if include_headers:
            for part_name in sorted(zip_file.namelist()):
                if part_name.startswith("word/header") and part_name.endswith(".xml"):
                    sections.append((part_name, part_preview(zip_file, part_name)))
                elif part_name.startswith("word/footer") and part_name.endswith(".xml"):
                    sections.append((part_name, part_preview(zip_file, part_name)))

        if include_comments:
            sections.append(("comments", part_preview(zip_file, "word/comments.xml")))

    output_lines: list[str] = []
    remaining = max_lines
    for title, lines in sections:
        if not lines:
            continue
        output_lines.append(f"## {title}")
        for line in lines:
            if remaining is not None and remaining <= 0:
                output_lines.append("...")
                return "\n".join(output_lines)
            output_lines.append(line)
            if remaining is not None:
                remaining -= 1
        output_lines.append("")
    return "\n".join(output_lines).rstrip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract a plain-text preview from a DOCX package.")
    parser.add_argument("input", type=Path, help="Input .docx file.")
    parser.add_argument("-o", "--output", type=Path, help="Optional output .txt path.")
    parser.add_argument("--include-headers", action="store_true", help="Include header/footer parts.")
    parser.add_argument("--include-comments", action="store_true", help="Include comments.xml text.")
    parser.add_argument("--max-lines", type=int, help="Limit preview lines.")
    args = parser.parse_args()

    text = preview_docx(args.input, args.include_headers, args.include_comments, args.max_lines)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
        print(f"已输出纯文本预览: {args.output}")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
