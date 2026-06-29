from __future__ import annotations

from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt


XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"


def clear_paragraph(paragraph) -> None:
    element = paragraph._p
    for child in list(element):
        if child.tag != qn("w:pPr"):
            element.remove(child)


def ensure_paragraph(container):
    return container.paragraphs[0] if container.paragraphs else container.add_paragraph()


def set_run_font(run, east_asia: str = "宋体", ascii_name: str = "Times New Roman", size_pt: float = 10.5, bold: bool = False) -> None:
    run.font.name = ascii_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.rFonts
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    r_fonts.set(qn("w:eastAsia"), east_asia)
    r_fonts.set(qn("w:ascii"), ascii_name)
    r_fonts.set(qn("w:hAnsi"), ascii_name)
    r_fonts.set(qn("w:cs"), ascii_name)


def set_container_text(
    container,
    text: str,
    alignment=WD_ALIGN_PARAGRAPH.CENTER,
    east_asia: str = "宋体",
    ascii_name: str = "Times New Roman",
    size_pt: float = 10.5,
    bold: bool = False,
):
    paragraph = ensure_paragraph(container)
    clear_paragraph(paragraph)
    paragraph.alignment = alignment
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run(text)
    set_run_font(run, east_asia=east_asia, ascii_name=ascii_name, size_pt=size_pt, bold=bold)
    return paragraph


def add_field(paragraph, instruction: str, placeholder: str = "") -> None:
    begin = paragraph.add_run()
    fld_char = OxmlElement("w:fldChar")
    fld_char.set(qn("w:fldCharType"), "begin")
    fld_char.set(qn("w:dirty"), "true")
    begin._r.append(fld_char)

    instr_run = paragraph.add_run()
    instr = OxmlElement("w:instrText")
    instr.set(XML_SPACE, "preserve")
    instr.text = instruction
    instr_run._r.append(instr)

    separate = paragraph.add_run()
    separate_char = OxmlElement("w:fldChar")
    separate_char.set(qn("w:fldCharType"), "separate")
    separate._r.append(separate_char)

    if placeholder:
        paragraph.add_run(placeholder)

    end = paragraph.add_run()
    end_char = OxmlElement("w:fldChar")
    end_char.set(qn("w:fldCharType"), "end")
    end._r.append(end_char)


def set_page_x_of_y(container, label: str = "", alignment=WD_ALIGN_PARAGRAPH.CENTER):
    paragraph = ensure_paragraph(container)
    clear_paragraph(paragraph)
    paragraph.alignment = alignment
    if label:
        set_run_font(paragraph.add_run(label))
    set_run_font(paragraph.add_run("第 "))
    add_field(paragraph, " PAGE ", "1")
    set_run_font(paragraph.add_run(" 页 / 共 "))
    add_field(paragraph, " NUMPAGES ", "1")
    set_run_font(paragraph.add_run(" 页"))
    return paragraph


def unlink_section_headers_footers(section, include_first: bool = True, include_even: bool = True) -> None:
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    if include_even:
        section.even_page_header.is_linked_to_previous = False
        section.even_page_footer.is_linked_to_previous = False
    if include_first:
        section.first_page_header.is_linked_to_previous = False
        section.first_page_footer.is_linked_to_previous = False


def configure_headers_footers(
    document,
    odd_header: str | None = None,
    even_header: str | None = None,
    first_header: str | None = None,
    odd_footer: str | None = None,
    even_footer: str | None = None,
    first_footer: str | None = None,
    page_x_of_y: bool = False,
) -> None:
    if even_header is not None or even_footer is not None:
        document.settings.odd_and_even_pages_header_footer = True

    for section in document.sections:
        unlink_section_headers_footers(section, include_first=True, include_even=True)
        if first_header is not None or first_footer is not None:
            section.different_first_page_header_footer = True
        if odd_header is not None:
            set_container_text(section.header, odd_header)
        if even_header is not None:
            set_container_text(section.even_page_header, even_header)
        if first_header is not None:
            set_container_text(section.first_page_header, first_header)
        if page_x_of_y:
            set_page_x_of_y(section.footer, odd_footer or "")
            if even_footer is not None:
                set_page_x_of_y(section.even_page_footer, even_footer)
            if first_footer is not None:
                set_page_x_of_y(section.first_page_footer, first_footer)
        else:
            if odd_footer is not None:
                set_container_text(section.footer, odd_footer)
            if even_footer is not None:
                set_container_text(section.even_page_footer, even_footer)
            if first_footer is not None:
                set_container_text(section.first_page_footer, first_footer)
