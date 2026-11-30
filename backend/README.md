# Backend: AG2 agents over AG-UI

The agent server of the harness: `agent_server.py` (FastAPI, port 8411; the doc uses 8000) serves one
AG-UI endpoint per agent, each an AG2 `Agent` wrapped in `AGUIStream`.

| File | What |
|---|---|
| `agent_server.py` | `POST /default`: the agent for the quickstart and every guide page that shows only frontend code (`ADDED:`, the Angular pages give no AG2 agent; built like the AG2 quickstart's `run_ag_ui.py`). Mounts the Sub-agents agents. `GET /health` for `start-all.sh` and CI. |
| `src/agents/subagents.py` | The Sub-agents page's Code-tab agent, verbatim, mounted at `/subagents/`. `_loop_cap.py` and `_state.py` are `ADDED:` stand-ins for the two modules it imports that no page shows. |
| `subagents_as_tool/agent.py` | The Sub-agents page's step 1 `agent.py` (`Agent.as_tool()`), verbatim, at `/subagents-as-tool/chat`. |

## Run

```bash
cp .env.example .env      # set OPENAI_API_KEY
uv sync
uv run --env-file .env python agent_server.py
```

`bash ../start-all.sh` starts it together with the runtime and the Angular apps.
