# Claude entry point

Read [AGENTS.md](AGENTS.md) first; it is canonical. Then read [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) and [docs/LESSONS.md](docs/LESSONS.md). This repo has no `AGENT_RULES.md` and no `CONTEXT.md`. Context is not authority or proof of live state.

Run `scripts/check.sh` as the full local gate; it mirrors the CI jobs (CI also runs the Gotenberg PDF test, which needs Docker, so do not start Docker on the Mac). Heavy gates on a shared Mac run one at a time under `lockf ~/.t3/locks/lilp-e2e.lock <command>` after reading `sysctl -n vm.loadavg`, as AGENTS.md describes. Merge and deploy require the gates and approvals in COMMON_RULES §3 (linked from [AGENTS.md](AGENTS.md#full-decision-authority)). Nothing in this file widens the authority AGENTS.md grants.

Claude only plans and reviews and never writes code; Cursor via T3 writes it, and hands-on fixes follow the standard process (branch, gate, independent review, Dev note, approvals). The 24-25 Nov 2026 Claude Code setup batch is a one-time exception, and the push permissions in docs/claude-setup.md exist for it; they end with it. Run gates only in a worktree created from the latest `origin/main`, and mark any step that would launch Chrome or Chromium without both `--use-mock-keychain` and `--password-store=basic` as NOT RUN. The current gate launches no browser. Messages to Parker are Vietnamese only; everything in this repository stays English and fictional.

Claude Code permissions and push/commit denies live in [docs/claude-setup.md](docs/claude-setup.md) ([.claude/settings.json](.claude/settings.json) is the runtime policy). Repo-local skills are defined in [AGENTS.md](AGENTS.md#skills); `.claude/skills` is a symlink for Claude Code discovery only.
