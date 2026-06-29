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
    from .common import NS, Message, error, exit_code, load_package, parse_part, print_messages, warning, w_tag
except ImportError:  # pragma: no cover
    from common import NS, Message, error, exit_code, load_package, parse_part, print_messages, warning, w_tag


REVISION_XPATH = ".//w:ins | .//w:del | .//w:moveFrom | .//w:moveTo | .//w:pPrChange | .//w:rPrChange | .//w:tblPrChange | .//w:trPrChange | .//w:tcPrChange | .//w:sectPrChange | .//w:numPrChange"


def validate(package: dict[str, bytes]) -> list[Message]:
    messages: list[Message] = []
    if "word/document.xml" not in package:
        return [error("missing-document", "word/document.xml", "缺少主文档 XML，无法检查修订。")]

    root = parse_part(package, "word/document.xml")
    seen_ids: set[str] = set()
    for change in root.xpath(REVISION_XPATH, namespaces=NS):
        tag_name = change.tag.rsplit("}", 1)[-1]
        change_id = change.get(w_tag("id"))
        if change_id is None:
            messages.append(error("revision-missing-id", "word/document.xml", f"{tag_name} 缺少 w:id。"))
        else:
            if not str(change_id).isdigit():
                messages.append(error("revision-id-not-numeric", "word/document.xml", f"{tag_name} 使用非数字 w:id: {change_id}。"))
            if change_id in seen_ids:
                messages.append(warning("duplicate-revision-id", "word/document.xml", f"重复 revision id: {change_id}。"))
            seen_ids.add(change_id)
        if tag_name in {"ins", "del", "moveFrom", "moveTo"}:
            if change.get(w_tag("author")) is None:
                messages.append(warning("revision-missing-author", "word/document.xml", f"{tag_name} {change_id} 缺少 author。"))
            if change.get(w_tag("date")) is None:
                messages.append(warning("revision-missing-date", "word/document.xml", f"{tag_name} {change_id} 缺少 date。"))

    for deletion in root.xpath(".//w:del", namespaces=NS):
        bad_text = deletion.xpath(".//w:t", namespaces=NS)
        if bad_text:
            messages.append(error("delete-uses-w-t", "word/document.xml", "`w:del` 内必须使用 `w:delText`，不能使用 `w:t`。"))
        if not deletion.xpath(".//w:delText", namespaces=NS):
            messages.append(warning("delete-without-deltext", "word/document.xml", "`w:del` 内没有 `w:delText`。"))

    for insertion in root.xpath(".//w:ins | .//w:moveTo", namespaces=NS):
        if insertion.xpath(".//w:delText", namespaces=NS):
            messages.append(error("insert-uses-deltext", "word/document.xml", "`w:ins`/`w:moveTo` 内不能使用 `w:delText`。"))

    if "word/settings.xml" in package:
        settings_root = parse_part(package, "word/settings.xml")
        tracking = bool(settings_root.xpath("./w:trackRevisions", namespaces=NS))
        if tracking and not seen_ids:
            messages.append(warning("track-revisions-enabled", "word/settings.xml", "已启用 trackRevisions，但主文档没有修订标记。"))
    return messages


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate DOCX tracked revision markup.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    messages = validate(load_package(args.input))
    print_messages(messages, as_json=args.json)
    raise SystemExit(exit_code(messages, strict=args.strict))


if __name__ == "__main__":
    main()
