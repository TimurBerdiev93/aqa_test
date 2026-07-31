from sqlalchemy import select
from sqlalchemy.orm import Session

from src.db.models.account import Account


class AccountRepository:
    def __init__(
        self,
        session: Session,
    ) -> None:
        self._session = session

    def get_by_id(
        self,
        account_id: int,
    ) -> Account | None:
        query = select(Account).where(Account.id == account_id)

        return self._session.scalar(query)
