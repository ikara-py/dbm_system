from abc import ABC, abstractmethod

from app.modules.transactions.schemas import DepositCreate, DepositResponse


class TransactionService(ABC):

    @abstractmethod
    def create_deposit(self, deposit_data: DepositCreate, client_id:int) -> DepositResponse:
        pass
        