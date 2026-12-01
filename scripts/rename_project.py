"""Rename the template into a real project.

    uv run python scripts/rename_project.py defect-detection-service

Replaces `ml-project-template` / `ml_project_template` everywhere, moves the package
folder, then tells you to run `uv lock && uv sync`.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

OLD_DIST = "ml-project-template"
OLD_PKG = "ml_project_template"
SKIP_DIRS = {".git", ".venv", ".mypy_cache", ".ruff_cache", ".pytest_cache", "__pycache__"}
TEXT_SUFFIXES = {".py", ".toml", ".md", ".yml", ".yaml", ".lock", ".txt", ".cfg", ".ini", ""}


def main(argv: list[str]) -> int:
    if len(argv) != 2 or not re.fullmatch(r"[a-z][a-z0-9-]*", argv[1]):
        print("usage: rename_project.py <new-name>   (lowercase letters, digits, hyphens)")
        return 2
    new_dist = argv[1]
    new_pkg = new_dist.replace("-", "_")
    root = Path(__file__).resolve().parent.parent

    changed = 0
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts) or not path.is_file():
            continue
        if path.suffix not in TEXT_SUFFIXES or path.name == "rename_project.py":
            continue
        text = path.read_text(encoding="utf-8")
        new_text = text.replace(OLD_DIST, new_dist).replace(OLD_PKG, new_pkg)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            changed += 1

    old_dir = root / "src" / OLD_PKG
    if old_dir.exists():
        shutil.move(str(old_dir), str(root / "src" / new_pkg))

    print(f"Renamed to {new_dist} (package {new_pkg}); {changed} files updated.")
    print("Now run:  uv lock && uv sync && make check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
