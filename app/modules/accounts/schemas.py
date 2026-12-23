
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.modules.accounts.models import AccountType, AccountStatus


class AccountCreate(BaseModel):
    user_id: int = Field(gt=0)
    account_type: AccountType


class AccountStatusUpdate(BaseModel):
    status: AccountStatus


class AccountResponse(BaseModel):
    id: int
    account_number: str
    balance: Decimal
    account_type: AccountType
    status: AccountStatus
    opened_at: datetime
    user_id: int

    model_config = ConfigDict(from_attributes=True)


class AccountBalanceResponse(BaseModel):
    account_id: int
    balance: Decimal