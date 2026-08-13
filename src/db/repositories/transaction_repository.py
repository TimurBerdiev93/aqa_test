from sqlalchemy import select
from sqlalchemy.orm import Session

from src.db.models.transaction import Transaction


class TransactionRepository:
    def __init__(
        self,
        session: Session,
    ) -> None:
        self._session = session

    def get_deposit(
        self,
        account_id: int,
        amount: float,
    ) -> Transaction | None:
        query = (
            select(Transaction)
            .where(
                Transaction.to_account_id == account_id,
                Transaction.from_account_id.is_(None),
                Transaction.credit_id.is_(None),
                Transaction.amount == amount,
                Transaction.transaction_type == "deposit",
            )
            .order_by(Transaction.id.desc())
            .limit(1)
        )

        return self._session.scalar(query)

    def get_repay(
        self,
        account_id: int,
        credit_id: int,
        amount: float,
    ) -> Transaction | None:
        query = (
            select(Transaction)
            .where(
                Transaction.credit_id == credit_id,
                Transaction.from_account_id == account_id,
                Transaction.to_account_id.is_(None),
                Transaction.amount == amount,
                Transaction.transaction_type == "credit_repayment",
            )
            .order_by(Transaction.id.desc())
            .limit(1)
        )

        return self._session.scalar(query)

    def get_transfer(
        self,
        from_account_id: int,
        to_account_id: int,
        amount: float,
    ) -> Transaction | None:
        query = (
            select(Transaction)
            .where(
                Transaction.from_account_id == from_account_id,
                Transaction.to_account_id == to_account_id,
                Transaction.credit_id.is_(None),
                Transaction.amount == amount,
                Transaction.transaction_type == "transfer",
            )
            .order_by(Transaction.id.desc())
            .limit(1)
        )

        return self._session.scalar(query)

    def get_credit_issuance(
        self,
        account_id: int,
        amount: float,
    ) -> Transaction | None:
        query = (
            select(Transaction)
            .where(
                Transaction.from_account_id.is_(None),
                Transaction.to_account_id == account_id,
                Transaction.credit_id.is_(None),
                Transaction.amount == amount,
                Transaction.transaction_type == "credit_issuance",
            )
            .order_by(Transaction.id.desc())
            .limit(1)
        )

        return self._session.scalar(query)
