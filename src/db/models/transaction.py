from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import DOUBLE_PRECISION
from sqlalchemy.orm import Mapped, mapped_column

from src.db.base import Base


class Transaction(Base):
    __tablename__ = "transaction"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    to_account_id: Mapped[int | None] = mapped_column(
        ForeignKey("account.id"),
        nullable=True
    )

    from_account_id: Mapped[int | None] = mapped_column(
        ForeignKey("account.id"),
        nullable=True
    )

    credit_id: Mapped[int | None] = mapped_column(
        ForeignKey("credit.id"),
        nullable=True
    )

    amount: Mapped[float] = mapped_column(
        DOUBLE_PRECISION,
        nullable=False
    )

    transaction_type: Mapped[str] = mapped_column(
        String[20],
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )