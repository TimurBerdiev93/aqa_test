from __future__ import annotations

from datetime import datetime
from sqlalchemy import ForeignKey, Integer, DateTime
from sqlalchemy.dialects.postgresql import DOUBLE_PRECISION
from sqlalchemy.orm import Mapped, mapped_column

from src.db.base import Base


class Credit(Base):
    __tablename__ = "credit"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    account_id: Mapped[int] = mapped_column(
        ForeignKey("account.id"),
        nullable=False
    )

    amount: Mapped[float] = mapped_column(
        DOUBLE_PRECISION,
        nullable=False
    )

    term_months: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    balance: Mapped[float] = mapped_column(
        DOUBLE_PRECISION,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )