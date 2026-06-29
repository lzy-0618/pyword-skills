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

from docx_headers_footers import configure_headers_footers


TESTS_DIR = Path(__file__).resolve().parents[2] / "tests"
SOURCE_DOCX = TESTS_DIR / "测试文档.docx"
OUTPUT_DOCX = TESTS_DIR / "9.3_多节页眉页脚完整示例.docx"


def main() -> None:
    OUTPUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE_DOCX, OUTPUT_DOCX)
    document = Document(OUTPUT_DOCX)

    configure_headers_footers(
        document,
        odd_header="三维重建技术研究",
        even_header="THESIS ON 3D RECONSTRUCTION",
        first_header="毕业论文",
        odd_footer="奇数页 ",
        even_footer="偶数页 ",
        first_footer="首页 ",
        page_x_of_y=True,
    )

    document.save(OUTPUT_DOCX)
    print(f"[9.3] 已生成多节页眉页脚完整示例: {OUTPUT_DOCX}")


if __name__ == "__main__":
    main()
