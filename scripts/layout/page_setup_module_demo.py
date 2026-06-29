from __future__ import annotations

from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
import shutil
from pathlib import Path

from docx import Document

from docx_sections import MarginsCm, add_configured_section, apply_page_setup, set_columns, set_page_numbering


TESTS_DIR = Path(__file__).resolve().parents[2] / "tests"
SOURCE_DOCX = TESTS_DIR / "测试文档.docx"
OUTPUT_DOCX = TESTS_DIR / "8.6_统一页面设置模块示例.docx"


def main() -> None:
    OUTPUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE_DOCX, OUTPUT_DOCX)
    document = Document(OUTPUT_DOCX)

    apply_page_setup(document, page_size="A4", orientation="portrait", margins=MarginsCm(top=2.54, bottom=2.54, left=3.18, right=2.54))
    set_page_numbering(document.sections[0], start=1, fmt="decimal")

    landscape = add_configured_section(document, start="new_page", page_size="A4", orientation="landscape")
    set_columns(landscape, count=2, space_cm=0.8)
    document.add_paragraph("横向双栏节示例")
    document.add_paragraph("本节通过 docx_sections.py 统一设置纸张、方向、页边距、栏数和页码起始。")

    document.save(OUTPUT_DOCX)
    print(f"[8.6] 已生成统一页面设置模块示例: {OUTPUT_DOCX}")


if __name__ == "__main__":
    main()
