from expense import Expense
from expense_category import ExpenseCategory
from datetime import datetime


def main() -> None:
    expense = Expense(amount=1,
                      date=datetime(2026, 12, 12),
                      description="A very expensive expense.")
    print(expense)

if __name__ == "__main__":
    main()
