from sqlalchemy import select
from sqlalchemy.orm import Session

from src.db.models.credit import Credit


class CreditRepository:
    def __init__(
        self,
        session: Session,
    ) -> None:
        self._session = session

    def get_by_id(
        self,
        credit_id: int,
    ) -> Credit | None:
        query = select(Credit).where(Credit.id == credit_id)

        return self._session.scalar(query)
