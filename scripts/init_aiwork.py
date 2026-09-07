#!/usr/bin/env python3
"""Create a project-local .ai context workspace without overwriting existing data."""

from __future__ import annotations

import argparse
import shutil
import sys
from datetime import date
from pathlib import Path


def render_tokens(root: Path, created_at: str) -> None:
    replacements = {"{{PROJECT_NAME}}": root.name, "{{CREATED_AT}}": created_at}
    for path in (root / ".ai").rglob("*"):
        if not path.is_file() or path.suffix not in {".md", ".yaml", ".yml"}:
            continue
        content = path.read_text(encoding="utf-8")
        for token, value in replacements.items():
            content = content.replace(token, value)
        path.write_text(content, encoding="utf-8")


def initialize(project_root: Path) -> Path:
    root = project_root.expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Project root is not a directory: {root}")
    destination = root / ".ai"
    if destination.exists():
        raise FileExistsError(f"Refusing to overwrite existing workspace: {destination}")
    template = Path(__file__).resolve().parent.parent / "assets" / "workspace-template" / ".ai"
    if not template.is_dir():
        raise FileNotFoundError(f"Workspace template is missing: {template}")
    shutil.copytree(template, destination)
    render_tokens(root, date.today().isoformat())
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", nargs="?", default=".")
    args = parser.parse_args()
    try:
        destination = initialize(Path(args.project_root))
    except (ValueError, FileExistsError, FileNotFoundError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"INITIALIZED: {destination}")
    print("workflow_step: initialized")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

