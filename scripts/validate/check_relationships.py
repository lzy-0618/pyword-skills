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
    from .common import NS, Message, error, exit_code, load_package, parse_part, print_messages, resolve_relationship_target, warning
except ImportError:  # pragma: no cover
    from common import NS, Message, error, exit_code, load_package, parse_part, print_messages, resolve_relationship_target, warning


def validate(package: dict[str, bytes]) -> list[Message]:
    messages: list[Message] = []
    rel_parts = sorted(name for name in package if name.endswith(".rels"))
    if "_rels/.rels" not in package:
        messages.append(error("missing-root-rels", "_rels/.rels", "DOCX 包缺少根关系文件。"))
    if "word/document.xml" in package and "word/_rels/document.xml.rels" not in package:
        messages.append(warning("missing-document-rels", "word/_rels/document.xml.rels", "主文档没有关系文件；若无图片/页眉/批注可接受。"))

    for rels_name in rel_parts:
        root = parse_part(package, rels_name)
        seen_ids: set[str] = set()
        for rel in root.xpath("./pr:Relationship", namespaces=NS):
            rel_id = rel.get("Id", "")
            target = rel.get("Target", "")
            target_mode = rel.get("TargetMode", "")
            if not rel_id:
                messages.append(error("missing-relationship-id", rels_name, "Relationship 缺少 Id。"))
            elif rel_id in seen_ids:
                messages.append(error("duplicate-relationship-id", rels_name, f"重复的 Relationship Id: {rel_id}。"))
            seen_ids.add(rel_id)

            if not target:
                messages.append(error("missing-relationship-target", rels_name, f"{rel_id} 缺少 Target。"))
                continue
            if target_mode == "External":
                continue
            resolved = resolve_relationship_target(rels_name, target)
            if resolved not in package:
                messages.append(error("broken-relationship", rels_name, f"{rel_id} 指向不存在的 part: {resolved}。"))
    return messages


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate internal DOCX relationships.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    messages = validate(load_package(args.input))
    print_messages(messages, as_json=args.json)
    raise SystemExit(exit_code(messages, strict=args.strict))


if __name__ == "__main__":
    main()
