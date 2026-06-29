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
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from lxml import etree


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
NS = {"w": W_NS, "a": A_NS, "pr": REL_NS, "ct": CT_NS}


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_xml(zip_file: ZipFile, name: str):
    if name not in zip_file.namelist():
        return None
    return etree.fromstring(zip_file.read(name))


def analyze_relationships(zip_file: ZipFile) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for name in zip_file.namelist():
        if not name.endswith(".rels"):
            continue
        root = etree.fromstring(zip_file.read(name))
        for rel in root.xpath("./pr:Relationship", namespaces=NS):
            rel_type = rel.get("Type", "").rsplit("/", 1)[-1] or "unknown"
            counts[rel_type] += 1
    return dict(sorted(counts.items()))


def analyze_docx(docx_path: Path) -> dict[str, object]:
    with ZipFile(docx_path, "r") as zip_file:
        names = zip_file.namelist()
        document_root = parse_xml(zip_file, "word/document.xml")
        content_types_root = parse_xml(zip_file, "[Content_Types].xml")
        if document_root is None:
            raise ValueError("缺少 word/document.xml，输入文件不是有效 DOCX。")

        body = document_root.find("w:body", namespaces=NS)
        top_level = Counter(local_name(child.tag) for child in body) if body is not None else Counter()
        paragraph_styles = Counter(
            value
            for value in document_root.xpath(".//w:pPr/w:pStyle/@w:val", namespaces=NS)
        )

        comments_root = parse_xml(zip_file, "word/comments.xml")
        content_type_overrides = 0
        content_type_defaults = 0
        if content_types_root is not None:
            content_type_overrides = len(content_types_root.xpath("./ct:Override", namespaces=NS))
            content_type_defaults = len(content_types_root.xpath("./ct:Default", namespaces=NS))

        return {
            "path": str(docx_path),
            "package_parts": len(names),
            "document": {
                "top_level": dict(top_level),
                "paragraphs": len(document_root.xpath(".//w:p", namespaces=NS)),
                "tables": len(document_root.xpath(".//w:tbl", namespaces=NS)),
                "sections": len(document_root.xpath(".//w:sectPr", namespaces=NS)),
                "drawings": len(document_root.xpath(".//w:drawing", namespaces=NS)),
                "embedded_images": len(document_root.xpath(".//a:blip[@r:embed]", namespaces={**NS, "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"})),
                "paragraph_styles_top20": dict(paragraph_styles.most_common(20)),
            },
            "parts": {
                "headers": len([name for name in names if name.startswith("word/header") and name.endswith(".xml")]),
                "footers": len([name for name in names if name.startswith("word/footer") and name.endswith(".xml")]),
                "media": len([name for name in names if name.startswith("word/media/")]),
                "comments_xml": "word/comments.xml" in names,
                "comments_extended_xml": "word/commentsExtended.xml" in names,
                "comments_ids_xml": "word/commentsIds.xml" in names,
                "people_xml": "word/people.xml" in names,
            },
            "comments": {
                "count": len(comments_root.xpath("./w:comment", namespaces=NS)) if comments_root is not None else 0,
                "anchors": len(document_root.xpath(".//w:commentReference", namespaces=NS)),
            },
            "revisions": {
                "insertions": len(document_root.xpath(".//w:ins", namespaces=NS)),
                "deletions": len(document_root.xpath(".//w:del", namespaces=NS)),
                "moves_from": len(document_root.xpath(".//w:moveFrom", namespaces=NS)),
                "moves_to": len(document_root.xpath(".//w:moveTo", namespaces=NS)),
                "property_changes": len(document_root.xpath(".//*[contains(local-name(), 'PrChange')]", namespaces=NS)),
            },
            "relationships": analyze_relationships(zip_file),
            "content_types": {
                "defaults": content_type_defaults,
                "overrides": content_type_overrides,
            },
        }


def print_text(report: dict[str, object]) -> None:
    print(f"DOCX: {report['path']}")
    print(f"Package parts: {report['package_parts']}")
    for section_name in ["document", "parts", "comments", "revisions", "content_types"]:
        print(f"\n[{section_name}]")
        section = report[section_name]
        assert isinstance(section, dict)
        for key, value in section.items():
            print(f"- {key}: {value}")
    print("\n[relationships]")
    relationships = report["relationships"]
    assert isinstance(relationships, dict)
    for key, value in relationships.items():
        print(f"- {key}: {value}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze DOCX structure and package-level counts.")
    parser.add_argument("input", type=Path, help="Input .docx file.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    report = analyze_docx(args.input)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_text(report)


if __name__ == "__main__":
    main()
