---
name: cv-render-pdf
description: >-
  Render approved CV JSON to DOCX/PDF via packages/cv-render; Gotenberg in CI
  only—do not start Docker on the Mac. Use when touching templates, PDF tests,
  or export approval wiring.
---

# CV render and PDF

Specification: [docs/specs/cv-render.md](../../../docs/specs/cv-render.md). Package: [packages/cv-render/](../../../packages/cv-render/).

## Flow

1. Caller supplies **approved** CV JSON plus an `ExportApproval` snapshot (version and line decisions from protected storage—not client assertions).
2. `renderDocx` fills the original `ats-classic` Word template (docxtemplater + PizZip).
3. `renderPdf` sends DOCX bytes to Gotenberg's LibreOffice route when a URL is available, then verifies extracted PDF text matches DOCX text (including Vietnamese diacritics).
4. Optional layout/fallback adapters exist for future HTML/Chromium paths; without a verified fallback, failures throw visibly.

The package **never** writes generated CVs to the repository filesystem.

## Local vs CI

- DOCX-only tests: `pnpm exec vitest run packages/cv-render/src/index.test.ts`
- PDF test in [packages/cv-render/src/index.test.ts](../../../packages/cv-render/src/index.test.ts) is skipped unless `GOTENBERG_URL` is set.
- CI provides Gotenberg via a workflow service container—**do not start Docker on the Mac** to satisfy PDF checks; report **NOT RUN** if only DOCX paths ran locally.

If local work ever launches Chrome/Chromium for a fallback, require both `--use-mock-keychain` and `--password-store=basic`; otherwise **NOT RUN**.

## Fixtures

Use fictional data only, e.g. [packages/cv-render/fixtures/alex-example.json](../../../packages/cv-render/fixtures/alex-example.json).

Imports: `renderDocx`, `renderPdf`, `cvSchema` from `@jdcv/cv-render`.

Pair with **grounded-cv-gates** before export paths and **jdcv-gate** before opening a PR.
