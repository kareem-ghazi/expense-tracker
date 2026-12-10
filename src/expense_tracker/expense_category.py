class ExpenseCategory:
    GENERAL: "ExpenseCategory"

    def __init__(self, name: str, description: str = "No provided description.") -> None:
        self.name = name
        self.description = description

    def __str__(self) -> str:
        return f"Category Name: {self.name}\nCategory Description: {self.description}"


ExpenseCategory.GENERAL = ExpenseCategory("General")
