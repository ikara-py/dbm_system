
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.accounts.models import Account


class AccountRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, account: Account) -> Account:
        self.db.add(account)
        self.db.flush()
        self.db.refresh(account)
        return account

    def get_by_id(self, account_id: int) -> Account | None:
        return self.db.get(Account, account_id)

    def get_all(self, skip: int = 0, limit: int = 10) -> list[Account]:
        statement = (
            select(Account)
            .order_by(Account.id)
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.scalars(statement).all())

    def get_by_user_id(self, user_id: int) -> list[Account]:
        statement = (
            select(Account)
            .where(Account.user_id == user_id)
            .order_by(Account.id)
        )
        return list(self.db.scalars(statement).all())

    def update(self, account: Account) -> Account:
        self.db.flush()
        self.db.refresh(account)
        return account

