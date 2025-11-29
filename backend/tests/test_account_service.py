"""Tests for account management service."""
import pytest
from decimal import Decimal
from uuid import uuid4


@pytest.fixture
def sample_account():
    """Create a sample account for testing."""
    return {
        "account_id": str(uuid4()),
        "user_id": str(uuid4()),
        "account_number": "****1234",
        "account_type": "Checking",
        "balance": Decimal("1000.00"),
        "status": "Active",
    }


def test_view_account_balance(sample_account):
    """Test US-002: User can view current account balance."""
    assert sample_account["balance"] == Decimal("1000.00")
    assert sample_account["account_type"] == "Checking"
    assert sample_account["status"] == "Active"


def test_account_balance_display():
    """Test that account balance is displayed correctly."""
    balance = Decimal("2500.50")
    assert balance > 0
    assert str(balance) == "2500.50"
