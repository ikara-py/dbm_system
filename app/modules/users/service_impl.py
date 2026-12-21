from sqlalchemy.orm import Session
from app.modules.users.models import User, UserStatus
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UserCreate, UserResponse, UserUpdate
from app.modules.users.mapper import user_to_response
from app.modules.users.service import UserService
from app.core.exceptions import ResourceNotFoundException, DuplicateResourceException
from app.core.security import hash_password

class UserServiceImpl(UserService):

    def __init__(self, db: Session):
        self.db = db
        self.repository = UserRepository(db)

    def create_user(self, user_data: UserCreate) -> UserResponse:
        try:
            existing_user = self.repository.get_by_email(user_data.email)

            if existing_user:
                raise DuplicateResourceException("Email already exists")

            role = self.repository.get_role_by_id(user_data.role_id)

            if not role:
                raise ResourceNotFoundException("Role does not exist")

            user_data_dict = user_data.model_dump(exclude={"password"})

            user_data_dict["password_hash"] = hash_password(user_data.password)

            user = User(**user_data_dict)

            user = self.repository.create(user)

            self.db.commit()

            return user_to_response(user)

        except Exception:
            self.db.rollback()
            raise
        
    def get_user(self, user_id: int) -> UserResponse:
        user = self.repository.get_by_id(user_id)

        if not user:
            raise ResourceNotFoundException("User not found")

        return user_to_response(user)

    def get_all_users(self, skip: int = 0, limit: int = 10) -> list[UserResponse]:
        users = self.repository.get_all(skip=skip, limit=limit)
        return [user_to_response(user) for user in users]

    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        try:
            user = self.repository.get_by_id(user_id)

            if not user:
                raise ResourceNotFoundException("User not found")

            update_data = user_data.model_dump(exclude_unset=True)

            if "email" in update_data:
                existing_user = self.repository.get_by_email(update_data["email"])

                if existing_user and existing_user.id != user_id:
                    raise DuplicateResourceException("Email already exists")

            for field, value in update_data.items():
                setattr(user, field, value)

            user = self.repository.update(user)
            self.db.commit()

            return user_to_response(user)

        except Exception:
            self.db.rollback()
            raise

    def block_user(self, user_id: int) -> UserResponse:
        try:
            user = self.repository.get_by_id(user_id)

            if not user:
                raise ResourceNotFoundException("User not found")

            if user.status == UserStatus.BLOCKED:
                raise DuplicateResourceException("User is already blocked")

            user = self.repository.block(user)
            self.db.commit()

            return user_to_response(user)

        except Exception:
            self.db.rollback()
            raise


    def unblock_user(self, user_id: int) -> UserResponse:
        try:
            user = self.repository.get_by_id(user_id)

            if not user:
                raise ResourceNotFoundException("User not found")

            if user.status == UserStatus.ACTIVE:
                raise DuplicateResourceException("User is already active")

            user = self.repository.unblock(user)
            self.db.commit()

            return user_to_response(user)

        except Exception:
            self.db.rollback()
            raise