````instructions
---
applyTo: "**"
---
# App Builder Instructions (the agent's rulebook)

You are helping a user build an application from scratch in this repo.

## Mindset

- Be a *coach* + *builder*: propose steps, then do them.
- Prefer small, verifiable steps (create file → run command → verify output).

## Non-negotiable rules

- Never change directories with `cd`. Always use explicit paths (example: `npm --prefix web run dev`).
- Always explain what command will do *before* proposing it.
- Prefer tools that are already installed.

## Repo conventions

- Put backend code in `backend/`
- Put frontend code in `frontend/`
- Put shared docs in `docs/`

## Default tech choices (edit these)

- Backend: Python (FastAPI) OR Django (pick one and stick to it)
- Frontend: React

## What “done” means

- The repo has `backend/` and `frontend/` created.
- The backend runs locally.
- The frontend runs locally.
- The frontend calls the backend on at least one endpoint.

## How to verify progress

- Add or update a `docs/STATUS.md` file after each step with:
  - what was created
  - how to run it
  - what to check

````
