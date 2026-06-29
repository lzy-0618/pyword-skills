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
    from .common import CT_NS, Message, error, exit_code, load_package, parse_part, print_messages, warning
except ImportError:  # pragma: no cover
    from common import CT_NS, Message, error, exit_code, load_package, parse_part, print_messages, warning


NS = {"ct": CT_NS}


def validate(package: dict[str, bytes]) -> list[Message]:
    messages: list[Message] = []
    part = "[Content_Types].xml"
    if part not in package:
        return [error("missing-content-types", part, "DOCX 包缺少 [Content_Types].xml。")]

    root = parse_part(package, part)
    defaults = {node.get("Extension", "") for node in root.xpath("./ct:Default", namespaces=NS)}
    overrides = {node.get("PartName", "") for node in root.xpath("./ct:Override", namespaces=NS)}
    part_names = {f"/{name}" for name in package if not name.endswith(".rels") and name != part}

    for part_name in sorted(part_names):
        extension = part_name.rsplit(".", 1)[-1] if "." in part_name else ""
        if part_name not in overrides and extension not in defaults:
            messages.append(error("missing-content-type", part_name, "缺少 Override 或 Default 内容类型声明。"))

    for override in sorted(overrides):
        if override and override not in part_names:
            messages.append(warning("orphan-content-type", override, "Content_Types 中声明了不存在的 part。"))

    required = {
        "/word/document.xml": "主文档 part",
        "/_rels/.rels": "根关系 part",
    }
    for required_part, label in required.items():
        package_name = required_part.lstrip("/")
        if package_name not in package:
            messages.append(error("missing-required-part", required_part, f"缺少{label}。"))
    return messages


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate DOCX [Content_Types].xml consistency.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    messages = validate(load_package(args.input))
    print_messages(messages, as_json=args.json)
    raise SystemExit(exit_code(messages, strict=args.strict))


if __name__ == "__main__":
    main()
