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

from lxml import etree

try:
    from .common import NS, XML_SPACE, load_package, parse_part, to_xml_bytes, w_tag, word_content_part_names, write_package
except ImportError:  # pragma: no cover
    from common import NS, XML_SPACE, load_package, parse_part, to_xml_bytes, w_tag, word_content_part_names, write_package


def rpr_signature(run) -> bytes:
    r_pr = run.find(w_tag("rPr"))
    if r_pr is None:
        return b""
    return etree.tostring(r_pr)


def single_text_node(run):
    children = [child for child in run if child.tag != w_tag("rPr")]
    if len(children) != 1:
        return None
    if children[0].tag != w_tag("t"):
        return None
    return children[0]


def can_merge(left, right) -> bool:
    if left.tag != w_tag("r") or right.tag != w_tag("r"):
        return False
    if rpr_signature(left) != rpr_signature(right):
        return False
    return single_text_node(left) is not None and single_text_node(right) is not None


def merge_paragraph(paragraph) -> int:
    changed = 0
    index = 0
    children = list(paragraph)
    while index < len(children) - 1:
        left = children[index]
        right = children[index + 1]
        if not can_merge(left, right):
            index += 1
            continue
        left_text = single_text_node(left)
        right_text = single_text_node(right)
        assert left_text is not None and right_text is not None
        left_text.text = (left_text.text or "") + (right_text.text or "")
        if (left_text.text or "").startswith(" ") or (left_text.text or "").endswith(" "):
            left_text.set(XML_SPACE, "preserve")
        paragraph.remove(right)
        children.pop(index + 1)
        changed += 1
    return changed


def merge_runs_in_root(root) -> int:
    return sum(merge_paragraph(paragraph) for paragraph in root.xpath(".//w:p", namespaces=NS))


def merge_docx(input_path: Path, output_path: Path) -> int:
    package = load_package(input_path)
    changed = 0
    for part_name in word_content_part_names(package):
        root = parse_part(package, part_name)
        part_changes = merge_runs_in_root(root)
        if part_changes:
            package[part_name] = to_xml_bytes(root)
            changed += part_changes
    write_package(package, output_path)
    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge adjacent text runs with identical run properties.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, help="Output .docx path. Defaults to <input>.merged.docx")
    args = parser.parse_args()

    output = args.output or args.input.with_name(f"{args.input.stem}.merged.docx")
    changed = merge_docx(args.input, output)
    print(f"已输出: {output}")
    print(f"合并 run 数: {changed}")


if __name__ == "__main__":
    main()
