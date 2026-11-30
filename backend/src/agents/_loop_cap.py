# ADDED: the doc's agents import `loop_cap` from `._loop_cap`, a module no page shows.
# Stand-in: an AG2 middleware factory that lets every turn through unchanged (the cap is ignored).
from ag2.middleware.base import BaseMiddleware, Middleware


def loop_cap(max_turns: int) -> Middleware:
    return Middleware(BaseMiddleware)
