---
name: jdcv-gate
description: >-
  Run scripts/check.sh and interpret jdcv local vs CI gates; loadavg and flock
  rules from AGENTS.md; never start Docker on the Mac for Gotenberg PDF. Use
  before opening a PR or when asked if the repo is green.
---

# jdcv local gate

Authority stays in [AGENTS.md](../../../AGENTS.md). Complement with **local-gate-first**, **secrets-hygiene**, and **chrome-worktree-gate** when those apply.

## Command

From the repository root:

```sh
scripts/check.sh
```

## What the script runs

Read [scripts/check.sh](../../../scripts/check.sh) before claiming readiness. In order it:

1. Optional **gitleaks** on `main..HEAD` and staged changes (skips with a stderr note when gitleaks is missing; CI still scans history).
2. `pnpm format:check`, `pnpm lint`, `pnpm typecheck`, `pnpm schema:check`, `pnpm test`, `pnpm build`.
3. `git diff --check` and `git diff --cached --check`.

`pnpm test` includes package tests. The **Gotenberg PDF** conversion test in `packages/cv-render` runs only when `GOTENBERG_URL` is set. CI starts a service container; **do not start Docker on the Mac** for that job—report **NOT RUN** locally if PDF conversion was not exercised.

## Shared Mac hygiene (reference AGENTS.md)

Before a full test suite, build, browser run, Docker job, or PDF render on the Mac, read the first number from `sysctl -n vm.loadavg`: below 25 proceed; 25–40 light work only; above 40 wait two minutes and recheck. Run heavy gates with `flock ~/.t3/locks/lilp-e2e.lock <command>` (or `lockf` when `flock` is unavailable). Prefer free CI for heavy checks when possible.

If a future step launches Chrome or Chromium locally, both `--use-mock-keychain` and `--password-store=basic` are required; otherwise **NOT RUN**.

## Procedure

1. Work in a worktree from latest `origin/main` when running a full gate.
2. Run `scripts/check.sh`; paste exact command and outcome in the PR body.
3. Note any skipped steps (gitleaks absent, Gotenberg/PDF NOT RUN, browser NOT RUN).
4. Do not merge or deploy without owner approval even when local checks pass.
