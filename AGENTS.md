# Training Project Agent Guide (Codex 5.2+)

This file defines how ChatGPT Codex 5.2+ should work in this repo.

## Project Context
- Stack: FastAPI + Pydantic + pytest.
- Structure: thin `main.py`, routers in `routers/`, business logic in `services/`, settings in `core/`.
- Evidence lives under `evidence/weekXX/` and must align with the deliverables spreadsheet in
  `NOUS_Angelos_Training_6Weeks_Program_Deliverables.xlsx`.

## General Rules
- Keep `main.py` thin (only app creation + router wiring). Add new endpoints in routers.
- Put business logic in `services/` and keep routers as thin adapters.
- Use Pydantic models for request/response validation and keep response models explicit.
- Add or update pytest coverage for any new behavior; keep tests fast and deterministic.
- Run tests locally with `pytest` (Windows/PowerShell); keep CI green.
- Never commit secrets. Use `.env.example` only; do not add `.env` to git.
- Update README whenever run/test steps change.
- Keep PR hygiene: use the PR template and include Summary, How-to-test, Evidence, Notes/Risks.

## Evidence Expectations (All Weeks)
- Each week needs notes (1-2 pages), quiz answers with reasoning, and a demo walkthrough.
- Save screenshots/artifacts under `evidence/weekXX/` and link them from the week's README.
- Include PR links for the week's deliverables in the evidence folder.

## Week 1 Ship Checklist (Must Be True Before Sending to Lead)
- README includes how to run and how to test.
- CI runs `pytest` on PRs.
- `pytest` passes locally with at least 10 tests.
- Evidence folder includes notes, quiz answers, demo steps, and a pytest screenshot.
- No secrets committed; `.env.example` only.
- PR links for Week 1 are recorded in `evidence/week01/README.md`.
