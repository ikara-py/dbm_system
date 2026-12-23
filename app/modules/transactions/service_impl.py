from sqlalchemy.orm import Session

from app.modules.transactions.service import TransactionService
from app.modules.transactions.repository import TransactionRepository
from app.modules.transactions.models import Deposit
from app.modules.transactions.schemas import DepositCreate, DepositResponse
from app.modules.accounts.models import AccountStatus
from app.core.exceptions import ResourceNotFoundException, BusinessRuleViolationException, AuthorizationException


class TransactionServiceImpl(TransactionService):

    def __init__(self, db: Session):
        self.db = db
        self.repository = TransactionRepository(db)

    def create_deposit(self, deposit_data: DepositCreate, client_id: int) -> DepositResponse:
        try:
            account = self.repository.get_account_by_id(deposit_data.account_id)

            if not account:
                raise ResourceNotFoundException("Account not found")

            if account.user_id != client_id:
                raise AuthorizationException(
                    "You can only deposit into your own accounts"
                )
    
            if account.status != AccountStatus.ACTIVE:
                raise BusinessRuleViolationException("Account is not active")

            self.repository.update_account_balance(
                account,
                deposit_data.amount,)

            deposit = Deposit(
                account_id=account.id,
                amount=deposit_data.amount,
                reason=deposit_data.reason,)

            self.repository.create_deposit(deposit)

            self.db.commit()
            self.db.refresh(deposit)

            return DepositResponse.model_validate(deposit)

        except Exception:
            self.db.rollback()
            raise
