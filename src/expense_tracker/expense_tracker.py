import bcrypt

from user import User
from datetime import date


class ExpenseTracker:
    def __init__(self) -> None:
        # TODO: map users by ids and expenses by users
        self.users: dict[str, User] = {}
        self.usernames_to_ids: dict[str, int] = {}
        self.current_user: User | None = None

    def login(self, *, username: str, password: str) -> None:
        retrieved_user = self.users.get(username, None)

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
        retrieved_user = self.users.get(username, None)
        
        if retrieved_user is not None:
            print('User already exists.')
            return
        
        new_user = User(name=name, dateOfBirth=dateOfBirth, username=username,
                        hashed_password=self.__hash_password(plain_password))
        
        print(f"Succesfully created user account '{username}'!")
        self.users[username] = new_user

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