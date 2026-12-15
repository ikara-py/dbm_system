
from datetime import datetime
from decimal import Decimal
from enum import Enum
from sqlalchemy import DateTime, Enum as SQLAlchemyEnum, Numeric, String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from app.core.database import Base


class TransactionType(str, Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"
    TRANSFER = "TRANSFER"


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True)

    type: Mapped[TransactionType] = mapped_column(
        SQLAlchemyEnum(TransactionType, name="transaction_type"),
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


class Deposit(Base):
    __tablename__ = "deposits"

    transaction_id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True,
    )

    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
    )


class Withdrawal(Base):
    __tablename__ = "withdrawals"

    transaction_id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True,
    )

    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
    )


class Transfer(Base):
    __tablename__ = "transfers"

    transaction_id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True,
    )

    source_account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
    )

    destination_account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
    )