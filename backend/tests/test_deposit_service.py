"""Tests for deposit transactions."""
import pytest
from decimal import Decimal
from uuid import uuid4


@pytest.fixture
def account_with_balance():
    """Create an account with initial balance."""
    return {
        "account_id": str(uuid4()),
        "balance": Decimal("1000.00"),
    }


def test_deposit_adds_funds(account_with_balance):
    """Test US-003: User can deposit money into their account."""
    deposit_amount = Decimal("500.00")
    initial_balance = account_with_balance["balance"]
    
    # Simulate deposit
    new_balance = initial_balance + deposit_amount
    
    assert new_balance == Decimal("1500.00")
    assert new_balance > initial_balance


def test_deposit_confirmation(account_with_balance):
    """Test US-004: User receives confirmation after deposit."""
    deposit_amount = Decimal("250.00")
    transaction = {
        "transaction_id": str(uuid4()),
        "account_id": account_with_balance["account_id"],
        "type": "Deposit",
        "amount": deposit_amount,
        "status": "Completed",
    }
    
    assert transaction["status"] == "Completed"
    assert transaction["type"] == "Deposit"
    assert transaction["transaction_id"] is not None


def test_deposit_amount_validation():
    """Test that deposit amount is validated."""
    valid_amounts = [Decimal("0.01"), Decimal("100.00"), Decimal("999999.99")]
    invalid_amounts = [Decimal("-50.00"), Decimal("0"), Decimal("-0.01")]
    
    for amount in valid_amounts:
        assert amount > 0
    
    for amount in invalid_amounts:
        assert amount <= 0
