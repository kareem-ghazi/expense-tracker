from expense import Expense
from expense_category import ExpenseCategory
from expense_tracker import ExpenseTracker
from user import User
from datetime import date, datetime


def main() -> None:
    # expense = Expense(amount=1,
    #                   date=datetime(2026, 12, 12),
    #                   description="A very expensive expense.")
    # print(expense)

    et = ExpenseTracker()
    et.signup(name="Kareem", dateOfBirth=datetime(2005, 3, 13),
              username="kareemgh", plain_password="123456")
    et.signup(name="Kareem", dateOfBirth=datetime(2005, 3, 13),
              username="kareemgh1", plain_password="123456")
    et.signup(name="Kareem", dateOfBirth=datetime(2005, 3, 13),
              username="kareemgh2", plain_password="123456")
    et.login(username="kareemgh", password="123456")

    et.add_expense(expense=Expense(id=1, amount=10))
    et.add_expense(expense=Expense(id=5, amount=20))
    et.add_expense(expense=Expense(id=3, amount=30))
    et.add_expense(expense=Expense(id=2, amount=40))
    et.add_expense(expense=Expense(id=6, amount=10))
    et.add_expense(expense=Expense(id=7, amount=20))
    et.add_expense(expense=Expense(id=8, amount=30))
    et.add_expense(expense=Expense(id=9, amount=40))

    et.summarize_expenses()
    et.export_data()
    et.import_data()
    
    et.login(username="kareemgh", password="123456")
    et.summarize_expenses()
    # print(user)


if __name__ == "__main__":
    main()
