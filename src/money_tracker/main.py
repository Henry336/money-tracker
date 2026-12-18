from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

from money_tracker.db.connection import get_connection, init_db
from money_tracker.db.queries import (
    delete_expense,
    fetch_expenses_of_month_year,
    fetch_single_expense,
    insert_expense,
)
from money_tracker.models.expense import Expense, ExpenseCreate

app = FastAPI()

# initialize database
init_db()


@app.get("/")
def get_health_check():
    return {"message": "money tracker is alive"}


@app.get("/expenses", status_code=200, response_model=Expense)
def get_expense_with_id(expense_id: Annotated[int, Query(ge=1)]):
    with get_connection() as conn:
        expense = fetch_single_expense(conn, expense_id)
        if expense is None:
            raise HTTPException(
                404, f"Could not find any expense matching the ID {expense_id}"
            )
        return expense


@app.get("/expenses", status_code=200, response_model=list[Expense])
def get_expenses_of_month_year(
    month: Annotated[int, Query(ge=1, le=12)],  # month >= 1 and <= 12
    year: Annotated[int, Query(ge=2000, le=2100)],  # year >= 2000 and <= 2100
    # Annotated is used above because FastAPI prefers it
):
    with get_connection() as conn:
        # refer to #1 in NOTES.md for learning points!
        return fetch_expenses_of_month_year(conn, month, year)


@app.post("/expenses", status_code=201, response_model=Expense)
def create_expense(expense: ExpenseCreate):
    with get_connection() as conn:
        return insert_expense(
            conn,
            expense.name,
            expense.amount,
            expense.spent_at,
            expense.payment_method,
            expense.notes,
        )


@app.delete("/expenses", status_code=200, response_model=Expense)
def remove_expense(expense_id: int):
    with get_connection() as conn:
        deleted_expense = delete_expense(conn, expense_id)
        if deleted_expense is None:
            raise HTTPException(
                404, f"Could not find any expense matching the ID: {expense_id}"
            )
        return deleted_expense
