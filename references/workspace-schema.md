# Workspace schema

Read this reference when validating, extending, or repairing the `.ai/` format.

## Layout

```text
.ai/
├── README.md
├── manifest.yaml
├── current.md
├── issues.md
├── requirements/
├── decisions/
├── concepts/
├── drafts/
├── attachments/
└── archive/
```

The four live record directories may use service or domain subdirectories. `attachments/` stores
source files such as images, CSV templates, and office documents that support a record but are not
themselves authoritative project state.

## Root authorities

- `manifest.yaml`: stable workspace and project identity. It must not contain live progress.
- `current.md`: current objective, progress, blockers, next action, and verification.
- `issues.md`: unique issue identifiers and lifecycle status.

## Record metadata

Every Markdown record below `requirements/`, `decisions/`, `concepts/`, and `drafts/` requires:

```yaml
---
schema_version: 1
id: REQ-example-001
doc_type: requirement
status: draft
owner: unassigned
last_updated: YYYY-MM-DD
tags: []
related_issues: []
supersedes:
superseded_by:
---
```

Allowed statuses:

| Type | Statuses |
|---|---|
| requirement | `draft`, `review`, `approved`, `done`, `superseded` |
| decision | `proposed`, `accepted`, `superseded` |
| concept | `draft`, `stable`, `outdated`, `superseded` |
| draft | `active`, `promoted`, `archived` |

Use stable, readable record IDs. Recommended forms are `REQ-<scope>-NNN`, `DEC-<scope>-NNN`,
`CON-<scope>-NNN`, and `DRF-<scope>-NNN`. Never reuse an ID.

## Issue lifecycle

Use `ISS-<scope>-NNN` and the lifecycle:

```text
open -> investigating -> confirmed -> resolved -> verified -> closed
```

`deferred` and `wont-fix` are allowed when the reason is recorded. Issue severity is `critical`,
`high`, `medium`, or `low`.

