from datetime import datetime
from expense_category import ExpenseCategory


class Expense:
    def __init__(self,
                 *,
                 amount: float,
                 date: datetime = datetime.now(),
                 description: str = "No provided description.",
                 expenseCategory: ExpenseCategory = ExpenseCategory.GENERAL) -> None:

        # TODO: add some auto incrementation
        self.id = 1
        self.amount = amount
        self.date = date
        self.description = description
        self.expenseCategory = expenseCategory

    @property
    def amount(self) -> float:
        return self.__amount

    @amount.setter
    def amount(self, amount: float):
        if amount <= 0:
            raise ValueError("Expense amount is invalid.")

        self.__amount = amount

    def update(self, *, amount: float, description: str | None = None):
        self.amount = amount

        if description is not None:
            self.description = description

    def __str__(self) -> str:
        return (
            f"Expense #{self.id}\n"
            f"Amount: {self.amount}\n"
            f"Date: {self.date}\n"
            f"Description: {self.description}\n\n"
            f"Expense Category:\n{self.expenseCategory}"
        )
