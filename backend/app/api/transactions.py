"""Transaction API routes."""
from fastapi import APIRouter, Depends, HTTPException, Query
from datetime import datetime
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.transaction import (
    DepositRequest,
    WithdrawalRequest,
    TransferRequest,
    TransactionResponse,
    TransactionListResponse,
)
from app.services.transaction_service import TransactionService
from app.services.account_service import AccountService
from app.security import verify_token
from app.exceptions import NexBankException

router = APIRouter(prefix="/api/transactions", tags=["transactions"])


def get_current_user_id(token: str = None) -> int:
    """Get current user ID from token."""
    if not token:
        raise HTTPException(status_code=401, detail="Token required")
    try:
        payload = verify_token(token)
        return int(payload.get("sub"))
    except NexBankException as e:
        raise HTTPException(status_code=401, detail=e.message)


@router.post("/deposit", response_model=TransactionResponse)
def deposit(
    deposit_data: DepositRequest,
    db: Session = Depends(get_db),
    token: str = None,
):
    """Process a deposit transaction."""
    try:
        user_id = get_current_user_id(token)
        
        # Verify account ownership
        if not AccountService.verify_account_ownership(
            db, user_id, deposit_data.account_id
        ):
            raise HTTPException(status_code=403, detail="Access denied")
        
        transaction = TransactionService.deposit(db, deposit_data)
        return transaction
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)


@router.post("/withdraw", response_model=TransactionResponse)
def withdraw(
    withdrawal_data: WithdrawalRequest,
    db: Session = Depends(get_db),
    token: str = None,
):
    """Process a withdrawal transaction."""
    try:
        user_id = get_current_user_id(token)
        
        # Verify account ownership
        if not AccountService.verify_account_ownership(
            db, user_id, withdrawal_data.account_id
        ):
            raise HTTPException(status_code=403, detail="Access denied")
        
        transaction = TransactionService.withdrawal(db, withdrawal_data)
        return transaction
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)


@router.post("/transfer", response_model=TransactionResponse)
def transfer(
    transfer_data: TransferRequest,
    db: Session = Depends(get_db),
    token: str = None,
):
    """Process a transfer transaction."""
    try:
        user_id = get_current_user_id(token)
        
        # Verify ownership of source account
        if not AccountService.verify_account_ownership(
            db, user_id, transfer_data.source_account_id
        ):
            raise HTTPException(status_code=403, detail="Access denied")
        
        # Verify destination account belongs to same user
        if not AccountService.verify_account_ownership(
            db, user_id, transfer_data.destination_account_id
        ):
            raise HTTPException(
                status_code=400, detail="Destination account not found or access denied"
            )
        
        transaction = TransactionService.transfer(db, transfer_data)
        return transaction
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)


@router.get("/{account_id}/history", response_model=TransactionListResponse)
def get_transaction_history(
    account_id: int,
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    token: str = None,
):
    """Get transaction history for an account."""
    try:
        user_id = get_current_user_id(token)
        
        # Verify account ownership
        if not AccountService.verify_account_ownership(db, user_id, account_id):
            raise HTTPException(status_code=403, detail="Access denied")
        
        transactions, total = TransactionService.get_account_transactions(
            db, account_id, limit, offset
        )
        
        return TransactionListResponse(
            transactions=transactions,
            total=total,
            page=offset // limit + 1,
            limit=limit,
        )
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)


@router.get("/{account_id}/filter", response_model=TransactionListResponse)
def filter_transactions(
    account_id: int,
    transaction_type: str = Query(None),
    start_date: datetime = Query(None),
    end_date: datetime = Query(None),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    token: str = None,
):
    """Filter transactions by type and date range."""
    try:
        user_id = get_current_user_id(token)
        
        # Verify account ownership
        if not AccountService.verify_account_ownership(db, user_id, account_id):
            raise HTTPException(status_code=403, detail="Access denied")
        
        transactions, total = TransactionService.filter_transactions(
            db, account_id, transaction_type, start_date, end_date, limit, offset
        )
        
        return TransactionListResponse(
            transactions=transactions,
            total=total,
            page=offset // limit + 1,
            limit=limit,
        )
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)
