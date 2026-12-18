# HANDOFF (money-tracker)

## What this is
- Henry's learning project: money tracker API, FastAPI + plain Postgres 18 + raw SQL via psycopg 3 (no ORM, no Supabase), plus a Telegram bot client.
- TEACHING MODE: Henry writes all code and makes the design calls. AI explains, reviews, points to docs, answers what is asked, briefly. No pre-written code unless he asks; don't hand over full designs or pile on new concepts.
- Specs live in his Google Sheet (tabs "User Stories" and "Feature Specs"): https://docs.google.com/spreadsheets/d/1rycHsVysFYKZF9y9Dc21ndBM9bJFgFMEXnkMVf2-H5c

## State (18 Dec 2026, 18:40)
- API (`src/money_tracker/`): `main.py` (POST /expenses 201, GET /expenses?month&year with Query validation, DELETE /expenses?expense_id), `db/connection.py` (Connection[DictRow] via dict_row, run_sql_file, init_db at import), `db/queries.py`, `db/sql/*.sql`, `models/expense.py` (ExpenseCreate with spec rules, Expense response model).
- Bot (`src/tracker_bot/`): `main.py` (PTB, polling), `handlers.py` (/add etc.), `parser.py` (parse_expense), `api_client.py` (httpx AsyncClient -> API), `exceptions/parsing.py`.
- `/add PGP lunch 3.60` works end to end (phone -> bot -> API -> Postgres) as of 18 Dec.
- Only one git commit so far ("Initialize project..."); everything since is uncommitted.

## Decisions Henry made
- API is client-agnostic; the bot is a separate client that only talks HTTP (must not import money_tracker). Bot parses the text, API validates.
- Single user. No categories in MVP. Earnings later in a separate table.
- Amount NUMERIC(10,2) / Decimal on the API; the bot keeps it as a string. `spent_at` timestamptz (bot sends Telegram message time, UTC ISO). `created_at` DB default now().
- One connection per request, queries take `conn`. No pool for now.
- Same repo, sibling packages (`money_tracker`, `tracker_bot`). Polling locally; webhook when deployed.
- Deploy later (wants it to work with the laptop off): managed Postgres + serverless/webhook or small always-on server; not decided.

## Open points
- Bot: confirm `money_tracker` imports are gone from `api_client.py` / `handlers.py`; `learning.py` is a leftover copy.
- DELETE uses a query param; FS-003 spec says path param. Update one of them.
- `GET /expenses/{expense_id}` is still the warm-up placeholder.
- No `.vscode/launch.json` yet. pyproject: ruff could be a dev dependency; `[project.scripts]` and `[tool.fastapi] entrypoint` look like leftovers.
- Ideas noted: Undo button after save (PTB inlinekeyboard example) to avoid typing ids; errorhandlerbot pattern for a global error handler.

## Next
- Commit this working state (check `git status`: no `.env`, no `__pycache__`).
- Then: pytest for parser (pure function) and API (separate `moneytracker_test` DB), USD->SGD TTL cache (checkpoint 4), deploy.

## Commands
- API (repo root): `uv run --env-file .env uvicorn money_tracker.main:app --reload` -> http://127.0.0.1:8000/docs
- Bot (from `src`): `uv run --env-file ../.env python -m tracker_bot.main` (both must run together; bot has no auto-reload)
- Lint: `uv run ruff check --fix`, `uv run ruff format`
- `.env` keys: DATABASE_URL (password `@` must be `%40`), TELEGRAM_BOT_TOKEN, API_BASE_URL=http://127.0.0.1:8000. If a fix to `.env` doesn't take, close all VS Code terminals (they cache old env vars).
- SQL by hand: VS Code PostgreSQL extension, or `psql -U postgres -d moneytracker`. Postgres service `postgresql-x64-18`, port 5432.
