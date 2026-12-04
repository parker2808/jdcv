---
name: jdcv-context-pr
description: >-
  Same-PR README and PROJECT_CONTEXT updates, scripts/check-context.sh, branch
  naming, and no merge/deploy without owner approval. Use when opening or
  refreshing a jdcv pull request.
---

# jdcv context and pull requests

Authority: [AGENTS.md](../../../AGENTS.md) workflow section.

## Same pull request

- One task, one branch, one PR.
- Update **[README.md](../../../README.md)** and **[PROJECT_CONTEXT.md](../../../PROJECT_CONTEXT.md)** in the same PR (Help/usage parity when README changes).
- Run `scripts/check.sh` before opening; CI must be green before human merge.
- **Never merge or deploy** without explicit owner approval.

## Context script

[scripts/check-context.sh](../../../scripts/check-context.sh) compares `origin/main...HEAD` (optional base argument, default `origin/main`):

- When the diff is non-empty, the change list must include `README.md`.
- When any changed path is not under `docs/` and is not exactly `README.md`, the change list must also include `PROJECT_CONTEXT.md` (paths under `docs/` and `README.md` alone do not trigger this rule).

Run it locally before push when the PR may touch paths outside `docs/` and `README.md`:

```sh
scripts/check-context.sh
```

## Branch names

Use conventional prefixes: `chore/`, `feat/`, `fix/`, `docs/`, `test/` (matches Claude push allow list in [docs/claude-setup.md](../../../docs/claude-setup.md)).

## PROJECT_CONTEXT expectations

Keep **Current state** accurate (pre-alpha scope, open integrations). Add a dated **Changelog** bullet for material doc or policy changes. Use placeholders (`<private-content-repo>`) and fictional names only—no private repo names or secrets.

## Skills to combine

**local-gate-first**, **docs-sync-for-pr**, **secrets-hygiene**, and **jdcv-gate** for the full pre-PR checklist.
