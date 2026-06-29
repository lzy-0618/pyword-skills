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
    from .common import load_package, local_name, parse_part, to_xml_bytes, w_tag, word_content_part_names, write_package
except ImportError:  # pragma: no cover
    from common import load_package, local_name, parse_part, to_xml_bytes, w_tag, word_content_part_names, write_package


def move_named_children_to_front(parent, names: list[str]) -> bool:
    changed = False
    named = []
    for name in names:
        for child in list(parent):
            if child.tag == w_tag(name):
                named.append(child)
    if not named:
        return False
    for child in named:
        parent.remove(child)
    for child in reversed(named):
        parent.insert(0, child)
    expected = [w_tag(name) for name in names]
    order = [child.tag for child in named]
    if order != [tag for tag in expected if tag in order]:
        changed = True
    return changed


def move_first(parent, name: str) -> bool:
    target = parent.find(w_tag(name))
    if target is None:
        return False
    if len(parent) and parent[0] is target:
        return False
    parent.remove(target)
    parent.insert(0, target)
    return True


def move_last(parent, name: str) -> bool:
    targets = [child for child in list(parent) if child.tag == w_tag(name)]
    changed = False
    for target in targets:
        if parent.index(target) != len(parent) - 1:
            parent.remove(target)
            parent.append(target)
            changed = True
    return changed


def ensure_cell_has_paragraph(cell) -> bool:
    has_block = any(child.tag in {w_tag("p"), w_tag("tbl"), w_tag("sdt")} for child in cell)
    if has_block:
        return False
    cell.append(etree.Element(w_tag("p")))
    return True


def fix_root(root) -> int:
    changed = 0
    for element in root.iter():
        name = local_name(element.tag)
        if name == "p" and move_first(element, "pPr"):
            changed += 1
        elif name == "r" and move_first(element, "rPr"):
            changed += 1
        elif name == "tbl" and move_named_children_to_front(element, ["tblPr", "tblGrid"]):
            changed += 1
        elif name == "tr" and move_first(element, "trPr"):
            changed += 1
        elif name == "tc":
            if move_first(element, "tcPr"):
                changed += 1
            if ensure_cell_has_paragraph(element):
                changed += 1
        elif name == "body" and move_last(element, "sectPr"):
            changed += 1
    return changed


def fix_docx(input_path: Path, output_path: Path) -> int:
    package = load_package(input_path)
    changed = 0
    for part_name in word_content_part_names(package):
        root = parse_part(package, part_name)
        part_changes = fix_root(root)
        if part_changes:
            package[part_name] = to_xml_bytes(root)
            changed += part_changes
    write_package(package, output_path)
    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description="Repair common OpenXML element ordering problems.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, help="Output .docx path. Defaults to <input>.fixed.docx")
    args = parser.parse_args()

    output = args.output or args.input.with_name(f"{args.input.stem}.fixed.docx")
    changed = fix_docx(args.input, output)
    print(f"已输出: {output}")
    print(f"调整节点数: {changed}")


if __name__ == "__main__":
    main()
