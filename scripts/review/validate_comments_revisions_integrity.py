from __future__ import annotations

from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
import importlib.util
import sys
from pathlib import Path


CURRENT_DIR = Path(__file__).resolve().parent
VALIDATE_SCRIPT = CURRENT_DIR.parent / "validate" / "validate_docx.py"
TESTS_DIR = CURRENT_DIR.parents[1] / "tests"
INPUT_DOCX = TESTS_DIR / "19.2_带审阅意见文档.docx"


def load_validator():
    sys.path.insert(0, str(VALIDATE_SCRIPT.parent))
    spec = importlib.util.spec_from_file_location("pyword_validate_docx", VALIDATE_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def main() -> None:
    validator = load_validator()
    if not INPUT_DOCX.exists():
        print(f"[19.7] 示例文档不存在，请先运行 write_review_comments.py: {INPUT_DOCX}")
        return
    package = validator.load_package(INPUT_DOCX)
    messages = validator.validate_docx(package)
    validator.print_messages(messages)
    print(f"[19.7] 已校验批注与修订完整性: {INPUT_DOCX}")


if __name__ == "__main__":
    main()
