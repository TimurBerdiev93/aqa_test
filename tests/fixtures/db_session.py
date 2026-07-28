from collections.abc import Generator

import pytest
from sqlalchemy.orm import Session
from src.db.engine import SessionLocal
from src.db.repositories.account_repository import AccountRepository
from src.db.repositories.credit_repository import CreditRepository
from src.db.repositories.transaction_repository import TransactionRepository
from src.db.repositories.user_repository import UserRepository


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    session = SessionLocal()

    yield session

    session.close()


@pytest.fixture
def user_repository(db_session: Session) -> UserRepository:
    return UserRepository(session=db_session)


@pytest.fixture
def account_repository(db_session: Session) -> AccountRepository:
    return AccountRepository(session=db_session)


@pytest.fixture
def credit_repository(db_session: Session) -> CreditRepository:
    return CreditRepository(session=db_session)


@pytest.fixture
def transaction_repository(db_session: Session) -> TransactionRepository:
    return TransactionRepository(session=db_session)