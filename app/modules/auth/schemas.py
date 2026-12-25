from pydantic import BaseModel, EmailStr, Field, ConfigDict
from decimal import Decimal
from app.modules.users.models import UserStatus, RoleName
from app.modules.accounts.models import AccountType, AccountStatus


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=72)


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshRequest(BaseModel):
    refresh_token: str


class AccessTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class MyAccountResponse(BaseModel):
    id: int
    account_number: str
    account_type: AccountType
    balance: Decimal
    status: AccountStatus

    model_config = ConfigDict(from_attributes=True)


class MeResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    status: UserStatus
    role: RoleName
    accounts: list[MyAccountResponse]