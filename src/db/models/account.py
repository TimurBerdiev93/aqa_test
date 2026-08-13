from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import DOUBLE_PRECISION
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.base import Base

if TYPE_CHECKING:
    from src.db.models.user import User


class Account(Base):
    __tablename__ = "account"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.id"),
        nullable=False
    )

    number: Mapped[str] = mapped_column(
        String[7],
        nullable=False
    )

    balance: Mapped[float] = mapped_column(
        DOUBLE_PRECISION,
        nullable=False
    )

    user: Mapped[User] = relationship(
        back_populates="accounts",
    )