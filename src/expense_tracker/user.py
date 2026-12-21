from datetime import date


class User:
    id: int = 1
    
    def __init__(self, *, name: str, dateOfBirth: date,
                 username: str, hashed_password: bytes) -> None:
        self.id = User.id
        self.name = name
        self.dateOfBirth = dateOfBirth
        self.username = username
        self.hashed_password = hashed_password
        
        User.id += 1

    def getAge(self) -> int:
        now = date.today()
        # Subtracts an extra year if the current month and day
        # are smaller than the birth month and day
        return now.year - self.dateOfBirth.year - ((now.month, now.day) < (self.dateOfBirth.month, self.dateOfBirth.day))

    def __str__(self) -> str:
        return (f"Name: {self.name}\n"
                f"Age: {self.getAge()}")

    # @property
    # def budget(self):
    #     return self.__budget

    # @budget.setter
    # def budget(self, budget: float | None) -> None:
    #     if budget is None:
    #         return

    #     if budget <= 0:
    #         raise ValueError("Budget value is invalid")

    #     self.__budget = budget
