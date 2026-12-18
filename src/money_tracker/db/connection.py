import os
from pathlib import Path
from typing import LiteralString, cast

from psycopg import Connection
from psycopg.rows import DictRow, dict_row

SQL_DIR = Path(__file__).parent  # gives the 'db' folder (parent)
schema_filename = "schema.sql"
seed_filename = "seed.sql"
drop_filename = "drop.sql"


def get_connection() -> Connection[DictRow]:
    return Connection[DictRow].connect(os.environ["DATABASE_URL"], row_factory=dict_row)


def run_sql_file(filename: str) -> None:
    sql = (SQL_DIR / "sql" / filename).read_text(encoding="utf-8")
    with get_connection() as conn:
        conn.execute(
            cast(LiteralString, sql)
        )  # this is us telling the connection that this string is safe to execute since it has no user input
        # this way, it commits on success, and rolls back on error, by default
        # also executes the whole sql file obtained in one go
        # "OK" if no need for parameters (like seeding files and schema files -> don't need params)


def init_db() -> None:
    run_sql_file(schema_filename)
    print("Database initialized successfully!")


def seed_db() -> None:
    run_sql_file(seed_filename)
    print("Database seeded successfully!")


def drop_expenses() -> None:
    run_sql_file(drop_filename)
    print("Table 'expenses' dropped successfully!")
