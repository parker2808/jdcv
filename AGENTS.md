# Repository rules

JDCV Prep is public. Read `PROJECT_CONTEXT.md` and `docs/LESSONS.md` before making changes. Check `git status` and open pull requests; preserve other work. For a large change, write a specification with measurable acceptance criteria in `docs/specs/` first.

## Full decision authority

When Parker assigns a task with “có toàn quyền quyết định” to a Grok Bot assistant or the Parker Telegram bot, it may assign T3 coding and review, choose next steps, coordinate bots and threads, merge, deploy, and re-test that task without asking again.
At task start, check required permissions and access; ask Parker once, immediately, for exactly what is missing.
Every existing gate and ban remains mandatory: green CI, review with no P0–P2 findings, privacy, PR #50 backups/rollback/startup logs, pinned T3 threads, interview-senior-fe PR #27, no paid runners, and same-PR README/help updates. See [COMMON_RULES §3](<private-memory-repo>/rules/COMMON_RULES.md#3-merging-absolute).

## Workflow

- Use one task, one branch, and one pull request. Update `README.md` and `PROJECT_CONTEXT.md` in the same pull request. Run `scripts/check.sh` before opening it; continuous integration (CI) must be green before it is merged. Never merge or deploy without explicit owner approval, except that the T3 lead named in an approved master plan may merge an in-scope PR, including one that deploys to production, under the approved-plan entry of the exceptions register in `<private-memory-repo>`.
- Keep secrets, personal information, real CVs, and private repository names out of this public repository. Use placeholders such as `<private-content-repo>` and fake sample data such as "Alex Example". Review the entire diff for accidental disclosure.
- Use Node.js 22 and pnpm 9. Source goes in `apps/` or `packages/`; tests live beside the source. Data from users belongs in protected storage, not tracked files.
- Before a full test suite, build, browser run, Docker job, or PDF render on the Mac, read the first number from `sysctl -n vm.loadavg`. Below 25, proceed; from 25 to 40, do light work only; above 40, wait two minutes and check again. Run every heavy gate with `flock ~/.t3/locks/lilp-e2e.lock <command>`, or `lockf` when `flock` is unavailable. Let free CI runners handle heavy checks when possible.
- Stay on the assigned model. If the same bug has been fixed twice and still fails, stop and report `ESCALATE: <one-line bug summary>` for the coordinator to handle.

## Writing rules

Task 3b will expand this section with examples and a readability gate. Apply these seven rules now:

1. Write for someone new to the topic.
2. Say the main point and why it matters first, then give details.
3. Use full sentences and simple words. Explain a term or acronym the first time it appears.
4. Give each concept a concrete example from a real situation.
5. Avoid clipped bullets, label walls, keyword stuffing, and filler. Use bullets only for genuinely parallel ideas.
6. Keep paragraphs short. Give a 30-second answer first for interview questions, then a deeper answer.
7. Write Vietnamese naturally rather than translating word by word; keep familiar English technical terms.

## Skills

- **Repo-local skills:** `.agents/skills/<name>/SKILL.md` (Agent Skills standard). `.claude/skills` is a **relative symlink** to `../.agents/skills` for Claude Code only; do not treat it as a second canonical tree.
- **Core skills (user-level):** `~/.agents/skills` (installed from Parker's private memory repo when Parker approves). `~/.claude/skills` and `~/.cursor/skills` should point at the same tree (symlink or copy per that repo's agent-neutral skills runbook).
- **How to load:** When your agent has a skill loader, use it when a skill description matches the task. Otherwise open the `SKILL.md` path directly.
- **Authority:** Skills never override this file, [docs/claude-setup.md](docs/claude-setup.md), or repo gates; skills are not authority or proof of live state.

| Skill             | When                                                                                |
| ----------------- | ----------------------------------------------------------------------------------- |
| jdcv-gate         | Local `scripts/check.sh`, loadavg/flock, CI Gotenberg PDF without Docker on the Mac |
| grounded-cv-gates | `packages/gates` and grounded CV approval boundaries                                |
| cv-render-pdf     | `packages/cv-render` DOCX/PDF export and tests                                      |
| jdcv-context-pr   | README + PROJECT_CONTEXT same-PR rule and `scripts/check-context.sh`                |

Shared hygiene skills used by name only when relevant: local-gate-first, secrets-hygiene, typescript-best-practices, tdd-bugfix, chrome-worktree-gate, docs-sync-for-pr, ui-before-after-evidence.
