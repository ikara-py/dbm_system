
import secrets
from decimal import Decimal

from sqlalchemy.orm import Session

from app.core.exceptions import ResourceNotFoundException, DuplicateResourceException, BusinessRuleViolationException, AuthorizationException
from app.modules.accounts.models import Account, AccountStatus
from app.modules.accounts.repository import AccountRepository
from app.modules.accounts.schemas import AccountCreate, AccountResponse, AccountStatusUpdate, AccountBalanceResponse
from app.modules.accounts.service import AccountService
from app.modules.users.models import User, RoleName, UserStatus


class AccountServiceImpl(AccountService):

    def __init__(self, db: Session):
        self.db = db
        self.repository = AccountRepository(db)

    def generate_account_number(self) -> str:
        return f"FB{secrets.randbelow(10**12):012d}"

    def create_account(self, account_data: AccountCreate) -> AccountResponse:
        try:
            user = self.db.get(User, account_data.user_id)

            if not user:
                raise ResourceNotFoundException("Client not found")

            if user.role.name != RoleName.CLIENT:
                raise BusinessRuleViolationException(
                    "Accounts can only be created for clients"
                )

            if user.status != UserStatus.ACTIVE:
                raise BusinessRuleViolationException("Client is blocked")

            existing_account = self.db.query(Account).filter(
                Account.user_id == account_data.user_id,
                Account.account_type == account_data.account_type,
            ).first()

            if existing_account:
                raise DuplicateResourceException(
                    "Client already has an account of this type"
                )

            account = Account(
                user_id=account_data.user_id,
                account_type=account_data.account_type,
                account_number=self.generate_account_number(),
                balance=Decimal("0.00"),
            )

            account = self.repository.create(account)
            self.db.commit()

            return AccountResponse.model_validate(account)

        except Exception:
            self.db.rollback()
            raise

    def get_account(self, account_id: int) -> AccountResponse:
        account = self.repository.get_by_id(account_id)

        if not account:
            raise ResourceNotFoundException("Account not found")

        return AccountResponse.model_validate(account)

    def get_all_accounts(
        self,
        skip: int = 0,
        limit: int = 10,
    ) -> list[AccountResponse]:
        accounts = self.repository.get_all(skip, limit)

        return [
            AccountResponse.model_validate(account)
            for account in accounts
        ]

    def get_user_accounts(self, user_id: int) -> list[AccountResponse]:
        user = self.db.get(User, user_id)

        if not user:
            raise ResourceNotFoundException("Client not found")

        if user.role.name != RoleName.CLIENT:
            raise BusinessRuleViolationException("User is not a client")

        accounts = self.repository.get_by_user_id(user_id)

        return [
            AccountResponse.model_validate(account)
            for account in accounts
        ]

    def update_account_status(
        self,
        account_id: int,
        status_data: AccountStatusUpdate,
    ) -> AccountResponse:
        try:
            account = self.repository.get_by_id(account_id)

            if not account:
                raise ResourceNotFoundException("Account not found")

            if account.status == status_data.status:
                raise DuplicateResourceException(
                    f"Account is already {status_data.status.value.lower()}"
                )

            account.status = status_data.status
            account = self.repository.update(account)

            self.db.commit()

            return AccountResponse.model_validate(account)

        except Exception:
            self.db.rollback()
            raise

    def get_account_balance(
        self,
        account_id: int,
        client_id: int,
    ) -> AccountBalanceResponse:
        account = self.repository.get_by_id(account_id)

        if not account:
            raise ResourceNotFoundException("Account not found")

        if account.user_id != client_id:
            raise AuthorizationException(
                "You can only check the balance of your own accounts"
            )

        return AccountBalanceResponse(
            account_id=account.id,
            balance=account.balance,
        )
