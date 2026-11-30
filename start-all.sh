#!/usr/bin/env bash
# HARNESS: starts every AG2 + Angular server on its harness ports (QA-RULES §4: never 3000/8000).
#   8411 agent server (backend/agent_server.py: AG2 agents over AG-UI, ADDED: the Angular quickstart gives
#        none; doc: 8000). One AG-UI endpoint per agent (/default, /subagents/, /subagents-as-tool/chat).
#   8410 Copilot Runtime (frontend/server.ts; doc: 8200), /threads mount with CopilotKit Intelligence
#   4310 ng serve (doc: 4200)
#   4311 ng serve for frontend-headless/ (Headless UI page only: a package mismatch can break its compile,
#        FINDINGS.md minor notes, so it runs apart and the other pages still build)
# Keys: backend/.env (OPENAI_API_KEY), frontend/.env.intelligence (CPK_INTELLIGENCE_API_KEY); see .env.example.
cd "$(dirname "$0")"
mkdir -p logs

(cd backend && uv run --env-file .env python agent_server.py > ../logs/backend-8411.log 2>&1) &
echo "waiting for the agent server on :8411 ..."
for _ in $(seq 1 90); do
  curl -sf http://localhost:8411/health > /dev/null 2>&1 && break
  sleep 2
done

(cd frontend && npx tsx server.ts > ../logs/runtime-8410.log 2>&1) &
(cd frontend && npm start > ../logs/angular-4310.log 2>&1) &
(cd frontend-headless && npm start > ../logs/angular-headless-4311.log 2>&1) &  # HARNESS: isolated Headless UI app
wait
