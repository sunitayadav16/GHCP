"""Transaction service."""
from decimal import Decimal
from datetime import datetime
from sqlalchemy.orm import Session
from app.models import Transaction, Account
from app.schemas.transaction import DepositRequest, WithdrawalRequest, TransferRequest
from app.exceptions import (
    InsufficientFundsError,
    AccountNotFoundError,
    SelfTransferError,
    ValidationError,
)
from app.services.account_service import AccountService


class TransactionService:
    """Service for transaction operations."""

    @staticmethod
    def deposit(db: Session, deposit_data: DepositRequest) -> Transaction:
        """Process a deposit transaction."""
        # Get account and verify it exists and is active
        account = AccountService.get_account(db, deposit_data.account_id)
        if account.status != "Active":
            raise ValidationError("Account is not active")

        # Create transaction record
        transaction = Transaction(
            source_account_id=deposit_data.account_id,
            destination_account_id=None,
            transaction_type="Deposit",
            amount=deposit_data.amount,
            description=deposit_data.description,
            transaction_date=deposit_data.transaction_date,
            status="Completed",
        )

        # Update account balance
        account.balance += deposit_data.amount
        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        return transaction

    @staticmethod
    def withdrawal(db: Session, withdrawal_data: WithdrawalRequest) -> Transaction:
        """Process a withdrawal transaction."""
        # Get account and verify it exists and is active
        account = AccountService.get_account(db, withdrawal_data.account_id)
        if account.status != "Active":
            raise ValidationError("Account is not active")

        # Check for sufficient funds
        if account.balance < withdrawal_data.amount:
            raise InsufficientFundsError(
                "Account balance is less than withdrawal amount"
            )

        # Create transaction record
        transaction = Transaction(
            source_account_id=withdrawal_data.account_id,
            destination_account_id=None,
            transaction_type="Withdrawal",
            amount=withdrawal_data.amount,
            description=withdrawal_data.description,
            transaction_date=withdrawal_data.transaction_date,
            status="Completed",
        )

        # Update account balance
        account.balance -= withdrawal_data.amount
        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        return transaction

    @staticmethod
    def transfer(db: Session, transfer_data: TransferRequest) -> Transaction:
        """Process a transfer transaction."""
        # Check that source and destination accounts are different
        if (
            transfer_data.source_account_id
            == transfer_data.destination_account_id
        ):
            raise SelfTransferError()

        # Get accounts
        source_account = AccountService.get_account(
            db, transfer_data.source_account_id
        )
        destination_account = AccountService.get_account(
            db, transfer_data.destination_account_id
        )

        # Verify both accounts are active
        if source_account.status != "Active":
            raise ValidationError("Source account is not active")
        if destination_account.status != "Active":
            raise ValidationError("Destination account is not active")

        # Check for sufficient funds
        if source_account.balance < transfer_data.amount:
            raise InsufficientFundsError(
                "Source account balance is less than transfer amount"
            )

        # Create transaction record
        transaction = Transaction(
            source_account_id=transfer_data.source_account_id,
            destination_account_id=transfer_data.destination_account_id,
            transaction_type="Transfer",
            amount=transfer_data.amount,
            description=transfer_data.description,
            transaction_date=transfer_data.transaction_date,
            status="Completed",
        )

        # Update balances
        source_account.balance -= transfer_data.amount
        destination_account.balance += transfer_data.amount

        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        return transaction

    @staticmethod
    def get_account_transactions(
        db: Session, account_id: int, limit: int = 50, offset: int = 0
    ) -> tuple[list[Transaction], int]:
        """Get transactions for an account with pagination."""
        # Verify account exists
        AccountService.get_account(db, account_id)

        # Get transactions where account is source or destination
        query = db.query(Transaction).filter(
            (Transaction.source_account_id == account_id)
            | (Transaction.destination_account_id == account_id)
        )

        total = query.count()
        transactions = (
            query.order_by(Transaction.transaction_date.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

        return transactions, total

    @staticmethod
    def filter_transactions(
        db: Session,
        account_id: int,
        transaction_type: str = None,
        start_date: datetime = None,
        end_date: datetime = None,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[Transaction], int]:
        """Filter transactions by type and date range."""
        # Verify account exists
        AccountService.get_account(db, account_id)

        query = db.query(Transaction).filter(
            (Transaction.source_account_id == account_id)
            | (Transaction.destination_account_id == account_id)
        )

        # Filter by transaction type
        if transaction_type:
            query = query.filter(Transaction.transaction_type == transaction_type)

        # Filter by date range
        if start_date:
            query = query.filter(Transaction.transaction_date >= start_date)
        if end_date:
            query = query.filter(Transaction.transaction_date <= end_date)

        total = query.count()
        transactions = (
            query.order_by(Transaction.transaction_date.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

        return transactions, total
