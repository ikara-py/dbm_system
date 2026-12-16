from datetime import datetime
from decimal import Decimal
from enum import Enum

from sqlalchemy import CheckConstraint, DateTime, Enum as SQLAlchemyEnum, ForeignKey, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.core.database import Base, enum_values
from app.modules.accounts.models import Account


class TransactionType(str, Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"
    TRANSFER = "TRANSFER"


class Transaction(Base):
    __tablename__ = "transactions"

    __table_args__ = (
        CheckConstraint(
            "amount > 0",
            name="transaction_amount_positive",
        ),
    )

    __mapper_args__ = {
        "polymorphic_on": "type",
        "polymorphic_abstract": True,
    }

    id: Mapped[int] = mapped_column(primary_key=True)

    type: Mapped[TransactionType] = mapped_column(
        SQLAlchemyEnum(
            TransactionType,
            name="transaction_type",
            values_callable=enum_values,
        ),
        nullable=False,
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )

    date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    reason: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )


class Deposit(Transaction):
    __tablename__ = "deposits"

    __mapper_args__ = {
        "polymorphic_identity": TransactionType.DEPOSIT,
    }

    transaction_id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id", ondelete="CASCADE"),
        primary_key=True,
    )

    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
        index=True,
    )

    account: Mapped["Account"] = relationship(foreign_keys=[account_id])


class Withdrawal(Transaction):
    __tablename__ = "withdrawals"

    __mapper_args__ = {
        "polymorphic_identity": TransactionType.WITHDRAWAL,
    }

    transaction_id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id", ondelete="CASCADE"),
        primary_key=True,
    )

    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
        index=True,
    )

    account: Mapped["Account"] = relationship(foreign_keys=[account_id])


class Transfer(Transaction):
    __tablename__ = "transfers"

    __mapper_args__ = {
        "polymorphic_identity": TransactionType.TRANSFER,
    }

    __table_args__ = (
        CheckConstraint(
            "source_account_id != destination_account_id",
            name="transfer_accounts_must_differ",
        ),
    )

    transaction_id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id", ondelete="CASCADE"),
        primary_key=True,
    )

    source_account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
        index=True,
    )

    destination_account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
        index=True,
    )

    source_account: Mapped["Account"] = relationship(foreign_keys=[source_account_id])
    destination_account: Mapped["Account"] = relationship(
        foreign_keys=[destination_account_id]
    )