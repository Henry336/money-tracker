from fastapi import FastAPI, HTTPException

from money_tracker.db.connection import get_connection, init_db
from money_tracker.db.queries import delete_expense, insert_expense
from money_tracker.models.expense import ExpenseCreate

app = FastAPI()

# initialize database
init_db()

@app.get("/")
def get_health_check():
    return {"message": "money tracker is alive"}

@app.get("/expenses/{expense_id}")
def get_expense_with_id(expense_id: int):
    return {"expense_id": expense_id}

@app.get("/expenses/")
def get_expense_of_month(month: int | None = None):
    if month:
        return {"month_id": month}

    return {"message": "month doesn't exist"}

@app.post("/expenses", status_code=201)
def create_expense(expense: ExpenseCreate):
    with get_connection() as conn:
        return insert_expense(
            conn,
            expense.name,
            expense.amount,
            expense.spent_at,
            expense.payment_method,
            expense.notes
        )

@app.delete("/expenses/{expense_id}", status_code=200)
def remove_expense(expense_id: int):
    with get_connection() as conn:
        deleted_expense = delete_expense(conn, expense_id)
        if deleted_expense is None:
            raise HTTPException(404, f"Could not find an instance matching the ID {expense_id}")
        return deleted_expense
