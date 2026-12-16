from datetime import datetime
from decimal import Decimal
from enum import Enum
from app.modules.users.models import User
from sqlalchemy import CheckConstraint, DateTime, Enum as SQLAlchemyEnum, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.core.database import Base, enum_values


class AccountType(str, Enum):
    CHECKING = "CHECKING"
    SAVINGS = "SAVINGS"


class AccountStatus(str, Enum):
    ACTIVE = "ACTIVE"
    BLOCKED = "BLOCKED"


class Account(Base):
    __tablename__ = "accounts"

    __table_args__ = (
        CheckConstraint(
            "balance >= 0",
            name="balance_non_negative",
        ),
        UniqueConstraint(
            "user_id",
            "account_type",
            name="unique_account_type_per_user",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    account_number: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False,
    )

    balance: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        default=Decimal("0.00"),
        server_default="0.00",
        nullable=False,
    )

    account_type: Mapped[AccountType] = mapped_column(
        SQLAlchemyEnum(AccountType, name="account_type", values_callable=enum_values),
        nullable=False,
    )

    status: Mapped[AccountStatus] = mapped_column(
        SQLAlchemyEnum(AccountStatus, name="account_status", values_callable=enum_values),
        default=AccountStatus.ACTIVE,
        server_default=AccountStatus.ACTIVE.value,
        nullable=False,
    )


    opened_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    user: Mapped["User"] = relationship(
        back_populates="accounts",
        foreign_keys=[user_id],
    )

