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
    from . import check_comments, check_content_types, check_relationships, check_revisions
    from .common import Message, error, exit_code, load_package, local_name, parse_xml_bytes, print_messages, w_tag, word_content_part_names
except ImportError:  # pragma: no cover
    import check_comments
    import check_content_types
    import check_relationships
    import check_revisions
    from common import Message, error, exit_code, load_package, local_name, parse_xml_bytes, print_messages, w_tag, word_content_part_names


def validate_xml(package: dict[str, bytes]) -> list[Message]:
    messages: list[Message] = []
    for part_name, content in sorted(package.items()):
        if not part_name.endswith(".xml"):
            continue
        try:
            parse_xml_bytes(content, part_name)
        except ValueError as exc:
            messages.append(error("xml-not-well-formed", part_name, str(exc)))
    return messages


def check_order_in_root(root, part_name: str) -> list[Message]:
    messages: list[Message] = []
    for element in root.iter():
        name = local_name(element.tag)
        children = list(element)
        if name == "p":
            p_pr_index = next((idx for idx, child in enumerate(children) if child.tag == w_tag("pPr")), None)
            if p_pr_index is not None and p_pr_index != 0:
                messages.append(error("ppr-order", part_name, "w:pPr 必须是 w:p 的第一个子节点。"))
        elif name == "r":
            r_pr_index = next((idx for idx, child in enumerate(children) if child.tag == w_tag("rPr")), None)
            if r_pr_index is not None and r_pr_index != 0:
                messages.append(error("rpr-order", part_name, "w:rPr 必须是 w:r 的第一个子节点。"))
        elif name == "tbl":
            order = [local_name(child.tag) for child in children[:2]]
            if "tblPr" in [local_name(child.tag) for child in children] and (not order or order[0] != "tblPr"):
                messages.append(error("tblpr-order", part_name, "w:tblPr 应位于 w:tbl 的开头。"))
            if any(child.tag == w_tag("tblGrid") for child in children):
                names = [local_name(child.tag) for child in children if local_name(child.tag) in {"tblPr", "tblGrid", "tr"}]
                if "tr" in names and names.index("tblGrid") > names.index("tr"):
                    messages.append(error("tblgrid-order", part_name, "w:tblGrid 应位于 w:tr 之前。"))
        elif name == "tr":
            tr_pr_index = next((idx for idx, child in enumerate(children) if child.tag == w_tag("trPr")), None)
            if tr_pr_index is not None and tr_pr_index != 0:
                messages.append(error("trpr-order", part_name, "w:trPr 必须是 w:tr 的第一个子节点。"))
        elif name == "tc":
            tc_pr_index = next((idx for idx, child in enumerate(children) if child.tag == w_tag("tcPr")), None)
            if tc_pr_index is not None and tc_pr_index != 0:
                messages.append(error("tcpr-order", part_name, "w:tcPr 必须是 w:tc 的第一个子节点。"))
            if not any(child.tag in {w_tag("p"), w_tag("tbl"), w_tag("sdt")} for child in children):
                messages.append(error("empty-table-cell", part_name, "w:tc 至少需要一个段落或块级内容。"))
        elif name == "body":
            for idx, child in enumerate(children):
                if child.tag == w_tag("sectPr") and idx != len(children) - 1:
                    messages.append(error("sectpr-order", part_name, "w:body 下的 w:sectPr 必须是最后一个子节点。"))
    return messages


def validate_element_order(package: dict[str, bytes]) -> list[Message]:
    messages: list[Message] = []
    for part_name in word_content_part_names(package):
        try:
            root = parse_xml_bytes(package[part_name], part_name)
        except ValueError:
            continue
        messages.extend(check_order_in_root(root, part_name))
    return messages


def validate_docx(package: dict[str, bytes]) -> list[Message]:
    messages: list[Message] = []
    messages.extend(validate_xml(package))
    messages.extend(check_content_types.validate(package))
    messages.extend(check_relationships.validate(package))
    messages.extend(validate_element_order(package))
    messages.extend(check_comments.validate(package))
    messages.extend(check_revisions.validate(package))
    return messages


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the PyWord DOCX validation pipeline.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures.")
    args = parser.parse_args()

    messages = validate_docx(load_package(args.input))
    print_messages(messages, as_json=args.json)
    raise SystemExit(exit_code(messages, strict=args.strict))


if __name__ == "__main__":
    main()
