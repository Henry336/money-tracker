from decimal import Decimal
from typing import Literal

from pydantic import AwareDatetime, BaseModel, Field


class ExpenseCreate(BaseModel):
    name: str = Field(min_length=1, max_length=29)
    amount: Decimal = Field(decimal_places=2, gt=0)
    spent_at: AwareDatetime
    payment_method: Literal["cash", "bank"] = "bank"
    notes: str | None = Field(default=None, max_length=300)


class Expense(ExpenseCreate):
    id: int
    created_at: AwareDatetime
