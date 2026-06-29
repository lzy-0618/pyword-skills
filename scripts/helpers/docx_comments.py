from __future__ import annotations

from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
W15_NS = "http://schemas.microsoft.com/office/word/2012/wordml"
W16CID_NS = "http://schemas.microsoft.com/office/word/2016/wordml/cid"
W16CEX_NS = "http://schemas.microsoft.com/office/word/2018/wordml/cex"
NS = {"w": W_NS, "r": R_NS, "ct": CT_NS, "pr": REL_NS}

COMMENT_CONTENT_TYPES = {
    "/word/comments.xml": "application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml",
    "/word/commentsExtended.xml": "application/vnd.openxmlformats-officedocument.wordprocessingml.commentsExtended+xml",
    "/word/commentsIds.xml": "application/vnd.openxmlformats-officedocument.wordprocessingml.commentsIds+xml",
    "/word/commentsExtensible.xml": "application/vnd.openxmlformats-officedocument.wordprocessingml.commentsExtensible+xml",
}

COMMENT_RELATIONSHIPS = {
    "comments.xml": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments",
    "commentsExtended.xml": "http://schemas.microsoft.com/office/2011/relationships/commentsExtended",
    "commentsIds.xml": "http://schemas.microsoft.com/office/2016/09/relationships/commentsIds",
    "commentsExtensible.xml": "http://schemas.microsoft.com/office/2018/08/relationships/commentsExtensible",
}


def w_tag(name: str) -> str:
    return f"{{{W_NS}}}{name}"


def ct_tag(name: str) -> str:
    return f"{{{CT_NS}}}{name}"


def rel_tag(name: str) -> str:
    return f"{{{REL_NS}}}{name}"


def normalize_text(text: str) -> str:
    return " ".join((text or "").split())


def build_package_map(docx_path: Path) -> dict[str, bytes]:
    with ZipFile(docx_path, "r") as zip_file:
        return {item.filename: zip_file.read(item.filename) for item in zip_file.infolist()}


def write_package_map(package_map: dict[str, bytes], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output_path, "w", compression=ZIP_DEFLATED) as zip_file:
        for name, content in package_map.items():
            zip_file.writestr(name, content)


def to_xml_bytes(root) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")


def next_relationship_id(rels_root) -> str:
    values: list[int] = []
    for rel in rels_root.xpath("./pr:Relationship", namespaces=NS):
        rel_id = rel.get("Id", "")
        if rel_id.startswith("rId") and rel_id[3:].isdigit():
            values.append(int(rel_id[3:]))
    return f"rId{max(values, default=0) + 1}"


def ensure_content_type(package_map: dict[str, bytes], part_name: str, content_type: str) -> None:
    root = etree.fromstring(package_map["[Content_Types].xml"])
    exists = root.xpath(f"./ct:Override[@PartName='{part_name}']", namespaces=NS)
    if not exists:
        override = etree.Element(ct_tag("Override"))
        override.set("PartName", part_name)
        override.set("ContentType", content_type)
        root.append(override)
        package_map["[Content_Types].xml"] = to_xml_bytes(root)


def ensure_document_relationship(package_map: dict[str, bytes], target: str, rel_type: str) -> None:
    rels_name = "word/_rels/document.xml.rels"
    if rels_name not in package_map:
        root = etree.Element(rel_tag("Relationships"), nsmap={None: REL_NS})
    else:
        root = etree.fromstring(package_map[rels_name])
    exists = root.xpath(f"./pr:Relationship[@Target='{target}']", namespaces=NS)
    if not exists:
        rel = etree.Element(rel_tag("Relationship"))
        rel.set("Id", next_relationship_id(root))
        rel.set("Type", rel_type)
        rel.set("Target", target)
        root.append(rel)
        package_map[rels_name] = to_xml_bytes(root)


def ensure_comment_base_parts(package_map: dict[str, bytes]) -> None:
    if "word/comments.xml" not in package_map:
        root = etree.Element(w_tag("comments"), nsmap={"w": W_NS})
        package_map["word/comments.xml"] = to_xml_bytes(root)
    ensure_content_type(package_map, "/word/comments.xml", COMMENT_CONTENT_TYPES["/word/comments.xml"])
    ensure_document_relationship(package_map, "comments.xml", COMMENT_RELATIONSHIPS["comments.xml"])


def ensure_modern_comment_parts(package_map: dict[str, bytes]) -> None:
    ensure_comment_base_parts(package_map)
    if "word/commentsExtended.xml" not in package_map:
        root = etree.Element(f"{{{W15_NS}}}commentsEx", nsmap={"w15": W15_NS})
        package_map["word/commentsExtended.xml"] = to_xml_bytes(root)
    if "word/commentsIds.xml" not in package_map:
        root = etree.Element(f"{{{W16CID_NS}}}commentsIds", nsmap={"w16cid": W16CID_NS})
        package_map["word/commentsIds.xml"] = to_xml_bytes(root)
    if "word/commentsExtensible.xml" not in package_map:
        root = etree.Element(f"{{{W16CEX_NS}}}commentsExtensible", nsmap={"w16cex": W16CEX_NS})
        package_map["word/commentsExtensible.xml"] = to_xml_bytes(root)

    for part_name, content_type in COMMENT_CONTENT_TYPES.items():
        ensure_content_type(package_map, part_name, content_type)
    for target, rel_type in COMMENT_RELATIONSHIPS.items():
        ensure_document_relationship(package_map, target, rel_type)


def next_comment_id(comments_root) -> int:
    values = []
    for comment in comments_root.xpath("./w:comment", namespaces=NS):
        value = comment.get(w_tag("id"))
        if value is not None and value.isdigit():
            values.append(int(value))
    return max(values, default=-1) + 1


def build_comment(comment_id: int, text: str, author: str, initials: str):
    comment = etree.Element(w_tag("comment"))
    comment.set(w_tag("id"), str(comment_id))
    comment.set(w_tag("author"), author)
    comment.set(w_tag("initials"), initials)
    comment.set(w_tag("date"), datetime.now(timezone.utc).replace(microsecond=0).isoformat())
    paragraph = etree.SubElement(comment, w_tag("p"))
    ref_run = etree.SubElement(paragraph, w_tag("r"))
    ref_rpr = etree.SubElement(ref_run, w_tag("rPr"))
    ref_style = etree.SubElement(ref_rpr, w_tag("rStyle"))
    ref_style.set(w_tag("val"), "CommentReference")
    etree.SubElement(ref_run, w_tag("annotationRef"))
    text_run = etree.SubElement(paragraph, w_tag("r"))
    text_node = etree.SubElement(text_run, w_tag("t"))
    text_node.text = text
    return comment


def add_comment_markers(paragraph, comment_id: int) -> None:
    start = etree.Element(w_tag("commentRangeStart"))
    start.set(w_tag("id"), str(comment_id))
    end = etree.Element(w_tag("commentRangeEnd"))
    end.set(w_tag("id"), str(comment_id))
    ref_run = etree.Element(w_tag("r"))
    ref_rpr = etree.SubElement(ref_run, w_tag("rPr"))
    ref_style = etree.SubElement(ref_rpr, w_tag("rStyle"))
    ref_style.set(w_tag("val"), "CommentReference")
    ref = etree.SubElement(ref_run, w_tag("commentReference"))
    ref.set(w_tag("id"), str(comment_id))

    insert_at = 1 if len(paragraph) and paragraph[0].tag == w_tag("pPr") else 0
    paragraph.insert(insert_at, start)
    paragraph.append(end)
    paragraph.append(ref_run)


def add_comment_to_exact_paragraph(
    input_path: Path,
    output_path: Path,
    match_text: str,
    comment_text: str,
    author: str = "PyWord",
    initials: str = "PW",
    modern_parts: bool = True,
) -> int:
    package_map = build_package_map(input_path)
    if modern_parts:
        ensure_modern_comment_parts(package_map)
    else:
        ensure_comment_base_parts(package_map)

    document_root = etree.fromstring(package_map["word/document.xml"])
    comments_root = etree.fromstring(package_map["word/comments.xml"])
    target = None
    for paragraph in document_root.xpath(".//w:p", namespaces=NS):
        text = normalize_text("".join(paragraph.xpath(".//w:t/text()", namespaces=NS)))
        if text == normalize_text(match_text):
            target = paragraph
            break
    if target is None:
        raise KeyError(f"未找到匹配段落: {match_text}")

    comment_id = next_comment_id(comments_root)
    comments_root.append(build_comment(comment_id, comment_text, author, initials))
    add_comment_markers(target, comment_id)

    package_map["word/document.xml"] = to_xml_bytes(document_root)
    package_map["word/comments.xml"] = to_xml_bytes(comments_root)
    write_package_map(package_map, output_path)
    return comment_id
