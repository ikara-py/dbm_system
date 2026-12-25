
from unittest.mock import Mock, patch

import pytest

from app.modules.users.service_impl import UserServiceImpl
from app.modules.users.schemas import UserCreate
from app.core.exceptions import (
    DuplicateResourceException,
    ResourceNotFoundException,
)
from app.modules.accounts.models import Account
from app.modules.transactions.models import Transaction, Deposit, Withdrawal, Transfer
from app.modules.audit.models import AuditLog

@pytest.fixture
def service():
    db = Mock()
    service = UserServiceImpl(db)
    service.repository = Mock()
    return service


def test_create_user_success(service):
    user_data = UserCreate(
        first_name="notali",
        last_name="notkara",
        email="notali@example.com",
        role_id=1,
        password="Password123!",
    )

    service.repository.get_by_email.return_value = None
    service.repository.get_role_by_id.return_value = Mock()

    fake_user = Mock()
    service.repository.create.return_value = fake_user

    with patch(
        "app.modules.users.service_impl.user_to_response",
        return_value="created user",
    ), patch(
        "app.modules.users.service_impl.hash_password",
        return_value="hashed_password",
    ):
        result = service.create_user(user_data)

    assert result == "created user"
    service.repository.create.assert_called_once()
    service.db.commit.assert_called_once()


def test_create_user_duplicate_email(service):
    user_data = UserCreate(
        first_name="notali",
        last_name="notkara",
        email="notali@example.com",
        role_id=1,
        password="Password123!",
    )

    service.repository.get_by_email.return_value = Mock()

    with pytest.raises(DuplicateResourceException):
        service.create_user(user_data)

    service.repository.create.assert_not_called()
    service.db.rollback.assert_called_once()


def test_create_user_invalid_role(service):
    user_data = UserCreate(
        first_name="notali",
        last_name="notkara",
        email="notali@example.com",
        role_id=999,
        password="Password123!",
    )

    service.repository.get_by_email.return_value = None
    service.repository.get_role_by_id.return_value = None

    with pytest.raises(ResourceNotFoundException):
        service.create_user(user_data)

    service.repository.create.assert_not_called()
    service.db.rollback.assert_called_once()
