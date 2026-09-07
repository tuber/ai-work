#!/usr/bin/env python3
"""Print a compact JSON inventory of a project's .ai context workspace."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


LIVE_DIRS = ("requirements", "decisions", "concepts", "drafts")
META_FIELDS = (
    "schema_version", "id", "doc_type", "status", "workflow_step", "owner", "last_updated"
)


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}
    parts = re.split(r"^---\s*$", text, maxsplit=2, flags=re.MULTILINE)
    if len(parts) < 3:
        return {}
    result: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" not in line or line.startswith((" ", "\t")):
            continue
        key, value = line.split(":", 1)
        if key in META_FIELDS:
            result[key] = value.strip().strip('"\'')
    return result


def inspect(project_root: Path) -> dict[str, object]:
    root = project_root.expanduser().resolve()
    workspace = root / ".ai"
    if not workspace.is_dir():
        raise FileNotFoundError(f"AI workspace not found: {workspace}")
    records = []
    for directory in LIVE_DIRS:
        base = workspace / directory
        paths = sorted(base.rglob("*.md")) if base.is_dir() else []
        for path in paths:
            records.append({
                "path": path.relative_to(workspace).as_posix(),
                "metadata": frontmatter(path),
            })
    current_meta = frontmatter(workspace / "current.md")
    return {
        "project_root": str(root),
        "workspace": str(workspace),
        "workflow_step": current_meta.get("workflow_step"),
        "current_metadata": current_meta,
        "issues_metadata": frontmatter(workspace / "issues.md"),
        "records": records,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", nargs="?", default=".")
    args = parser.parse_args()
    try:
        result = inspect(Path(args.project_root))
    except (FileNotFoundError, OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

