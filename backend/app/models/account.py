"""Account database model."""
from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from datetime import datetime
from app.database import Base


class Account(Base):
    """Account database model."""

    __tablename__ = "accounts"

    account_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False, index=True)
    account_number = Column(String(50), unique=True, index=True, nullable=False)
    account_type = Column(String(50), nullable=False)  # Savings, Checking, etc.
    balance = Column(Numeric(15, 2), default=0.00, nullable=False)
    status = Column(String(20), default="Active", nullable=False)  # Active, Inactive
    created_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    last_modified_date = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    def __repr__(self):
        return f"<Account(account_id={self.account_id}, account_number={self.account_number})>"
