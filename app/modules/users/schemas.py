from pydantic import BaseModel, ConfigDict, Field, EmailStr
from app.modules.users.models import UserStatus


class UserCreate(BaseModel):
    first_name: str = Field(min_length=2, max_length=100)
    last_name: str = Field(min_length=2, max_length=100)
    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=8, max_length=72)
    role_id: int = Field(gt=0)


class UserUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=2, max_length=100)
    last_name: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = Field(default=None, max_length=255)


class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    status: UserStatus
    role_id: int

    model_config = ConfigDict(from_attributes=True)