# Findings: CopilotKit docs, AG2 + Angular

Open doc defects for https://docs.copilotkit.ai/angular/ag2 (Angular pages, plus the two framework-less Angular interrupt pages the HITL Overview links to), found by following each page verbatim in this harness. Numbers are stable IDs (code cites `FINDINGS.md #N`); gaps are removed findings. Statuses not yet confirmed by a probe are marked `"probed": false` in `assignment.json`.

Stack: `@copilotkit/angular` 0.6.0, `@copilotkit/runtime` 1.85.0 (`@copilotkit/core` 1.85.0), `@ag-ui/client` 1.0.4, `@angular/core` 22.1.4 (committed lockfiles) · `ag2[ag-ui,openai]` 1.4.0 (ag-ui-protocol 1.0.0), FastAPI / uvicorn, model gpt-6-luna · Node 26.7.0, npm 11, Python 3.13 (uv) · Microsoft Windows 11 Pro · docs snapshot 2026-11-30. CI installs npm `latest` CopilotKit / AG-UI each run (`VERSIONS.md`).

## Dev blockers (seen with `ng serve` and normal use of the page)

### [Shared State](https://docs.copilotkit.ai/angular/ag2/shared-state)
**#1 The agent never sees state written with `agent.setState`, and no AG2 code shows how it would.**
- **Doc:** "Agent and application both read and write the value | `injectAgentStore` and `agent.setState`", with `WorkspaceComponent.setPriority()` calling `agent.setState({ ...current, priority })`. The page shows only the Angular side; no AG2 agent code reads the state.
- **Result:** after "Mark high priority" the workspace shows `Priority: high`, but asked for the current priority the agent says it has no priority to report. AG2's `AGUIStream` copies the client state into the run's context variables, but nothing puts them into the model's prompt, and the page never shows how to do that for AG2.

### [Sub-agents](https://docs.copilotkit.ai/angular/ag2/multi-agent/subagents)
**#2 The delegation log can't be built in Angular from the page, and the agent imports modules no page shows.**
- **Doc:** the Angular snippet (`features/agent-state/agent-state-feature.component.ts`) is a class fragment calling `readDelegations(this.agentStore().state())` and `registerRenderToolCall(subAgentRendererConfig(name))`; `readDelegations`, `subAgentRendererConfig`, `SubAgentName`, `this.agentId` and `this.feature` are never defined. The "Track delegations" step is React (`components/agent-panel.tsx`, `import { useAgent } from "@copilotkit/react-core/v2"`), and so is the Code tab's frontend. Both `src/agents/subagents.py` blocks (and the Code-tab file) do `from ._loop_cap import loop_cap` and `from ._state import publish_state`; neither module is shown.
- **Error:** as pasted, `ModuleNotFoundError: No module named 'src.agents._loop_cap'`; the Angular snippet does not compile (`Cannot find name 'readDelegations'`, `npx tsc -p doc-verbatim/multi-agent-subagents/tsconfig.json` from `frontend/`).
- **Confirmed by harness:** `ADDED:` stand-ins `backend/src/agents/_loop_cap.py` / `_state.py` and a harness delegation log in `subagents-chat.component.ts` are needed before anything can show.

### [Open Generative UI](https://docs.copilotkit.ai/angular/ag2/generative-ui/open-generative-ui)
**#3 Only the frontend opt-in is shown; nothing makes the agent produce sandboxed UI.**
- **Doc:** `provideCopilotKit({ runtimeUrl: "/api/copilotkit", openGenerativeUI: { sandboxFunctions: [setDashboardFilter] } })`, and "Generated code runs in a sandboxed iframe". No runtime or AG2 agent step is shown (the Copilot Runtime guide lists Open Generative UI as a TypeScript-runtime option; this page never mentions it).
- **Result:** with the page's setup the agent answers with plain text or static HTML in its message; no sandbox iframe appears, so `setDashboardFilter` is never called.

### [Pausing the Agent for Input](https://docs.copilotkit.ai/angular/human-in-the-loop/useInterrupt) (in-content, linked from HITL Overview)
**#4 No AG2 agent that pauses is shown, so the interrupt UI never appears.**
- **Doc:** "When the backend agent pauses for input, `injectInterrupt` gives you a typed controller" and `injectInterrupt<ReviewRequest>("default")`. The page (reached from the AG2 HITL Overview) is framework-less and shows no backend; the `/angular/ag2` docs have no interrupt page.
- **Result:** the quickstart's `default` agent never interrupts; nothing appears.

### [Headless Interrupts](https://docs.copilotkit.ai/angular/human-in-the-loop/headless) (in-content, linked from HITL Overview)
**#5 The `ticketing` agent is never shown or registered, and no AG2 agent that interrupts is given.**
- **Doc:** "When the backend agent emits an AG-UI interrupt" and `injectAgentStore("ticketing")`.
- **Result:** no `ticketing` agent exists; with it mapped to the quickstart agent (`CHANGED:` in `frontend/server.ts`) the page loads but nothing interrupts.

## Minor notes

- Quickstart: "Connect the selected agent backend" is only a callout. No AG2 agent and no Angular runtime server are on the page; the agent shape is on the AG2 quickstart (`run_ag_ui.py`, `new HttpAgent({ url: "http://localhost:8000/chat" })`) and the Node listener on the standalone Angular quickstart. The Copilot Runtime guide's "For Express, NestJS, or plain Node.js HTTP variants, see the quickstart" links back to this page. The install step never adds `@ag-ui/client` (needed for `HttpAgent`).
- Headless UI: kept in its own app (`frontend-headless/`) because a mismatch between the `@ag-ui/client` that `@copilotkit/angular` pins and the one `@copilotkit/core` uses can make `this.copilotKit.core.runAgent({ agent })` fail `ng serve` with `TS2739`; not yet probed on today's packages.
- A2UI: `productCatalog`, `dynamicString`, `AcmeBadge`, `PanelComponent` are never defined (`TS2304`, kept in `doc-verbatim/a2ui/`); `basicCatalog` from the Copilot Runtime page is used on the A2UI route (`ADDED:`).
- Voice: the "Voice backend setup" link opens the generic /voice page, whose backend is a Next.js route only; `@copilotkit/voice` has no install step, and its `openai` 5 peer-requires zod 3 (ERESOLVE next to zod 4, needs `--legacy-peer-deps`). Transcription uses the package's default OpenAI transcription model, not the chat model.
- Threads Drawer, Headless Threads: the list needs a CopilotKit Intelligence runtime, which neither page mentions; `selectedThreadId` (Headless Threads) is never defined.
- Prebuilt Components: the page's `AppComponent` mounts `copilot-popup` and `copilot-sidebar` together; both launchers sit on the same spot. `agentId="support"` is used without saying it must be registered.
- Tool Call Rendering: the weather tool fetches `/api/weather`, which the page leaves to the reader.
- MCP Apps: only `provideMCPApps()` is shown; the MCP server and the runtime `mcpApps` config are the reader's own.
- MCP Apps, Open Generative UI: `runtimeUrl: "/api/copilotkit"` assumes a same-origin runtime the Angular setup doesn't have.
- Frontend Tools: no imports; `BackgroundToolArgs` and `resolveGradient` are never defined.
- Components as Tools: no imports and no host component.
- Human-in-the-loop: the page never says where `ApprovalToolsService` is provided.
- WebMCP: `searchOrders` is never defined (TS2304).
- Multimodal Attachments: `SampleSpec` and `MediaAgentMessage` are never defined or imported.
- Sub-agents: links to `/angular/ag2/shared-state/streaming`, which redirects to Shared State (no streaming page).
- In-page and "Next steps" links drop `/ag2` (e.g. `/angular/prebuilt-components`).

## Build-only
