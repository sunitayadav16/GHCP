"""Account service."""
from decimal import Decimal
from sqlalchemy.orm import Session
from app.models import Account, User
from app.schemas.account import AccountCreate, AccountResponse
from app.exceptions import AccountNotFoundError, ValidationError
import secrets


class AccountService:
    """Service for account operations."""

    @staticmethod
    def create_account(
        db: Session, user_id: int, account_data: AccountCreate
    ) -> Account:
        """Create a new account for a user."""
        # Verify user exists
        user = db.query(User).filter(User.user_id == user_id).first()
        if not user:
            raise ValidationError("User not found")

        # Generate unique account number
        account_number = f"ACC{secrets.token_hex(8).upper()}"

        new_account = Account(
            user_id=user_id,
            account_number=account_number,
            account_type=account_data.account_type,
            balance=account_data.initial_balance,
            status="Active",
        )

        db.add(new_account)
        db.commit()
        db.refresh(new_account)

        return new_account

    @staticmethod
    def get_account(db: Session, account_id: int) -> Account:
        """Get account by ID."""
        account = db.query(Account).filter(Account.account_id == account_id).first()
        if not account:
            raise AccountNotFoundError()
        return account

    @staticmethod
    def get_user_accounts(db: Session, user_id: int) -> list[Account]:
        """Get all accounts for a user."""
        accounts = (
            db.query(Account).filter(Account.user_id == user_id).all()
        )
        return accounts

    @staticmethod
    def get_account_balance(db: Session, account_id: int) -> Decimal:
        """Get account balance."""
        account = AccountService.get_account(db, account_id)
        return account.balance

    @staticmethod
    def update_account_balance(
        db: Session, account_id: int, amount: Decimal
    ) -> Account:
        """Update account balance."""
        account = AccountService.get_account(db, account_id)
        account.balance += amount
        db.commit()
        db.refresh(account)
        return account

    @staticmethod
    def verify_account_ownership(
        db: Session, user_id: int, account_id: int
    ) -> bool:
        """Verify that a user owns an account."""
        account = db.query(Account).filter(
            Account.user_id == user_id, Account.account_id == account_id
        ).first()
        return account is not None
