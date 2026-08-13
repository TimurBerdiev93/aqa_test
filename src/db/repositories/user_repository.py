from sqlalchemy import select
from sqlalchemy.orm import Session

from src.db.models.user import User


class UserRepository:
    def __init__(
        self,
        session: Session,
    ) -> None:
        self._session = session

    def get_by_id(
        self,
        user_id: int,
    ) -> User | None:
        query = select(User).where(User.id == user_id)

        return self._session.scalar(query)
