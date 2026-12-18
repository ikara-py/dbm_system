
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.modules.users.models import Role, User, UserStatus


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return user

    def update(self, user: User) -> User:
        self.db.flush()
        self.db.refresh(user)
        return user
    
    def get_by_id(self, user_id: int) -> User | None:
        statement = select(User).where(User.id == user_id)
        return self.db.scalar(statement)

    def get_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        return self.db.scalar(statement)

    def get_all(self, skip: int = 0, limit: int = 10) -> list[User]:
        statement = select(User).order_by(User.id).offset(skip).limit(limit)
        return list(self.db.scalars(statement).all())

    def get_role_by_id(self, role_id: int) -> Role | None:
        return self.db.get(Role, role_id)

    def block(self, user: User) -> User:
        user.status = UserStatus.BLOCKED
        self.db.flush()
        return user


    def unblock(self, user: User) -> User:
        user.status = UserStatus.ACTIVE
        self.db.flush()
        return user
