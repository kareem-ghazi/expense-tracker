from datetime import datetime, date
from expense_category import ExpenseCategory


class Expense:
    def __init__(self,
                 *,
                 id: int,
                 amount: float,
                 date: datetime = datetime.now(),
                 description: str = "No provided description.",
                 expenseCategory: ExpenseCategory = ExpenseCategory.GENERAL) -> None:

        self.id = id
        self.amount = amount
        self.date = date
        self.description = description
        self.expenseCategory = expenseCategory

    @property
    def amount(self) -> float:
        return self.__amount

    @amount.setter
    def amount(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Expense amount is invalid.")

        self.__amount = amount

    def update(self, *, amount: float, description: str | None = None) -> None:
        self.amount = amount

        if description is not None:
            self.description = description

    def to_dict(self) -> dict:
        return {"id": self.id,
                "amount": self.amount,
                "date": self.date.isoformat(),
                "description": self.description,
                "expense_category": self.expenseCategory.to_dict()}
        
    @classmethod
    def from_dict(cls, data: dict) -> "Expense":
        return cls(
            id=data["id"],
            amount=data["amount"],
            date=datetime.fromisoformat(data["date"]),
            description=data["description"],
            expenseCategory=ExpenseCategory.from_dict(data["expense_category"])
        )
    
    def __str__(self) -> str:
        return (
            f"Expense #{self.id}\n"
            f"Amount: {self.amount}\n"
            f"Date: {self.date}\n"
            f"Description: {self.description}\n\n"
            f"Expense Category:\n{self.expenseCategory}"
        )
