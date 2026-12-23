from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.accounts.models import Account
from app.modules.transactions.models import Deposit


class TransactionRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_account_by_id(self, account_id: int) -> Account | None:
        query = select(Account).where(Account.id == account_id)
        return self.db.scalar(query)

    def create_deposit(self, deposit: Deposit) -> Deposit:
        self.db.add(deposit)
        self.db.flush()
        return deposit

    def update_account_balance(
        self,
        account: Account,
        amount: Decimal,
    ) -> Account:
        account.balance += amount
        self.db.flush()
        return account