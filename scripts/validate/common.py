from __future__ import annotations

from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
import json
import posixpath
from dataclasses import asdict, dataclass
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
XML_NS = "http://www.w3.org/XML/1998/namespace"
NS = {"w": W_NS, "r": R_NS, "pr": REL_NS, "ct": CT_NS}
XML_SPACE = f"{{{XML_NS}}}space"


@dataclass
class Message:
    level: str
    code: str
    part: str
    message: str


def error(code: str, part: str, message: str) -> Message:
    return Message("error", code, part, message)


def warning(code: str, part: str, message: str) -> Message:
    return Message("warning", code, part, message)


def info(code: str, part: str, message: str) -> Message:
    return Message("info", code, part, message)


def w_tag(name: str) -> str:
    return f"{{{W_NS}}}{name}"


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def load_package(docx_path: Path) -> dict[str, bytes]:
    with ZipFile(docx_path, "r") as zip_file:
        return {item.filename: zip_file.read(item.filename) for item in zip_file.infolist()}


def write_package(package: dict[str, bytes], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output_path, "w", compression=ZIP_DEFLATED) as zip_file:
        for name, content in package.items():
            zip_file.writestr(name, content)


def parse_xml_bytes(content: bytes, part: str):
    try:
        return etree.fromstring(content)
    except etree.XMLSyntaxError as exc:
        raise ValueError(f"{part}: {exc}") from exc


def parse_part(package: dict[str, bytes], part: str):
    return parse_xml_bytes(package[part], part)


def to_xml_bytes(root) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")


def xml_part_names(package: dict[str, bytes]) -> list[str]:
    return sorted(name for name in package if name.endswith(".xml"))


def word_content_part_names(package: dict[str, bytes]) -> list[str]:
    prefixes = (
        "word/document.xml",
        "word/header",
        "word/footer",
        "word/comments",
        "word/footnotes.xml",
        "word/endnotes.xml",
    )
    return sorted(name for name in package if name.endswith(".xml") and name.startswith(prefixes))


def rel_source_part(rels_name: str) -> str:
    if rels_name == "_rels/.rels":
        return ""
    source = rels_name.replace("/_rels/", "/")
    if source.endswith(".rels"):
        source = source[:-5]
    return source


def resolve_relationship_target(rels_name: str, target: str) -> str:
    if target.startswith("/"):
        return posixpath.normpath(target.lstrip("/"))
    source = rel_source_part(rels_name)
    base_dir = posixpath.dirname(source)
    return posixpath.normpath(posixpath.join(base_dir, target))


def message_counts(messages: list[Message]) -> dict[str, int]:
    return {
        "errors": sum(1 for item in messages if item.level == "error"),
        "warnings": sum(1 for item in messages if item.level == "warning"),
        "info": sum(1 for item in messages if item.level == "info"),
    }


def print_messages(messages: list[Message], as_json: bool = False) -> None:
    if as_json:
        print(json.dumps({"counts": message_counts(messages), "messages": [asdict(item) for item in messages]}, ensure_ascii=False, indent=2))
        return

    counts = message_counts(messages)
    status = "PASS" if counts["errors"] == 0 else "FAIL"
    print(f"{status}: {counts['errors']} errors, {counts['warnings']} warnings, {counts['info']} info")
    for item in messages:
        print(f"- [{item.level.upper()}] {item.code} {item.part}: {item.message}")


def exit_code(messages: list[Message], strict: bool = False) -> int:
    if any(item.level == "error" for item in messages):
        return 1
    if strict and any(item.level == "warning" for item in messages):
        return 1
    return 0
