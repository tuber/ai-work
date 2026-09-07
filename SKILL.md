---
name: ai-workspace
description: Initialize, load, or validate a repository-local .ai project context workspace. Use when a user asks to run init-aiwork, load-ai-context, validate-aiwork, create an AI work directory, resume project progress, or identify the current objective, blockers, next action, and verification state. Project analysis, context updates, and legacy migration are outside this skill.
---

# AI Workspace

Manage a tool-neutral `.ai/` context workspace. Keep this skill project-independent; project facts
belong only in the target repository's `.ai/` directory.

This skill requires Python 3.9+ and local filesystem access. Initialization writes only a new
project-local `.ai/` directory; loading and validation are read-only.

Resolve `<skill-root>` to the directory containing this `SKILL.md`. Run bundled scripts by their
absolute path below; do not assume the current working directory is the skill directory. Use an
available Python 3 launcher and quote both paths when they may contain spaces.

## Select the operation

- `init-aiwork` or `init_aiwork`: create an empty `.ai/` workspace.
- `load-ai-context` or `load_ai_context`: read the workspace and report where work stopped.
- `validate-aiwork`: check structure and metadata without changing project content.

If the user combines operations, run them in that order. Do not infer project analysis, context
updates, legacy migration, or code changes from these operations.

## Resolve the project root

Use the project path named by the user. Otherwise use the current Git repository root; if the
current directory is not in a Git repository, use the current directory.

## Initialize

Run:

```text
python "<skill-root>/scripts/init_aiwork.py" "<project-root>"
```

The initializer must not overwrite an existing `.ai/`. It creates only the neutral skeleton and
leaves `workflow_step: initialized`. Do not analyze source code or migrate `.aiWork`, `aiGptWork`,
or other legacy notes during initialization. Then run
`python "<skill-root>/scripts/validate_aiwork.py" "<project-root>"` and report that project understanding
has not started.

## Load context

Keep this operation read-only.

1. Run `python "<skill-root>/scripts/inspect_ai_context.py" "<project-root>"`.
2. Read `.ai/manifest.yaml`, `.ai/current.md`, and `.ai/issues.md` fully.
3. Read front matter for live records under `requirements/`, `decisions/`, `concepts/`, and
   `drafts/`.
4. Load full records selectively in this order: records linked from `current.md`, approved
   requirements, accepted decisions, stable concepts, then active drafts.
5. Ignore archived, superseded, outdated, or done records unless a live record links to them or
   history is necessary to explain the current state.

Report at least: workflow step, current objective, completed progress, work in progress, blockers,
open issues, next action, and verification state. Stop after the status report unless the user also
authorized implementation.

## Validate

Run:

```text
python "<skill-root>/scripts/validate_aiwork.py" "<project-root>"
```

Report validation errors without modifying project files. Read
[the workspace schema](references/workspace-schema.md) only when diagnosing an error or editing the
format.

## Invariants

- The user's explicit request takes precedence over this skill's defaults and recommendations.
- `current.md` is the sole authority for current objective, progress, blockers, next action, and
  verification.
- `issues.md` is the sole authority for issue identifiers and lifecycle status.
- Prefer current code and successful verification over saved notes when they conflict.
- Never silently promote an inference to a stable fact.
- Never delete historical records; supersede or archive them during an explicitly authorized
  future update or migration.
- Keep raw logs and generated build output outside `.ai/`; retain only concise verification
  evidence.
