class ExpenseCategory:
    name: str
    description: str

    # TODO: try to replace the general category with a static object created once at runtime only
    def __init__(self, name: str, description: str = "No provided description.") -> None:
        self.name = name
        self.description = description

    def __str__(self) -> str:
        return f"Category Name: {self.name}\nCategory Description: {self.description}"
