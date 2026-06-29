from __future__ import annotations

from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
from dataclasses import dataclass

from docx.enum.section import WD_ORIENT, WD_SECTION_START
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm


PAGE_SIZES_CM = {
    "A4": (21.0, 29.7),
    "A3": (29.7, 42.0),
    "A5": (14.8, 21.0),
    "LETTER": (21.59, 27.94),
    "LEGAL": (21.59, 35.56),
}


SECTION_STARTS = {
    "continuous": WD_SECTION_START.CONTINUOUS,
    "new_page": WD_SECTION_START.NEW_PAGE,
    "even_page": WD_SECTION_START.EVEN_PAGE,
    "odd_page": WD_SECTION_START.ODD_PAGE,
}

SECT_PR_ORDER = [
    "headerReference",
    "footerReference",
    "endnotePr",
    "footnotePr",
    "type",
    "pgSz",
    "pgMar",
    "paperSrc",
    "pgBorders",
    "lnNumType",
    "pgNumType",
    "cols",
    "formProt",
    "vAlign",
    "noEndnote",
    "titlePg",
    "textDirection",
    "bidi",
    "rtlGutter",
    "docGrid",
    "sectPrChange",
]


@dataclass(frozen=True)
class MarginsCm:
    top: float = 2.54
    bottom: float = 2.54
    left: float = 3.18
    right: float = 2.54
    header: float | None = None
    footer: float | None = None
    gutter: float | None = None


def resolve_page_size(page_size: str, orientation: str = "portrait") -> tuple[float, float]:
    key = page_size.upper()
    if key not in PAGE_SIZES_CM:
        raise ValueError(f"未知纸张尺寸: {page_size}")
    width, height = PAGE_SIZES_CM[key]
    if orientation.lower() == "landscape":
        return max(width, height), min(width, height)
    if orientation.lower() == "portrait":
        return min(width, height), max(width, height)
    raise ValueError(f"未知页面方向: {orientation}")


def set_page_size(section, page_size: str = "A4", orientation: str = "portrait") -> None:
    width_cm, height_cm = resolve_page_size(page_size, orientation)
    section.orientation = WD_ORIENT.LANDSCAPE if orientation.lower() == "landscape" else WD_ORIENT.PORTRAIT
    section.page_width = Cm(width_cm)
    section.page_height = Cm(height_cm)


def set_margins(section, margins: MarginsCm | None = None, **overrides: float) -> None:
    active = margins or MarginsCm()
    values = {**active.__dict__, **{key: value for key, value in overrides.items() if value is not None}}
    section.top_margin = Cm(values["top"])
    section.bottom_margin = Cm(values["bottom"])
    section.left_margin = Cm(values["left"])
    section.right_margin = Cm(values["right"])
    if values.get("header") is not None:
        section.header_distance = Cm(values["header"])
    if values.get("footer") is not None:
        section.footer_distance = Cm(values["footer"])
    if values.get("gutter") is not None:
        section.gutter = Cm(values["gutter"])


def apply_page_setup(document, page_size: str = "A4", orientation: str = "portrait", margins: MarginsCm | None = None) -> None:
    for section in document.sections:
        set_page_size(section, page_size=page_size, orientation=orientation)
        set_margins(section, margins=margins)


def add_configured_section(
    document,
    start: str = "new_page",
    page_size: str = "A4",
    orientation: str = "portrait",
    margins: MarginsCm | None = None,
):
    section = document.add_section(SECTION_STARTS[start])
    set_page_size(section, page_size=page_size, orientation=orientation)
    set_margins(section, margins=margins)
    return section


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def get_or_add_sectpr_child(parent, tag_name: str):
    child = parent.find(qn(tag_name))
    if child is None:
        child = OxmlElement(tag_name)
        child_name = tag_name.split(":", 1)[1]
        child_order = SECT_PR_ORDER.index(child_name)
        for index, existing in enumerate(list(parent)):
            existing_name = local_name(existing.tag)
            if existing_name in SECT_PR_ORDER and SECT_PR_ORDER.index(existing_name) > child_order:
                parent.insert(index, child)
                break
        else:
            parent.append(child)
    return child


def set_columns(section, count: int = 1, space_cm: float | None = None) -> None:
    if count < 1:
        raise ValueError("栏数必须 >= 1")
    sect_pr = section._sectPr
    cols = get_or_add_sectpr_child(sect_pr, "w:cols")
    cols.set(qn("w:num"), str(count))
    if space_cm is not None:
        cols.set(qn("w:space"), str(round(space_cm * 567)))


def set_page_numbering(section, start: int | None = None, fmt: str | None = None) -> None:
    pg_num_type = get_or_add_sectpr_child(section._sectPr, "w:pgNumType")
    if start is not None:
        pg_num_type.set(qn("w:start"), str(start))
    if fmt is not None:
        pg_num_type.set(qn("w:fmt"), fmt)


def copy_section_layout(source_section, target_section) -> None:
    target_section.orientation = source_section.orientation
    target_section.page_width = source_section.page_width
    target_section.page_height = source_section.page_height
    target_section.top_margin = source_section.top_margin
    target_section.bottom_margin = source_section.bottom_margin
    target_section.left_margin = source_section.left_margin
    target_section.right_margin = source_section.right_margin
    target_section.header_distance = source_section.header_distance
    target_section.footer_distance = source_section.footer_distance
    target_section.gutter = source_section.gutter
