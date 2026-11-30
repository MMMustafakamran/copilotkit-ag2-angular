# ADDED: the Sub-agents page's src/agents/subagents.py imports `publish_state` from `._state`; no page
# shows it. Stand-in: sends the run's variables as a STATE_SNAPSHOT, the way the Shared State page's
# "Send intermediate snapshots from long tools" block does.
from ag_ui.core import StateSnapshotEvent

from ag2 import Context
from ag2.ag_ui import AGUIEvent


async def publish_state(context: Context) -> None:
    await context.send(AGUIEvent(StateSnapshotEvent(snapshot=dict(context.variables))))
