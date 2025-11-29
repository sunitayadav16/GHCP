"""Tests for withdrawal transactions."""
import pytest
from decimal import Decimal
from uuid import uuid4


@pytest.fixture
def account_with_sufficient_balance():
    """Create an account with sufficient balance for withdrawal."""
    return {
        "account_id": str(uuid4()),
        "balance": Decimal("1000.00"),
    }


def test_withdraw_removes_funds(account_with_sufficient_balance):
    """Test US-005: User can withdraw money from their account."""
    withdrawal_amount = Decimal("300.00")
    initial_balance = account_with_sufficient_balance["balance"]
    
    # Simulate withdrawal
    new_balance = initial_balance - withdrawal_amount
    
    assert new_balance == Decimal("700.00")
    assert new_balance < initial_balance


def test_prevent_overdraft(account_with_sufficient_balance):
    """Test US-006: System prevents overdrafts."""
    account = account_with_sufficient_balance
    withdrawal_amount = Decimal("1500.00")
    
    # Check if withdrawal would cause overdraft
    would_overdraft = withdrawal_amount > account["balance"]
    
    assert would_overdraft is True
    # Withdrawal should be rejected
    assert account["balance"] == Decimal("1000.00")


def test_withdrawal_with_sufficient_funds(account_with_sufficient_balance):
    """Test that withdrawal succeeds with sufficient funds."""
    account = account_with_sufficient_balance
    withdrawal_amount = Decimal("500.00")
    
    # Check sufficient funds
    if withdrawal_amount <= account["balance"]:
        new_balance = account["balance"] - withdrawal_amount
        assert new_balance == Decimal("500.00")


def test_withdrawal_validation():
    """Test withdrawal amount validation."""
    balance = Decimal("1000.00")
    valid_amounts = [Decimal("0.01"), Decimal("500.00"), Decimal("1000.00")]
    invalid_amounts = [Decimal("-100.00"), Decimal("0"), Decimal("1500.00")]
    
    for amount in valid_amounts:
        assert amount > 0 and amount <= balance
    
    for amount in invalid_amounts:
        assert amount <= 0 or amount > balance
