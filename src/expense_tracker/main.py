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
                  username="kareemgh", plain_password="123456")
    et.login(username="kareemgh", password="123456")
    # print(user)


if __name__ == "__main__":
    main()
