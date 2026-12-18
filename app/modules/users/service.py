
from abc import ABC, abstractmethod

from app.modules.users.schemas import UserCreate, UserResponse, UserUpdate


class UserService(ABC):

    @abstractmethod
    def create_user(self, user_data: UserCreate) -> UserResponse:
        pass

    @abstractmethod
    def get_user(self, user_id: int) -> UserResponse:
        pass

    @abstractmethod
    def get_all_users(self, skip: int = 0, limit: int = 10) -> list[UserResponse]:
        pass

    @abstractmethod
    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        pass

    @abstractmethod
    def block_user(self, user_id: int) -> UserResponse:
        pass

    @abstractmethod
    def unblock_user(self, user_id: int) -> UserResponse:
        pass