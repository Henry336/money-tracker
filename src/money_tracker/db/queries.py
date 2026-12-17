from datetime import datetime
from decimal import Decimal

from psycopg import Connection
from psycopg.rows import DictRow


# Create a new expense
def insert_expense(
    conn: Connection[DictRow],
    name: str,
    amount: Decimal,
    spent_at: datetime,
    payment_method: str = "bank",
    notes: str | None = None
):
    return conn.execute("""
        INSERT INTO expenses 
        (name, amount, spent_at, payment_method, notes)
        VALUES
        (%s, %s, %s, %s, %s)
        RETURNING *
        """,
        (name, amount, spent_at, payment_method, notes)
    ).fetchone()

# Delete an expense by ID
def delete_expense(
        conn: Connection[DictRow],
        target_id: int
): 
    return conn.execute("""
        DELETE FROM expenses
        WHERE id = %s
        RETURNING *
    """,
    (target_id,)
    ).fetchone()

# Get an expense by ID
def fetch_single_expense(
        conn: Connection[DictRow],
        target_id: int
):
    return conn.execute("""
        SELECT * FROM expenses
        WHERE id = %s
    """, 
    (target_id,)
    ).fetchone()

# Get expenses of a particular month within a particular year
def fetch_expenses_of_month_year(
        conn: Connection[DictRow],
        month: int,
        year: int
):
    return conn.execute("""
        SELECT * FROM expenses
        WHERE spent_at >= make_timestamptz(%s, %s, 1, 0, 0, 0, 'Asia/Singapore')
        AND spent_at < make_timestamptz(%s, %s, 1, 0, 0, 0, 'Asia/Singapore') + INTERVAL '1 month'
        ORDER BY spent_at
    """,
    (year, month,
     year, month)
     ).fetchall()


    