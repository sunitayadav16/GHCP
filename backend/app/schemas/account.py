"""Account schemas for request/response."""
from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import datetime
from typing import Optional


class AccountBase(BaseModel):
    """Base account schema."""

    account_type: str = Field(..., min_length=1, max_length=50)


class AccountCreate(AccountBase):
    """Account creation schema."""

    initial_balance: Decimal = Field(default=Decimal("0.00"), ge=Decimal("0"))


class AccountResponse(AccountBase):
    """Account response schema."""

    account_id: int
    account_number: str
    balance: Decimal
    status: str
    created_date: datetime

    class Config:
        from_attributes = True


class AccountDetailResponse(AccountResponse):
    """Account detail response with additional info."""

    last_modified_date: datetime


class AccountListResponse(BaseModel):
    """Response for multiple accounts."""

    accounts: list[AccountResponse]
    total: int


class AccountBalanceResponse(BaseModel):
    """Account balance response."""

    account_id: int
    balance: Decimal
    last_modified_date: datetime

    class Config:
        from_attributes = True
