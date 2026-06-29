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

try:
    from .common import NS, W_NS, Message, error, exit_code, load_package, parse_part, print_messages, warning, w_tag
except ImportError:  # pragma: no cover
    from common import NS, W_NS, Message, error, exit_code, load_package, parse_part, print_messages, warning, w_tag


COMMENTS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments"
COMMENTS_EXTENDED_REL = "http://schemas.microsoft.com/office/2011/relationships/commentsExtended"
COMMENTS_IDS_REL = "http://schemas.microsoft.com/office/2016/09/relationships/commentsIds"
COMMENTS_EXTENSIBLE_REL = "http://schemas.microsoft.com/office/2018/08/relationships/commentsExtensible"
PEOPLE_REL = "http://schemas.microsoft.com/office/2011/relationships/people"


def _content_type_has(package: dict[str, bytes], part_name: str) -> bool:
    if "[Content_Types].xml" not in package:
        return False
    root = parse_part(package, "[Content_Types].xml")
    return bool(root.xpath(f"./ct:Override[@PartName='/{part_name}']", namespaces=NS))


def _document_relationship_types(package: dict[str, bytes]) -> set[str]:
    rels_name = "word/_rels/document.xml.rels"
    if rels_name not in package:
        return set()
    root = parse_part(package, rels_name)
    return {rel.get("Type", "") for rel in root.xpath("./pr:Relationship", namespaces=NS)}


def validate(package: dict[str, bytes]) -> list[Message]:
    messages: list[Message] = []
    if "word/document.xml" not in package:
        return [error("missing-document", "word/document.xml", "缺少主文档 XML，无法检查批注。")]

    document_root = parse_part(package, "word/document.xml")
    marker_ids = {
        "start": set(document_root.xpath(".//w:commentRangeStart/@w:id", namespaces=NS)),
        "end": set(document_root.xpath(".//w:commentRangeEnd/@w:id", namespaces=NS)),
        "ref": set(document_root.xpath(".//w:commentReference/@w:id", namespaces=NS)),
    }
    has_markers = any(marker_ids.values())
    has_comments_part = "word/comments.xml" in package
    rel_types = _document_relationship_types(package)

    if has_markers and not has_comments_part:
        messages.append(error("missing-comments-part", "word/comments.xml", "正文存在批注锚点，但缺少 comments.xml。"))
        return messages
    if has_comments_part and COMMENTS_REL not in rel_types:
        messages.append(error("missing-comments-relationship", "word/_rels/document.xml.rels", "comments.xml 缺少 document.xml.rels 关系。"))
    if has_comments_part and not _content_type_has(package, "word/comments.xml"):
        messages.append(error("missing-comments-content-type", "[Content_Types].xml", "comments.xml 缺少内容类型 Override。"))

    comment_ids: set[str] = set()
    if has_comments_part:
        comments_root = parse_part(package, "word/comments.xml")
        for comment in comments_root.xpath("./w:comment", namespaces=NS):
            comment_id = comment.get(w_tag("id"))
            if comment_id is None:
                messages.append(error("comment-missing-id", "word/comments.xml", "comment 缺少 w:id。"))
                continue
            if comment_id in comment_ids:
                messages.append(error("duplicate-comment-id", "word/comments.xml", f"重复 comment id: {comment_id}。"))
            comment_ids.add(comment_id)
            if not comment.xpath(".//w:t", namespaces=NS):
                messages.append(warning("empty-comment", "word/comments.xml", f"comment {comment_id} 没有文本内容。"))

    for marker_name, ids in marker_ids.items():
        missing = sorted(ids - comment_ids, key=lambda value: int(value) if value.isdigit() else value)
        for comment_id in missing:
            messages.append(error("comment-marker-without-comment", "word/document.xml", f"{marker_name} 引用了不存在的 comment id: {comment_id}。"))

    for comment_id in sorted(comment_ids, key=lambda value: int(value) if value.isdigit() else value):
        if comment_id not in marker_ids["ref"]:
            messages.append(warning("comment-without-reference", "word/document.xml", f"comment {comment_id} 没有 commentReference。"))
        if (comment_id in marker_ids["start"]) != (comment_id in marker_ids["end"]):
            messages.append(error("comment-range-mismatch", "word/document.xml", f"comment {comment_id} 的 rangeStart/rangeEnd 不成对。"))

    extended_parts = {
        "word/commentsExtended.xml": COMMENTS_EXTENDED_REL,
        "word/commentsIds.xml": COMMENTS_IDS_REL,
        "word/commentsExtensible.xml": COMMENTS_EXTENSIBLE_REL,
        "word/people.xml": PEOPLE_REL,
    }
    for part_name, rel_type in extended_parts.items():
        if part_name in package:
            if rel_type not in rel_types:
                messages.append(warning("missing-extended-comment-relationship", "word/_rels/document.xml.rels", f"{part_name} 存在但缺少对应关系。"))
            if not _content_type_has(package, part_name):
                messages.append(warning("missing-extended-comment-content-type", "[Content_Types].xml", f"{part_name} 存在但缺少内容类型 Override。"))
    return messages


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate DOCX comments anchors, parts, relationships, and content types.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    messages = validate(load_package(args.input))
    print_messages(messages, as_json=args.json)
    raise SystemExit(exit_code(messages, strict=args.strict))


if __name__ == "__main__":
    main()
