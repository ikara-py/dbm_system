
from abc import ABC, abstractmethod

from app.modules.accounts.schemas import AccountCreate, AccountResponse, AccountStatusUpdate, AccountBalanceResponse


class AccountService(ABC):

    @abstractmethod
    def create_account(self, account_data: AccountCreate) -> AccountResponse:
        pass

    @abstractmethod
    def get_account(self, account_id: int) -> AccountResponse:
        pass

    @abstractmethod
    def get_all_accounts(
        self, skip: int = 0, limit: int = 10
    ) -> list[AccountResponse]:
        pass

    @abstractmethod
    def get_user_accounts(self, user_id: int) -> list[AccountResponse]:
        pass

    @abstractmethod
    def update_account_status(
        self,
        account_id: int,
        status_data: AccountStatusUpdate,
    ) -> AccountResponse:
        pass

    @abstractmethod
    def get_account_balance(
        self, account_id: int, client_id: int
    ) -> AccountBalanceResponse:
        pass
