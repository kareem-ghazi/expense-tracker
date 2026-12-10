from datetime import datetime
from typing import Optional

# TODO: fix import path resolution
from .expense_category import ExpenseCategory


class Expense:
    id: int
    description: str
    amount: float
    date: datetime
    expenseCategory: ExpenseCategory

    # TODO: apply error checking for amount & expense category
    # TODO: turn them into kwargs strictly
    def __init__(self,
                 amount: float,
                 date: datetime = datetime.now(),
                 description: str = "No provided description.",
                 expenseCategory: ExpenseCategory = ExpenseCategory("General")) -> None:

        # TODO: add some auto incrementation
        self.id = 1
        self.amount = amount
        self.date = date
        self.description = description
        self.expenseCategory = expenseCategory

    def __str__(self) -> str:
        return (
            f"Expense #{self.id}\n"
            f"Amount: {self.amount}\n"
            f"Date: {self.date}\n"
            f"Description: {self.description}\n\n"
            f"Expense Category:\n{self.expenseCategory}"
        )
