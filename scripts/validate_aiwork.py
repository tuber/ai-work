#!/usr/bin/env python3
"""Validate required structure and lightweight metadata in a project-local .ai workspace."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_DIRS = ("requirements", "decisions", "concepts", "drafts", "attachments", "archive")
REQUIRED_ROOT_FILES = ("README.md", "manifest.yaml", "current.md", "issues.md")
LIVE_TYPES = {
    "requirements": ("requirement", {"draft", "review", "approved", "done", "superseded"}),
    "decisions": ("decision", {"proposed", "accepted", "superseded"}),
    "concepts": ("concept", {"draft", "stable", "outdated", "superseded"}),
    "drafts": ("draft", {"active", "promoted", "archived"}),
}
RECORD_FIELDS = {
    "schema_version", "id", "doc_type", "status", "owner", "last_updated", "tags",
    "related_issues", "supersedes", "superseded_by",
}


def parse_frontmatter(path: Path) -> dict[str, str]:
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
        result[key.strip()] = value.strip().strip('"\'')
    return result


def validate(project_root: Path) -> list[str]:
    workspace = project_root.expanduser().resolve() / ".ai"
    errors: list[str] = []
    if not workspace.is_dir():
        return [f"missing workspace: {workspace}"]
    for name in REQUIRED_ROOT_FILES:
        if not (workspace / name).is_file():
            errors.append(f"missing root file: {name}")
    for name in REQUIRED_DIRS:
        if not (workspace / name).is_dir():
            errors.append(f"missing directory: {name}/")
    manifest = workspace / "manifest.yaml"
    if manifest.is_file():
        manifest_text = manifest.read_text(encoding="utf-8")
        for key in ("schema_version", "workspace_name", "project_name", "project_root", "created_at"):
            if not re.search(rf"^{re.escape(key)}\s*:", manifest_text, flags=re.MULTILINE):
                errors.append(f"manifest.yaml missing key: {key}")
    expected_root = {
        "current.md": ("current", {"active"}, {"workflow_step", "last_updated"}),
        "issues.md": ("issues", {"active"}, {"last_updated"}),
    }
    for name, (doc_type, statuses, extra_fields) in expected_root.items():
        path = workspace / name
        if not path.is_file():
            continue
        meta = parse_frontmatter(path)
        required = {"schema_version", "doc_type", "status"} | extra_fields
        for field in sorted(required - meta.keys()):
            errors.append(f"{name} missing frontmatter field: {field}")
        if meta.get("doc_type") != doc_type:
            errors.append(f"{name} has invalid doc_type: {meta.get('doc_type')}")
        if meta.get("status") not in statuses:
            errors.append(f"{name} has invalid status: {meta.get('status')}")
    seen_ids: dict[str, str] = {}
    for directory, (doc_type, statuses) in LIVE_TYPES.items():
        base = workspace / directory
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            relative = path.relative_to(workspace).as_posix()
            meta = parse_frontmatter(path)
            for field in sorted(RECORD_FIELDS - meta.keys()):
                errors.append(f"{relative} missing frontmatter field: {field}")
            if meta.get("doc_type") != doc_type:
                errors.append(f"{relative} has invalid doc_type: {meta.get('doc_type')}")
            if meta.get("status") not in statuses:
                errors.append(f"{relative} has invalid status: {meta.get('status')}")
            record_id = meta.get("id")
            if record_id:
                if record_id in seen_ids:
                    errors.append(f"duplicate record id {record_id}: {seen_ids[record_id]} and {relative}")
                else:
                    seen_ids[record_id] = relative
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", nargs="?", default=".")
    args = parser.parse_args()
    try:
        errors = validate(Path(args.project_root))
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("INVALID:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"VALID: {(Path(args.project_root).expanduser().resolve() / '.ai')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

