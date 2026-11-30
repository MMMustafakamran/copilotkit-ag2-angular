# AG2 + angular harness

<!-- GENERATED from registry.json by 2-shared/qa-kit/registry.py. Do not edit: change the registry entry. -->

Docs QA harness for CopilotKit + AG2 (angular): https://docs.copilotkit.ai/angular/ag2. One route per doc page, doc code verbatim, one clip per working page. The goal is to find doc defects; fixes that hide one are banned.

## Rules

`.qa/` is the vendored copy of the shared tooling and rules (written by the sync script; never edit it here). Only the core is always loaded; open the pack for the job at hand.

@.qa/rules/CORE.md

- Building or changing a page, probing, findings: [.qa/rules/packs/build.md](.qa/rules/packs/build.md)
- Recorder actions and clips: [.qa/rules/packs/clip.md](.qa/rules/packs/clip.md)
- Doc drift and versions: [.qa/rules/packs/drift.md](.qa/rules/packs/drift.md)

Every clip is watched by a person before it is uploaded. Never review, score or summarise a recorded clip, and never build anything that does.

## This harness

- Ports (never 3000 / 8000):
  - **4310**: frontend (ng serve)
  - **4311**: ng serve for frontend-headless/ (Headless UI page only)
  - **8410**: Copilot Runtime (frontend/server.ts), /threads mount
  - **8411**: agent server (backend/agent_server.py), one AG-UI endpoint per agent
- Keys: `OPENAI_API_KEY`, `CPK_INTELLIGENCE_API_KEY`. Names in `.env.example`; values in gitignored env files locally and GitHub secrets in CI. Never print or commit them.
- Angular has no server route, so the Copilot Runtime is its own Node process (`frontend/server.ts`, 8290); the browser posts to it across origins.
- Each doc page is a route in `frontend/` with a chrome-free `<route>/demo`; doc snippets that don't compile are kept verbatim in `frontend/doc-verbatim/`.
- The Headless UI page runs alone in `frontend-headless/` (4291): its verbatim code fails `ng serve` (FINDINGS.md #14).
- Env files: `backend/.env` (`OPENAI_API_KEY`), `frontend/.env.intelligence` (`CPK_INTELLIGENCE_API_KEY`, Threads pages).
- `ng serve` type-checks: TypeScript errors in a page's code are dev blockers, not build-only findings.
- Start everything: `bash start-all.sh`. Recorder: `autorecorder/` (`npm run record -- --pages=<id>`, `doctor`); `autorecorder/core/` is generated, never edited here.
- `assignment.json` is the single record per page: status, findings, and for a working page its clip.

## Working from this repo alone

The rules mention files of the pipeline workspace (`registry.json`, `2-shared/qa-kit/sync.sh`, `registry.py`, `3-output/`). Without that workspace:
- Shared tools are in `.qa/`: `python .qa/pages/deliver.py`, `node .qa/tools/drift.mjs`, `npx tsx ../.qa/tools/probe.mts` (from `autorecorder/`).
- Put downloaded CI runs and approved clips in `out/<YYYY-MM-DD>/runs/` and `out/<YYYY-MM-DD>/deliver/` (gitignored), in place of `3-output/<date>/`.
- Ports, CI settings, the rules and `autorecorder/core/` are set in the pipeline workspace: never edit them here; ask the owner.
