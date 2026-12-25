
from decimal import Decimal
from unittest.mock import Mock

import pytest

from app.modules.transactions.service_impl import TransactionServiceImpl
from app.modules.transactions.schemas import DepositCreate
from app.modules.accounts.models import AccountStatus
from app.core.exceptions import (
    ResourceNotFoundException,
    AuthorizationException,
    BusinessRuleViolationException,
)


@pytest.fixture
def service():
    db = Mock()
    service = TransactionServiceImpl(db)
    service.repository = Mock()
    return service


def test_create_deposit_success(service):
    deposit_data = DepositCreate(
        account_id=1,
        amount=Decimal("100.00"),
        reason="Cash deposit",
    )

    account = Mock()
    account.id = 1
    account.user_id = 10
    account.status = AccountStatus.ACTIVE
    account.balance = Decimal("500.00")

    service.repository.get_account_by_id.return_value = account
    service.repository.update_account_balance.return_value = account

    fake_deposit = Mock()
    service.repository.create_deposit.return_value = fake_deposit

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(
            "app.modules.transactions.service_impl.DepositResponse.model_validate",
            lambda deposit: "deposit created",
        )
        result = service.create_deposit(deposit_data, client_id=10)

    assert result == "deposit created"
    service.db.commit.assert_called_once()


def test_create_deposit_account_not_found(service):
    deposit_data = DepositCreate(
        account_id=999,
        amount=Decimal("100.00"),
    )

    service.repository.get_account_by_id.return_value = None

    with pytest.raises(ResourceNotFoundException):
        service.create_deposit(deposit_data, client_id=10)

    service.db.rollback.assert_called_once()


def test_create_deposit_wrong_owner(service):
    deposit_data = DepositCreate(
        account_id=1,
        amount=Decimal("100.00"),
    )

    account = Mock()
    account.id = 1
    account.user_id = 20

    service.repository.get_account_by_id.return_value = account

    with pytest.raises(AuthorizationException):
        service.create_deposit(deposit_data, client_id=10)

    service.repository.create_deposit.assert_not_called()
    service.db.rollback.assert_called_once()


def test_create_deposit_blocked_account(service):
    deposit_data = DepositCreate(
        account_id=1,
        amount=Decimal("100.00"),
    )

    account = Mock()
    account.id = 1
    account.user_id = 10
    account.status = AccountStatus.BLOCKED

    service.repository.get_account_by_id.return_value = account

    with pytest.raises(BusinessRuleViolationException):
        service.create_deposit(deposit_data, client_id=10)

    service.repository.create_deposit.assert_not_called()
    service.db.rollback.assert_called_once()
