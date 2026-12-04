# Claude Code setup

This file holds Claude Code permission rules moved from [CLAUDE.md](../CLAUDE.md). [AGENTS.md](../AGENTS.md) remains canonical for repository policy.

Full decision authority still flows from [AGENTS.md](../AGENTS.md#full-decision-authority).

## Claude Code permissions ([.claude/settings.json](../.claude/settings.json))

- Allowed: reads inside the repo, the local gate commands, exact read-only `git status/diff/log/show/branch` forms, `git fetch origin`, `git add` of named files or of paths under `docs/`, `packages/` and `scripts/` (never `-A`, `.` or `-f`), `git commit -m`, and gate worktrees named `~/.t3/worktrees/jdcv/gate-*`.
- Commits: `--no-verify` and `-n` are denied so the pre-commit checks always run.
- Pushes: only `git push [-u] origin <prefix>/<name>` for `chore/`, `feat/`, `fix/`, `docs/` and `test/` is allowed, with the explicit branch name rather than `HEAD`. Pushes to `main`/`master`, `HEAD`, `refs/*`, refspecs (`:`, `+`), any extra argument after the branch, and every dash option after the first argument (force, delete, mirror, all, clusters such as `-fu`) are denied. Any other `git push` is not allowed silently.
- Secrets and private data: reads of `.env*`, token, credential, key and `.pem` files, the T3 user-data, runtime and cache folders, SSH, cloud and deploy-tool credentials, the bot fallback folder, the database env file, the private CV folder (`JDCV_PRIVATE_CV_DIR` default) and the private queue folder are denied. **`~/.t3/worktrees`, `~/.t3/locks` and `~/.t3/bin` stay usable** because T3 worktrees live there (decision 24 Nov 2026).
- Deploys: `vercel --prod`, `render deploy`, `pnpm prod:*` / `npm run prod:*` and bot-job `launchctl` start/stop/restart are denied. Other `vercel`, `render`, `launchctl` and `docker` use, and `gh pr merge`, ask first.
- Edits to `.claude/**` and `.agents/**` ask first.
- These glob rules are best-effort. `Read` denies do not cover every Bash reader (`cat`, `rg`, an interpreter), and a pattern cannot express "exactly one refspec". The real guards are server-side branch protection on `main`, green CI and human review of every PR.
