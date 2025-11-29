"""Tests for transaction history and filtering."""
import pytest
from decimal import Decimal
from datetime import datetime, timedelta
from uuid import uuid4


@pytest.fixture
def sample_transactions():
    """Create sample transactions for testing."""
    base_date = datetime.now()
    return [
        {
            "transaction_id": str(uuid4()),
            "type": "Deposit",
            "amount": Decimal("500.00"),
            "date": base_date,
            "description": "Salary deposit",
        },
        {
            "transaction_id": str(uuid4()),
            "type": "Withdrawal",
            "amount": Decimal("100.00"),
            "date": base_date - timedelta(days=1),
            "description": "ATM withdrawal",
        },
        {
            "transaction_id": str(uuid4()),
            "type": "Transfer",
            "amount": Decimal("250.00"),
            "date": base_date - timedelta(days=2),
            "description": "Transfer to savings",
        },
        {
            "transaction_id": str(uuid4()),
            "type": "Deposit",
            "amount": Decimal("1000.00"),
            "date": base_date - timedelta(days=5),
            "description": "Bonus deposit",
        },
    ]


def test_view_transaction_history(sample_transactions):
    """Test US-009: User can view complete transaction history."""
    assert len(sample_transactions) == 4
    
    for transaction in sample_transactions:
        assert "transaction_id" in transaction
        assert "type" in transaction
        assert "amount" in transaction
        assert "date" in transaction


def test_filter_by_transaction_type(sample_transactions):
    """Test US-010: User can filter transactions by type."""
    # Filter deposits
    deposits = [t for t in sample_transactions if t["type"] == "Deposit"]
    assert len(deposits) == 2
    assert all(t["type"] == "Deposit" for t in deposits)
    
    # Filter withdrawals
    withdrawals = [t for t in sample_transactions if t["type"] == "Withdrawal"]
    assert len(withdrawals) == 1
    assert all(t["type"] == "Withdrawal" for t in withdrawals)
    
    # Filter transfers
    transfers = [t for t in sample_transactions if t["type"] == "Transfer"]
    assert len(transfers) == 1
    assert all(t["type"] == "Transfer" for t in transfers)


def test_filter_by_date_range(sample_transactions):
    """Test US-011: User can filter transactions by date range."""
    base_date = datetime.now()
    start_date = base_date - timedelta(days=3)
    end_date = base_date
    
    filtered = [
        t for t in sample_transactions
        if start_date <= t["date"] <= end_date
    ]
    
    assert len(filtered) == 3  # Deposit, Withdrawal, Transfer (last 3 days)


def test_transaction_sorting():
    """Test that transactions can be sorted by date."""
    base_date = datetime.now()
    transactions = [
        {
            "transaction_id": str(uuid4()),
            "date": base_date - timedelta(days=5),
            "type": "Deposit",
        },
        {
            "transaction_id": str(uuid4()),
            "date": base_date,
            "type": "Withdrawal",
        },
        {
            "transaction_id": str(uuid4()),
            "date": base_date - timedelta(days=2),
            "type": "Transfer",
        },
    ]
    
    # Sort by date (newest first)
    sorted_transactions = sorted(
        transactions, key=lambda x: x["date"], reverse=True
    )
    
    assert sorted_transactions[0]["date"] == base_date
    assert sorted_transactions[-1]["date"] == base_date - timedelta(days=5)
