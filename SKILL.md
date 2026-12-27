---
name: ai-workspace
description: Initialize, maintain, load, or validate a repository-local `.ai/` workspace for AI-assisted software, hardware, or mixed-project delivery. Use for project context, requirements, module planning, verification, release readiness, and project handoff; do not use for unrelated code changes.
---

# AI Workspace

Use the project-local `.ai/` directory as the durable context for an AI-assisted delivery: a
delivery-context ledger where specifications anchor the process and code and verification anchor the
facts. Its place in the spec-driven spectrum is **spec-first**: specifications lead and anchor the
work, but the records are not compiled into the product (spec-as-source), so code and verification
remain the authority for what is. It records project-level intent, independently deliverable modules,
their interfaces, and
evidence for each delivery stage. The format is maintained for Codex/OpenAI use; do not add or preserve
Claude-specific installation, command, or instruction-file conventions.

This skill requires Python 3.9+ and local filesystem access. Resolve `<skill-root>` to the
directory containing this `SKILL.md`; invoke bundled scripts with absolute paths.

## Choose an operation

- `init-aiwork`: create an empty, module-aware `.ai/` workspace. It never overwrites an existing
  `.ai/` directory.
- `load-ai-context`: restore only the context required for the current task and report where
  delivery stopped.
- `validate-aiwork`: check the workspace structure and metadata without changing project content.
- Context maintenance: capture or refine requirements, record a decision, plan work, record test
  evidence, assess release readiness, or update the current state. Make only the records required
  by the requested work.

When multiple operations are requested, initialize before documenting project facts; validate after
using an existing validation operation.

## Initialize and organize modules

Resolve the project path named by the user. Otherwise use the current Git repository root; if the
current directory is not in a repository, use the current directory.

```text
python "<skill-root>/scripts/init_aiwork.py" "<project-root>"
python "<skill-root>/scripts/validate_aiwork.py" "<project-root>"
```

The initializer creates an empty project workspace. Create a module directory from the structure in
the schema only when its delivery boundary is known; do not infer modules mechanically from source
repository folders.

## Work with the delivery lifecycle

Read [the workspace schema](references/workspace-schema.md) when creating records, changing stage,
or diagnosing validation errors.

`current.md` is the sole authority for the active delivery stage, objective, progress, blockers,
next action, and verification summary. The standard stages are `intake`, `discovery`, `confirmed`,
`planned`, `implementing`, `verifying`, `ready_to_release`, `released`, and `operating`.

- Keep project-wide goals, cross-module requirements, decisions, releases, and operations at the
  workspace root.
- Keep module-specific requirements, designs, plans, and test evidence below its module directory.
- Put a contract shared by modules in `integrations/`, never inside one side's module directory. An
  approved contract is the shared authority for its boundary: a module whose implementation diverges
  from it has a defect, and the contract changes only through its record (with a decision when
  trade-offs exist).
- Link records with stable IDs. Record an unproven assumption as a draft or issue, not a fact.
- State a requirement's acceptance criteria so they are testable — each names an observable outcome
  and how to check it (a command, a threshold, or an observable) — otherwise `done` cannot be decided
  objectively.
- Advance a delivery stage only when the schema's required evidence exists. Human approval remains
  necessary for scope commitments, architecture acceptance, production release, procurement, and
  safety or compliance acceptance.
- A record may reach a completed status (`done`, `passed`, `accepted`) only with reproducible
  evidence — a hash, a command with its result, a commit, or a report — not an unproven claim;
  completion is not release approval.
- When closing a stage or milestone, reconcile active records against actual artifacts (builds,
  tests, runs): supersede records that are stale or replaced, and file issues where implementation
  diverges from confirmed intent.

For a context update, read `manifest.yaml`, `project.md`, `current.md`, `issues.md`, and the
current module's `module.md`; then read only directly linked active records and interfaces. Do not
load unrelated modules or archived material by default.

## Validate and report

Run:

```text
python "<skill-root>/scripts/validate_aiwork.py" "<project-root>"
```

Report the stage, current objective, completed work, work in progress, blockers, linked evidence,
and next action. Validation checks structure and lightweight metadata; it does not prove that a
requirement was implemented or a release is safe.

## Invariants

- `manifest.yaml` contains stable identity and common commands, never live progress.
- `current.md` is the authority for live project status; `issues.md` is the authority for issue IDs
  and lifecycle.
- `module.md` is the authority for a module's boundary, dependencies, and local status.
- Code, configuration, and successful verification are the authority for description (what is);
  confirmed requirements, decisions, and integration contracts are the authority for intent (what
  should be). Resolve a conflict by first deciding which side is stale, then supersede the record or
  file an issue — neither side always wins.
- Do not delete historical records. Supersede or archive them with links instead.
