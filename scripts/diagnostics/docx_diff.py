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
import json
from difflib import SequenceMatcher
from pathlib import Path
from zipfile import ZipFile

from lxml import etree


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"w": W_NS, "a": A_NS, "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}


def normalize_text(text: str) -> str:
    return " ".join((text or "").split())


def load_document_root(docx_path: Path):
    with ZipFile(docx_path, "r") as zip_file:
        return etree.fromstring(zip_file.read("word/document.xml"))


def extract_paragraphs(docx_path: Path) -> list[dict[str, str]]:
    root = load_document_root(docx_path)
    rows: list[dict[str, str]] = []
    for paragraph in root.xpath(".//w:p", namespaces=NS):
        text = normalize_text("".join(paragraph.xpath(".//w:t/text() | .//w:delText/text()", namespaces=NS)))
        style_values = paragraph.xpath("./w:pPr/w:pStyle/@w:val", namespaces=NS)
        rows.append({"text": text, "style": style_values[0] if style_values else ""})
    return rows


def count_structures(docx_path: Path) -> dict[str, int]:
    root = load_document_root(docx_path)
    with ZipFile(docx_path, "r") as zip_file:
        media = len([name for name in zip_file.namelist() if name.startswith("word/media/")])
    return {
        "paragraphs": len(root.xpath(".//w:p", namespaces=NS)),
        "tables": len(root.xpath(".//w:tbl", namespaces=NS)),
        "drawings": len(root.xpath(".//w:drawing", namespaces=NS)),
        "embedded_images": len(root.xpath(".//a:blip[@r:embed]", namespaces=NS)),
        "media_parts": media,
    }


def compare_paragraph_text(before: list[dict[str, str]], after: list[dict[str, str]]) -> dict[str, object]:
    before_text = [item["text"] for item in before]
    after_text = [item["text"] for item in after]
    matcher = SequenceMatcher(a=before_text, b=after_text)
    summary = {"equal": 0, "replace": 0, "delete": 0, "insert": 0}
    samples: list[dict[str, object]] = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        summary[tag] += max(i2 - i1, j2 - j1)
        if tag != "equal" and len(samples) < 10:
            samples.append(
                {
                    "kind": tag,
                    "before_range": [i1 + 1, i2],
                    "after_range": [j1 + 1, j2],
                    "before": before_text[i1:i2][:3],
                    "after": after_text[j1:j2][:3],
                }
            )
    return {"summary": summary, "samples": samples}


def compare_styles(before: list[dict[str, str]], after: list[dict[str, str]]) -> list[dict[str, object]]:
    changes: list[dict[str, object]] = []
    for index, (left, right) in enumerate(zip(before, after), start=1):
        if left["text"] == right["text"] and left["style"] != right["style"]:
            changes.append(
                {
                    "paragraph": index,
                    "text": left["text"][:80],
                    "before_style": left["style"],
                    "after_style": right["style"],
                }
            )
        if len(changes) >= 20:
            break
    return changes


def diff_docx(before_path: Path, after_path: Path) -> dict[str, object]:
    before_paragraphs = extract_paragraphs(before_path)
    after_paragraphs = extract_paragraphs(after_path)
    before_counts = count_structures(before_path)
    after_counts = count_structures(after_path)
    return {
        "before": str(before_path),
        "after": str(after_path),
        "counts": {
            key: {"before": before_counts[key], "after": after_counts[key], "delta": after_counts[key] - before_counts[key]}
            for key in before_counts
        },
        "paragraph_text": compare_paragraph_text(before_paragraphs, after_paragraphs),
        "style_changes_same_text": compare_styles(before_paragraphs, after_paragraphs),
    }


def print_text(report: dict[str, object]) -> None:
    print(f"Before: {report['before']}")
    print(f"After:  {report['after']}")
    print("\n[counts]")
    counts = report["counts"]
    assert isinstance(counts, dict)
    for key, value in counts.items():
        assert isinstance(value, dict)
        print(f"- {key}: {value['before']} -> {value['after']} (delta {value['delta']})")
    paragraph_text = report["paragraph_text"]
    assert isinstance(paragraph_text, dict)
    print("\n[paragraph_text]")
    print(paragraph_text["summary"])
    for sample in paragraph_text["samples"]:
        print(f"- {sample}")
    style_changes = report["style_changes_same_text"]
    assert isinstance(style_changes, list)
    print("\n[style_changes_same_text]")
    print(f"- count_sampled: {len(style_changes)}")
    for item in style_changes[:10]:
        print(f"- {item}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare two DOCX files by paragraphs, styles, images, and tables.")
    parser.add_argument("before", type=Path, help="Original .docx file.")
    parser.add_argument("after", type=Path, help="Modified .docx file.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    report = diff_docx(args.before, args.after)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_text(report)


if __name__ == "__main__":
    main()
