import psycopg
from decimal import Decimal
from datetime import datetime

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


    