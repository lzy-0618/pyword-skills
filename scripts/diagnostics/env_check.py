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
import importlib
import json
import platform
import sys
from dataclasses import asdict, dataclass


MIN_PYTHON = (3, 10)
REQUIRED_MODULES = [
    ("docx", "python-docx"),
    ("lxml", "lxml"),
]


@dataclass
class CheckResult:
    name: str
    ok: bool
    version: str = ""
    message: str = ""


def check_python() -> CheckResult:
    current = sys.version_info[:3]
    ok = current >= MIN_PYTHON
    version = ".".join(str(part) for part in current)
    minimum = ".".join(str(part) for part in MIN_PYTHON)
    message = "OK" if ok else f"Python 版本过低，需要 >= {minimum}"
    return CheckResult(name="python", ok=ok, version=version, message=message)


def check_module(module_name: str, package_name: str) -> CheckResult:
    try:
        module = importlib.import_module(module_name)
    except Exception as exc:  # pragma: no cover - environment dependent
        return CheckResult(
            name=package_name,
            ok=False,
            message=f"未安装或无法导入：{exc}",
        )
    version = getattr(module, "__version__", "")
    return CheckResult(name=package_name, ok=True, version=str(version), message="OK")


def run_checks() -> list[CheckResult]:
    results = [check_python()]
    results.extend(check_module(module_name, package_name) for module_name, package_name in REQUIRED_MODULES)
    return results


def print_text(results: list[CheckResult]) -> None:
    ready = all(item.ok for item in results)
    print("READY" if ready else "NOT READY")
    print(f"Platform: {platform.platform()}")
    for item in results:
        status = "OK" if item.ok else "FAIL"
        suffix = f" ({item.version})" if item.version else ""
        print(f"- [{status}] {item.name}{suffix}: {item.message}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Check PyWord runtime requirements.")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON.")
    args = parser.parse_args()

    results = run_checks()
    ready = all(item.ok for item in results)
    if args.json:
        print(json.dumps({"ready": ready, "checks": [asdict(item) for item in results]}, ensure_ascii=False, indent=2))
    else:
        print_text(results)
    raise SystemExit(0 if ready else 1)


if __name__ == "__main__":
    main()
