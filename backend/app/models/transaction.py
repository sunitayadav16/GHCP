"""Transaction database model."""
from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from datetime import datetime
from app.database import Base


class Transaction(Base):
    """Transaction database model."""

    __tablename__ = "transactions"

    transaction_id = Column(Integer, primary_key=True, index=True)
    source_account_id = Column(
        Integer, ForeignKey("accounts.account_id"), nullable=False, index=True
    )
    destination_account_id = Column(
        Integer, ForeignKey("accounts.account_id"), nullable=True, index=True
    )
    transaction_type = Column(
        String(50), nullable=False
    )  # Deposit, Withdrawal, Transfer
    amount = Column(Numeric(15, 2), nullable=False)
    description = Column(String(255), nullable=True)
    transaction_date = Column(DateTime, nullable=False)
    status = Column(String(20), default="Completed", nullable=False)
    created_date = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<Transaction(transaction_id={self.transaction_id}, type={self.transaction_type})>"
