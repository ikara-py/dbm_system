from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DateTime, Enum as SQLAlchemyEnum, ForeignKey, Index, String, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.core.database import Base, enum_values

if TYPE_CHECKING:
    from app.modules.accounts.models import Account


class RoleName(str, Enum):
    CLIENT = "CLIENT"
    MANAGER = "MANAGER"
    ADMIN = "ADMIN"


class UserStatus(str, Enum):
    ACTIVE = "ACTIVE"
    BLOCKED = "BLOCKED"


class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[RoleName] = mapped_column(
        SQLAlchemyEnum(RoleName, name="role_name", values_callable=enum_values),
        unique=True,
        nullable=False,
    )

    users: Mapped[list["User"]] = relationship(
        back_populates="role",
    )


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    status: Mapped[UserStatus] = mapped_column(
        SQLAlchemyEnum(UserStatus, name="user_status", values_callable=enum_values),
        default=UserStatus.ACTIVE,
        server_default=UserStatus.ACTIVE.value,
        nullable=False,
    )

    password_hash:Mapped[str | None]= mapped_column(
        String(255), 
        nullable=True
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id"),
        nullable=False,
        index=True,
    )

    role: Mapped["Role"] = relationship(
        back_populates="users",
    )

    client_assignments: Mapped[list["Assignment"]] = relationship(
        back_populates="client",
        foreign_keys="Assignment.client_id",
    )

    managed_assignments: Mapped[list["Assignment"]] = relationship(
        back_populates="manager",
        foreign_keys="Assignment.manager_id",
    )

    accounts: Mapped[list["Account"]] = relationship(
        back_populates="user",
        foreign_keys="Account.user_id",
    )


class Assignment(Base):
    __tablename__ = "assignments"

    __table_args__ = (
        CheckConstraint(
            "client_id != manager_id",
            name="assignment_client_and_manager_must_differ",
        ),
        CheckConstraint(
            "ended_at IS NULL OR ended_at >= assigned_at",
            name="assignment_ended_after_assigned",
        ),
        Index(
            "unique_current_assignment_per_client",
            "client_id",
            unique=True,
            postgresql_where=text("ended_at IS NULL"),
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    client_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    manager_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    assigned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    client: Mapped["User"] = relationship(
        back_populates="client_assignments",
        foreign_keys=[client_id],
    )

    manager: Mapped["User"] = relationship(
        back_populates="managed_assignments",
        foreign_keys=[manager_id],
    )
