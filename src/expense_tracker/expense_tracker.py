from collections import defaultdict

import bcrypt

from user import User
from datetime import date
from expense import Expense

class ExpenseTracker:
    def __init__(self) -> None:
        self.users: dict[int, User] = {}
        self.expenses: defaultdict[int, dict[int, Expense]] = defaultdict(dict)
        self.budgets: dict[int, float] = {}
        # BUG: make it so you can map the same usernames to multiple ids
        self.usernames_to_ids: dict[str, int] = {}
        self.current_user: User | None = None

    def login(self, *, username: str, password: str) -> None:
        retrieved_id = self.usernames_to_ids.get(username, -1)
        retrieved_user = self.users.get(retrieved_id, None)

        if retrieved_user is None:
            print('Invalid user. Please sign up for an account.')
            return

        retrieved_hash = retrieved_user.hashed_password

        if self.__verify_password(password, retrieved_hash) == False:
            print('Invalid login details.')
            return

        print("Successfully logged in!")
        self.current_user = retrieved_user

    def signup(self, *, name: str, dateOfBirth: date, username: str, plain_password: str) -> None:
        retrieved_id = self.usernames_to_ids.get(username, -1)
        retrieved_user = self.users.get(retrieved_id, None)
        
        if retrieved_user is not None:
            print('User already exists.')
            return
        
        new_user = User(name=name, dateOfBirth=dateOfBirth, username=username,
                        hashed_password=self.__hash_password(plain_password))
        
        print(f"Succesfully created user account '{new_user.username}' with id of {new_user.id}!")
        self.users[new_user.id] = new_user
        self.usernames_to_ids[new_user.username] = new_user.id
    
    def add_expense(self, *, expense: Expense) -> None:
        if not self.current_user:
            print("You are not logged in!")
            return
        
        self.expenses[self.current_user.id][expense.id] = expense
        
    def remove_expense(self, *, expense_id: int) -> None:
        if not self.current_user:
            print("You are not logged in!")
            return
        
        self.expenses[self.current_user.id].pop(expense_id)
            
    def update_expense(self, *, expense: Expense) -> None:
        if not self.current_user:
            print("You are not logged in!")
            return
        
        self.expenses[self.current_user.id][expense.id] = expense
    
    def set_budget(self, budget: float) -> None:
        if not self.current_user:
            print("You are not logged in!")
            return
    
        self.budgets[self.current_user.id] = budget
    
    def view_expenses(self, count: int = -1):
        if not self.current_user:
            print("You are not logged in!")
            return

        expenses = self.expenses[self.current_user.id]
        width = 64
        print("\n" + "=" * width)
        print("ALL EXPENSES".center(width))
        print("=" * width)

        if not expenses:
            print("No expenses recorded yet.".center(width))
        elif count != -1:
            # BUG: account for invalid count values
            for index, expense in enumerate(expenses.values(), start=1):
                print(f"{index:>3}. {expense}\n")
        else:
            print(f"{len(expenses)} expense(s)\n")
            for index, expense in enumerate(expenses.values(), start=1):
                print(f"{index:>3}. {expense}\n")

        print("=" * width)
    
    def summarize_expenses(self):
        if not self.current_user:
            print("You are not logged in!")
            return
        
        print("======== USER EXPENSES SUMMARY ========")
        print(f"Latest 5 Expenses: ")
        # BUG: remove the "ALL EXPENSES" header
        self.view_expenses(count=5)
        print(f"Tracked Expenses (All-time): {len(self.expenses[self.current_user.id])}")
        print(f"Current Set Budget: {self.budgets.get(self.current_user.id, None)}")

    def export_expenses(self):
        pass

    def __hash_password(self, plain_password: str) -> bytes:
        password_bytes = plain_password.encode('utf-8')
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed

    def __verify_password(self, plain_password: str, hashed_password: bytes) -> bool:
        password_bytes = plain_password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, hashed_password)
    
    def __str__(self) -> str:
        return (f"User Count: {len(self.users)}\n"
                f"Current User: {self.current_user}\n")