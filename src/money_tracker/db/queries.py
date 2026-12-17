from datetime import datetime
from decimal import Decimal

import psycopg


# Create a new expense
def insert_expense(
    conn: psycopg.Connection,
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
        conn: psycopg.Connection,
        target_id: int
): 
    return conn.execute("""
        DELETE FROM expenses
        WHERE id = %s
        RETURNING *
    """,
    (target_id,)
    ).fetchone()


    