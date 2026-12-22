class ExpenseCategory:
    GENERAL: "ExpenseCategory"

    def __init__(self, name: str, description: str = "No provided description.") -> None:
        self.name = name
        self.description = description

    def __str__(self) -> str:
        return f"Category Name: {self.name}\nCategory Description: {self.description}"

    def to_dict(self) -> dict:
        return {"name": self.name,
                "description": self.description}

    @classmethod
    def from_dict(cls, data: dict) -> "ExpenseCategory":
        return cls(
            name=data["name"],
            description=data["description"]
        )


ExpenseCategory.GENERAL = ExpenseCategory("General")
