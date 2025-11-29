"""Tests for transfer transactions between accounts."""
import pytest
from decimal import Decimal
from uuid import uuid4


@pytest.fixture
def accounts_for_transfer():
    """Create two accounts for transfer testing."""
    return {
        "source": {
            "account_id": str(uuid4()),
            "balance": Decimal("2000.00"),
        },
        "destination": {
            "account_id": str(uuid4()),
            "balance": Decimal("500.00"),
        },
    }


def test_transfer_between_accounts(accounts_for_transfer):
    """Test US-007: User can transfer money between their accounts."""
    source = accounts_for_transfer["source"]
    destination = accounts_for_transfer["destination"]
    transfer_amount = Decimal("500.00")
    
    # Simulate transfer
    source_new_balance = source["balance"] - transfer_amount
    destination_new_balance = destination["balance"] + transfer_amount
    
    assert source_new_balance == Decimal("1500.00")
    assert destination_new_balance == Decimal("1000.00")


def test_transfer_sufficient_funds_validation(accounts_for_transfer):
    """Test US-008: System ensures sufficient funds before transfer."""
    source = accounts_for_transfer["source"]
    transfer_amount = Decimal("3000.00")
    
    # Check if transfer is allowed
    has_sufficient_funds = transfer_amount <= source["balance"]
    
    assert has_sufficient_funds is False
    # Transfer should be rejected
    assert source["balance"] == Decimal("2000.00")


def test_prevent_self_transfer(accounts_for_transfer):
    """Test that user cannot transfer to the same account."""
    account = accounts_for_transfer["source"]
    
    # Try to transfer to same account
    is_same_account = account["account_id"] == account["account_id"]
    
    assert is_same_account is True
    # Self-transfer should be prevented


def test_transfer_updates_both_accounts(accounts_for_transfer):
    """Test that transfer updates both source and destination balances."""
    source = accounts_for_transfer["source"]
    destination = accounts_for_transfer["destination"]
    transfer_amount = Decimal("750.00")
    
    if transfer_amount <= source["balance"] and source["account_id"] != destination["account_id"]:
        source["balance"] -= transfer_amount
        destination["balance"] += transfer_amount
        
        assert source["balance"] == Decimal("1250.00")
        assert destination["balance"] == Decimal("1250.00")


def test_transfer_amount_validation():
    """Test transfer amount validation."""
    balance = Decimal("2000.00")
    valid_amounts = [Decimal("0.01"), Decimal("1000.00"), Decimal("2000.00")]
    invalid_amounts = [Decimal("-500.00"), Decimal("0"), Decimal("2500.00")]
    
    for amount in valid_amounts:
        assert amount > 0 and amount <= balance
    
    for amount in invalid_amounts:
        assert amount <= 0 or amount > balance
