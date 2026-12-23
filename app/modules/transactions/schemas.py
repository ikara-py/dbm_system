from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class DepositCreate(BaseModel):
    account_id: int = Field(gt=0)
    amount: Decimal = Field(gt=0, max_digits=15, decimal_places=2)
    reason: str | None = None


class DepositResponse(BaseModel):
    transaction_id: int
    account_id: int
    amount: Decimal
    date: datetime
    reason: str | None

    model_config = ConfigDict(from_attributes=True)