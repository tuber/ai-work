# Workspace schema

Read this reference when creating, updating, validating, or repairing `.ai/` records.

## Layout and ownership

```text
.ai/
├── project.md  roadmap.md  current.md  issues.md  manifest.yaml
├── requirements/ decisions/ integrations/ plans/ designs/ test/
├── releases/ operations/ concepts/ drafts/ attachments/ archive/
└── modules/<module-slug>/
    ├── module.md
    ├── requirements/ designs/ plans/ test/ operations/ attachments/
    └── archive/
```

Project-level directories hold records that affect the project as a whole or more than one module.
A module holds records that affect only its independently deliverable capability. `integrations/`
holds an interface, protocol, data contract, or integration agreement shared by modules; it is not
owned by either implementation module. Because a shared contract is not owned by one side, an
approved `integrations/` record is the authority for its boundary: a module whose implementation
diverges from it has a defect, and the contract changes only through that record (with a decision
when trade-offs exist).

This workspace is **spec-first**, not spec-as-source: specifications lead and anchor the work, but the
records are not compiled into the product, so code and verification remain the authority for what is.

`manifest.yaml` contains stable project identity and common commands. `project.md` defines the
project boundary. `roadmap.md` defines milestones. `current.md` is the authority for live project
status; `issues.md` is the authority for issue IDs and lifecycle. `module.md` is the authority for
each module's scope, dependencies, owner, risks, and local status.

## Current stage and gates

`current.md` uses one of the following `workflow_step` values:

| Stage | Minimum evidence before leaving the stage |
|---|---|
| `initialized` | Empty workspace has passed structure validation. |
| `intake` | Source, owner, problem statement, and intended outcome are captured. |
| `discovery` | Scope, unknowns, dependencies, and relevant modules are understood or tracked as issues. |
| `confirmed` | In-scope requirements have acceptance criteria and a human has confirmed scope/priority. |
| `planned` | Dependencies, implementation plan, verification approach, and delivery risks are recorded. |
| `implementing` | Work is linked to approved requirements and its module/interface records. |
| `verifying` | Relevant implementation evidence and test results are recorded; unresolved failures are issues. |
| `ready_to_release` | Release scope, deployment/rollback plan, known risks, and required approvals are recorded. |
| `released` | Deployment evidence and released version are recorded. |
| `operating` | Operational owner, monitoring/response guidance, and follow-up work are known. |

Stages describe delivery state, not permission to make an irreversible decision. Scope commitments,
architecture acceptance, production release, procurement, and safety/compliance acceptance require
explicit human approval in the relevant record.

## Record metadata

Every Markdown record inside a live record directory requires:

```yaml
---
schema_version: 1
id: REQ-device-001
doc_type: requirement
status: draft
owner: unassigned
last_updated: YYYY-MM-DD
tags: []
related_modules: []
related_records: []
related_issues: []
evidence: []
supersedes:
superseded_by:
---
```

Keep the relationship lists empty only when no relationship exists. Link records by stable ID, not
by a bare filename. Evidence is a concise reference to a test result, commit, deployment, report,
or external system; do not store raw build logs in `.ai/`.

A `requirement` is ready for `approved` only when its acceptance criteria are testable: each names an
observable outcome and how to check it (a command, a threshold, or an observable). Untestable criteria
such as "works well" or "improved" mean `done` cannot be decided objectively.

| Directory | `doc_type` | Allowed `status` | Recommended ID |
|---|---|---|---|
| `requirements/` | `requirement` | `draft`, `review`, `approved`, `done`, `superseded` | `REQ-<scope>-NNN` |
| `decisions/` | `decision` | `proposed`, `accepted`, `superseded` | `DEC-<scope>-NNN` |
| `integrations/` | `integration` | `draft`, `review`, `approved`, `deprecated`, `superseded` | `INT-<scope>-NNN` |
| `plans/` | `plan` | `draft`, `review`, `approved`, `active`, `done`, `superseded` | `PLN-<scope>-NNN` |
| `designs/` | `design` | `draft`, `review`, `approved`, `superseded` | `DSN-<scope>-NNN` |
| `test/` | `test-plan`, `test-case`, or `test-report` | `draft`, `ready`, `passed`, `failed`, `blocked`, `superseded` | `TST-<scope>-NNN` |
| `releases/` | `release` | `planned`, `ready`, `released`, `rolled_back`, `superseded` | `REL-<scope>-NNN` |
| `operations/` | `runbook`, `incident`, or `operation-review` | `active`, `resolved`, `superseded`, `archived` | `OPS-<scope>-NNN` |
| `concepts/` | `concept` | `draft`, `stable`, `outdated`, `superseded` | `CON-<scope>-NNN` |
| `drafts/` | `draft` | `active`, `promoted`, `archived` | `DRF-<scope>-NNN` |

Never reuse an ID. A record applies to the module containing it unless `related_modules` says
otherwise. Project-level records that affect one module still link that module explicitly.

## Module metadata and boundaries

Every `modules/<module-slug>/module.md` requires:

```yaml
---
schema_version: 1
id: MOD-device-firmware
doc_type: module
status: planned
module_type: hardware
owner: unassigned
last_updated: YYYY-MM-DD
depends_on: []
provides: []
consumes: []
risk_level: medium
---
```

`module_type` is `software`, `hardware`, or `hybrid`; `status` is `proposed`, `planned`,
`implementing`, `verifying`, `released`, `operating`, `on_hold`, or `retired`; and `risk_level` is
`low`, `medium`, `high`, or `critical`. The body states responsibilities, non-responsibilities,
delivery boundary, dependencies, acceptance approach, and applicable constraints. For hardware or
hybrid modules, include applicable BOM, prototype revision, procurement, production-test, thermal,
power, certification, and regulatory constraints.

## Issue lifecycle

Use `ISS-<scope>-NNN` and the lifecycle:

```text
open -> investigating -> confirmed -> resolved -> verified -> closed
```

`deferred` and `wont-fix` are allowed when the reason is recorded. Severity is `critical`, `high`,
`medium`, or `low`.
