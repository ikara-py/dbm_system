
from app.modules.users.models import User
from app.modules.users.schemas import UserResponse


def user_to_response(user: User) -> UserResponse:
    return UserResponse.model_validate(user)
