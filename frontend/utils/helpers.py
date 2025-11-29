"""Helper functions for the frontend."""
import streamlit as st
from datetime import datetime
from decimal import Decimal


def apply_custom_styling():
    """Apply custom CSS styling."""
    st.markdown("""
    <style>
    /* Primary colors */
    :root {
        --primary-blue: #0066CC;
        --secondary-teal: #00A8A8;
        --success-green: #28A745;
        --warning-orange: #FFC107;
        --error-red: #DC3545;
        --bg-light: #F8F9FA;
        --text-dark: #212529;
    }
    
    /* Custom button styling */
    .stButton > button {
        border-radius: 6px;
        font-weight: 500;
        padding: 12px 24px;
        border: none;
        cursor: pointer;
        transition: all 0.2s ease;
        background-color: #0066CC !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 102, 204, 0.15) !important;
    }
    
    /* Card styling */
    .card {
        background: white;
        border: 1px solid #CED4DA;
        border-radius: 8px;
        padding: 20px;
        margin-bottom: 16px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    
    /* Metric styling */
    .stMetric {
        background: white;
        border-radius: 8px;
        padding: 16px;
        border: 1px solid #CED4DA;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: #F8F9FA;
        border-radius: 6px;
    }
    
    /* Form styling */
    .stForm {
        border-radius: 8px;
        padding: 24px;
        background: white;
        border: 1px solid #CED4DA;
    }
    
    /* Table styling */
    .stDataFrame {
        border-radius: 8px;
        overflow: hidden;
    }
    
    /* Success message */
    .stSuccess {
        background-color: #D4EDDA;
        color: #155724;
        padding: 12px;
        border-radius: 6px;
        border-left: 4px solid #28A745;
    }
    
    /* Error message */
    .stError {
        background-color: #F8D7DA;
        color: #721C24;
        padding: 12px;
        border-radius: 6px;
        border-left: 4px solid #DC3545;
    }
    
    /* Warning message */
    .stWarning {
        background-color: #FFF3CD;
        color: #856404;
        padding: 12px;
        border-radius: 6px;
        border-left: 4px solid #FFC107;
    }
    
    /* Info message */
    .stInfo {
        background-color: #D1ECF1;
        color: #0C5460;
        padding: 12px;
        border-radius: 6px;
        border-left: 4px solid #17A2B8;
    }
    </style>
    """, unsafe_allow_html=True)


def format_currency(value: float) -> str:
    """Format value as currency."""
    return f"${value:,.2f}"


def format_date(date_obj) -> str:
    """Format date object."""
    if isinstance(date_obj, str):
        return date_obj
    return date_obj.strftime("%Y-%m-%d %H:%M:%S")


def get_transaction_color(transaction_type: str) -> str:
    """Get color for transaction type."""
    if transaction_type == "Deposit":
        return "#28A745"  # Green
    elif transaction_type == "Withdrawal":
        return "#DC3545"  # Red
    elif transaction_type == "Transfer":
        return "#0066CC"  # Blue
    return "#495057"  # Gray


def get_transaction_badge_bg(transaction_type: str) -> str:
    """Get background color for transaction type badge."""
    if transaction_type == "Deposit":
        return "#D4EDDA"  # Light green
    elif transaction_type == "Withdrawal":
        return "#F8D7DA"  # Light red
    elif transaction_type == "Transfer":
        return "#D1ECF1"  # Light blue
    return "#E2E3E5"  # Light gray


def format_account_display(account: dict) -> str:
    """Format account for display."""
    return f"{account.get('account_type')} - {account.get('account_number', 'N/A')[-4:]}"


def get_account_id_from_display(accounts: list, display_str: str) -> int:
    """Get account ID from display string."""
    for account in accounts:
        if format_account_display(account) in display_str:
            return account['account_id']
    return None


def validate_amount(amount: float) -> bool:
    """Validate transaction amount."""
    return isinstance(amount, (int, float)) and 0.01 <= amount <= 1000000.00


def calculate_total_transactions(transactions: list, transaction_type: str = None) -> float:
    """Calculate total for transaction type."""
    total = 0.0
    for txn in transactions:
        if transaction_type and txn.get('transaction_type') != transaction_type:
            continue
        amount = float(txn.get('amount', 0))
        if txn.get('transaction_type') == 'Withdrawal' or (
            txn.get('transaction_type') == 'Transfer' and txn.get('source_account_id')
        ):
            total += amount
        elif txn.get('transaction_type') == 'Deposit':
            total += amount
    return total
