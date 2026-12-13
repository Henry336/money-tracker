# HANDOFF (money-tracker)

## What this is
- Henry's learning project: money tracker API, FastAPI + plain Postgres 18 + raw SQL via psycopg 3 (no ORM, no Supabase).
- TEACHING MODE: Henry writes all code and makes the design calls. AI explains, reviews, answers what is asked, briefly. Don't hand over full designs or pile on new concepts (he pushed back hard on that on 13 Dec).
- Specs live in his Google Sheet (tabs "User Stories" and "Feature Specs"): https://docs.google.com/spreadsheets/d/1rycHsVysFYKZF9y9Dc21ndBM9bJFgFMEXnkMVf2-H5c

## State (13 Dec 2026, 12:20)
- Layout: `src/money_tracker/main.py`, `db/connection.py` (get_connection, run_sql_file, init_db, seed_db, drop_expenses), `db/queries.py` (insert_expense), `db/sql/*.sql`, `models/expense.py` (ExpenseCreate).
- `POST /expenses` wired end to end (endpoint -> insert_expense -> INSERT ... RETURNING *). Not confirmed run yet.
- `.gitignore` (with `.env`) and `.env` (DATABASE_URL) exist. No git commits yet.
- Old placeholder GET routes from the warm-up are still in main.py.

## Decisions Henry made
- API is client-agnostic; Telegram bot is the first client and parses "PGP lunch 3.60" itself, then sends structured fields.
- Single user (no users table). No categories in MVP. Earnings later in a separate table.
- Amount NUMERIC(10,2) / Decimal; `spent_at` timestamptz sent by the bot in SG time; `created_at` DB default now().
- One connection per request via `with get_connection() as conn`, queries take `conn` as a parameter. No pool for now.
- `init_db()` runs schema.sql (CREATE TABLE IF NOT EXISTS) when main.py loads; seed is manual.

## Open review points (from 13 Dec check)
- POST returns 200; spec says 201 (`status_code=201`).
- Rows come back as tuples, so JSON is an array, not an object: consider `row_factory=dict_row`.
- ExpenseCreate missing spec rules: amount > 0, payment_method limited to cash/bank, aware datetime, notes length. Bad values reach the DB and become 500s.
- `conn.execute(sql)` in run_sql_file has a Pylance LiteralString error; fix is `cast(LiteralString, sql)`.
- pyproject: ruff could be a dev dependency; `[project.scripts]` and `[tool.fastapi] entrypoint` look like leftovers.

## Next (Henry's order)
- Run it, POST one expense from /docs, check the row in the DB.
- Then DELETE /expenses/{id}, then GET /expenses with a month filter (FS-002 spec still empty), then pytest (checkpoint 3), USD->SGD TTL cache (checkpoint 4).

## Commands
- Start API: `uv run --env-file .env uvicorn money_tracker.main:app --reload` (from repo root), docs at http://127.0.0.1:8000/docs
- SQL by hand: VS Code PostgreSQL extension (connection to localhost/moneytracker), or `psql -U postgres -d moneytracker`
- Postgres service: `postgresql-x64-18`, port 5432
