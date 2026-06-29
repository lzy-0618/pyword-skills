from __future__ import annotations

from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
from pathlib import Path

from docx import Document

from docx_styles import prepare_common_styles
from docx_textops import replace_text_everywhere
from docx_enhance_presets import PUNCTUATION_REPLACEMENTS_ZH

TESTS_DIR = Path(__file__).resolve().parents[2] / "tests"


def main() -> None:
    TESTS_DIR.mkdir(parents=True, exist_ok=True)
    output_path = TESTS_DIR / "15.2_中英文标点规范化示例.docx"

    document = Document()
    prepare_common_styles(document)
    document.add_paragraph("中英文标点规范化示例", style="ThesisTitle1")
    document.add_paragraph("研究目标: 提升模型精度, 提高效率; 并完善输出格式 (适用于中文报告).", style="ThesisBody")

    replace_text_everywhere(document, PUNCTUATION_REPLACEMENTS_ZH)
    document.save(output_path)

    print(f"[15.2] 已生成中英文标点规范化示例文档: {output_path}")


if __name__ == "__main__":
    main()

