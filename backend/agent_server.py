# ADDED: the agent server of this harness. The Angular quickstart (docs.copilotkit.ai/angular/ag2,
# "Connect the selected agent backend") shows no AG2 agent and no server: its callout sends the reader to
# the Copilot Runtime guide, which shows none either (FINDINGS.md minor notes). The AG2 agent shape below
# is the AG2 quickstart's run_ag_ui.py ("Connect your own AG2 agent", docs.copilotkit.ai/ag2/quickstart):
# an `Agent` wrapped in `AGUIStream`, dispatched from a FastAPI POST route. One route per agent:
#   POST /default                 quickstart + every guide page that shows only frontend code
#   /subagents/                   Sub-agents page, Code tab src/agents/subagents.py (its own ASGI app)
#   POST /subagents-as-tool/chat  Sub-agents page, step 1 agent.py (`Agent.as_tool()`)
# Port 8411 (doc: 8000). Each page module is loaded on its own, so one that fails to import (its
# traceback goes to the log) cannot take the other agents down.
import importlib
import os
import traceback

from fastapi import FastAPI, Header
from fastapi.responses import StreamingResponse

from ag2 import Agent
from ag2.ag_ui import AGUIStream, RunAgentInput
from ag2.config import OpenAIResponsesConfig

# ADDED: the Angular quickstart gives no agent. Built like the AG2 quickstart's run_ag_ui.py (same model),
# with a neutral prompt in place of its billing one, so each page's own frontend tools and components
# are the only thing that shapes the answer.
agent = Agent(
    name="assistant",
    prompt="You are a helpful assistant. Use the tools the app gives you when they fit the request.",
    config=OpenAIResponsesConfig(model="gpt-6-luna"),
)

stream = AGUIStream(agent)
app = FastAPI()


@app.post("/default")  # CHANGED: run_ag_ui.py's `/chat` route, at the runtime key's name
async def run_agent(
    message: RunAgentInput,
    accept: str | None = Header(None),
) -> StreamingResponse:
    return StreamingResponse(
        stream.dispatch(message, accept=accept),
        media_type=accept or "text/event-stream",
    )


def _load(module: str, attr: str):  # CHANGED: isolated loading of each page module
    try:
        obj = getattr(importlib.import_module(module), attr)
        print(f"loaded {module}.{attr}", flush=True)
        return obj
    except Exception:
        print(f"FAILED {module}.{attr}", flush=True)
        traceback.print_exc()
        return None


subagents_app = _load("src.agents.subagents", "subagents_app")
if subagents_app is not None:
    app.mount("/subagents", subagents_app)  # CHANGED: the page never says how to serve it

as_tool_app = _load("subagents_as_tool.agent", "app")
if as_tool_app is not None:
    app.mount("/subagents-as-tool", as_tool_app)  # CHANGED: its own `/chat` route -> /subagents-as-tool/chat


@app.get("/health")  # CHANGED: readiness check for start-all.sh / CI
async def health() -> dict[str, str]:
    return {"status": "ok"}


if __name__ == "__main__":  # CHANGED: port 8411 (doc: 8000)
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8411")))
