"""Account API routes."""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.account import (
    AccountCreate,
    AccountResponse,
    AccountDetailResponse,
    AccountListResponse,
    AccountBalanceResponse,
)
from app.services.account_service import AccountService
from app.security import verify_token
from app.exceptions import NexBankException

router = APIRouter(prefix="/api/accounts", tags=["accounts"])


def get_current_user_id(token: str = None) -> int:
    """Get current user ID from token."""
    if not token:
        raise HTTPException(status_code=401, detail="Token required")
    try:
        payload = verify_token(token)
        return int(payload.get("sub"))
    except NexBankException as e:
        raise HTTPException(status_code=401, detail=e.message)


@router.post("/", response_model=AccountResponse)
def create_account(
    account_data: AccountCreate,
    db: Session = Depends(get_db),
    token: str = None,
):
    """Create a new account for the current user."""
    try:
        user_id = get_current_user_id(token)
        account = AccountService.create_account(db, user_id, account_data)
        return account
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)


@router.get("/list", response_model=AccountListResponse)
def list_accounts(
    db: Session = Depends(get_db),
    token: str = None,
):
    """List all accounts for the current user."""
    try:
        user_id = get_current_user_id(token)
        accounts = AccountService.get_user_accounts(db, user_id)
        return AccountListResponse(accounts=accounts, total=len(accounts))
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)


@router.get("/{account_id}", response_model=AccountDetailResponse)
def get_account(
    account_id: int,
    db: Session = Depends(get_db),
    token: str = None,
):
    """Get account details."""
    try:
        user_id = get_current_user_id(token)
        account = AccountService.get_account(db, account_id)
        
        # Verify ownership
        if not AccountService.verify_account_ownership(db, user_id, account_id):
            raise HTTPException(status_code=403, detail="Access denied")
        
        return account
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)


@router.get("/{account_id}/balance", response_model=AccountBalanceResponse)
def get_account_balance(
    account_id: int,
    db: Session = Depends(get_db),
    token: str = None,
):
    """Get account balance."""
    try:
        user_id = get_current_user_id(token)
        
        # Verify ownership
        if not AccountService.verify_account_ownership(db, user_id, account_id):
            raise HTTPException(status_code=403, detail="Access denied")
        
        account = AccountService.get_account(db, account_id)
        return AccountBalanceResponse(
            account_id=account.account_id,
            balance=account.balance,
            last_modified_date=account.last_modified_date,
        )
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)
