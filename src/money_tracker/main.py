from fastapi import FastAPI
from money_tracker.db.connection import init_db, get_connection
from money_tracker.db.queries import insert_expense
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

