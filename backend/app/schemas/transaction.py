"""Transaction schemas for request/response."""
from pydantic import BaseModel, Field, field_validator
from decimal import Decimal
from datetime import datetime
from typing import Optional
from enum import Enum


class TransactionType(str, Enum):
    """Transaction type enum."""

    DEPOSIT = "Deposit"
    WITHDRAWAL = "Withdrawal"
    TRANSFER = "Transfer"


class DepositRequest(BaseModel):
    """Deposit request schema."""

    account_id: int = Field(..., gt=0)
    amount: Decimal = Field(..., gt=0, decimal_places=2)
    description: Optional[str] = Field(None, max_length=255)
    transaction_date: datetime = Field(...)

    @field_validator("amount")
    @classmethod
    def validate_amount(cls, v):
        if v < Decimal("0.01"):
            raise ValueError("Minimum deposit amount is $0.01")
        if v > Decimal("1000000.00"):
            raise ValueError("Maximum deposit amount is $1,000,000.00")
        return v


class WithdrawalRequest(BaseModel):
    """Withdrawal request schema."""

    account_id: int = Field(..., gt=0)
    amount: Decimal = Field(..., gt=0, decimal_places=2)
    description: Optional[str] = Field(None, max_length=255)
    transaction_date: datetime = Field(...)

    @field_validator("amount")
    @classmethod
    def validate_amount(cls, v):
        if v < Decimal("0.01"):
            raise ValueError("Minimum withdrawal amount is $0.01")
        if v > Decimal("1000000.00"):
            raise ValueError("Maximum withdrawal amount is $1,000,000.00")
        return v


class TransferRequest(BaseModel):
    """Transfer request schema."""

    source_account_id: int = Field(..., gt=0)
    destination_account_id: int = Field(..., gt=0)
    amount: Decimal = Field(..., gt=0, decimal_places=2)
    description: Optional[str] = Field(None, max_length=255)
    transaction_date: datetime = Field(...)

    @field_validator("amount")
    @classmethod
    def validate_amount(cls, v):
        if v < Decimal("0.01"):
            raise ValueError("Minimum transfer amount is $0.01")
        if v > Decimal("1000000.00"):
            raise ValueError("Maximum transfer amount is $1,000,000.00")
        return v


class TransactionResponse(BaseModel):
    """Transaction response schema."""

    transaction_id: int
    source_account_id: int
    destination_account_id: Optional[int]
    transaction_type: str
    amount: Decimal
    description: Optional[str]
    transaction_date: datetime
    status: str
    created_date: datetime

    class Config:
        from_attributes = True


class TransactionListResponse(BaseModel):
    """Response for multiple transactions."""

    transactions: list[TransactionResponse]
    total: int
    page: int
    limit: int
