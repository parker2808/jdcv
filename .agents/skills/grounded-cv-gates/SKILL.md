---
name: grounded-cv-gates
description: >-
  Explain packages/gates runGates checks and grounded CV approval boundaries;
  fictional data only in this public repo. Use when changing CV quality checks,
  worker export, or grounded proposal specs.
---

# Grounded CV and quality gates

Read [docs/specs/2026-11-16-grounded-cv-approval.md](../../../docs/specs/2026-11-16-grounded-cv-approval.md) for the owner DOCX proposal pipeline: private source only, every line starts pending, no export while pending.

Implementation: [packages/gates/src/index.ts](../../../packages/gates/src/index.ts). Entry point `runGates(input)` returns pass/fail with per-field reasons.

## What `runGates` checks (high level)

Supply only **fictional or synthetic** data in this repository's tests and fixtures—never real CVs, employers, or contact details.

| Area             | Intent                                                                              |
| ---------------- | ----------------------------------------------------------------------------------- |
| CV JSON          | Validates against `@jdcv/cv-render` schema; structural issues become gate failures. |
| Export approval  | Version match, pending/rejected proposals, defence requirements for approved edits. |
| Facts vs CV      | Companies, credentials, projects plausibility (dates, stacks) via `@jdcv/prompts`.  |
| Proposed changes | Examination and change policy on defended edits.                                    |
| Module           | Optional module v2 validation and language parity when a module is provided.        |
| Readability      | Optional independent reviewer callback on module entries.                           |
| Extracted text   | When `extracted.docx` / `extracted.pdf` provided, text consistency checks apply.    |

The Mac worker records a quality result and refuses completion when gates fail; the **dry run** does not load private facts automatically—production adapters must inject real private data outside public Git.

## Tests

```sh
pnpm exec vitest run packages/gates/src/index.test.ts
```

Examples use fictional timelines (e.g. technology appearing after a project start) and synthetic modules—mirror that pattern for new cases.

## Related docs

- [README.md](../../../README.md) — `packages/gates` overview in repository layout.
- [docs/specs/cv-export.md](../../../docs/specs/cv-export.md) — export boundary after approval.

Use **tdd-bugfix** when fixing gate logic; use **typescript-best-practices** for TypeScript changes.
