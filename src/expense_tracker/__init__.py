from .expense import Expense
from .expense_category import ExpenseCategory
from datetime import datetime


def main() -> None:
    expense = Expense(15.5, datetime(2026, 12, 12),
                      "A very expensive expense.")
    print(expense)
