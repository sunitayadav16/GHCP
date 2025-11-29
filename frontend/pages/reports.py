"""Reports page."""
import streamlit as st
from utils import api_client, helpers, constants
from datetime import datetime, timedelta
import pandas as pd

def show():
    """Display reports page."""
    st.header("📈 Financial Reports")
    st.markdown("---")
    
    # Get accounts
    accounts = api_client.get_accounts()
    if accounts is None:
        st.error("Failed to load accounts")
        return
    
    if not accounts:
        st.info("No accounts found")
        return
    
    # Account selector
    account_options = [helpers.format_account_display(a) for a in accounts]
    selected_account_display = st.selectbox("Select Account", account_options)
    selected_account = [a for a in accounts if helpers.format_account_display(a) == selected_account_display][0]
    account_id = selected_account['account_id']
    
    st.markdown("---")
    
    # Month selector
    col1, col2, col3 = st.columns(3)
    with col1:
        month = st.number_input("Month", min_value=1, max_value=12, value=datetime.now().month)
    with col2:
        year = st.number_input("Year", min_value=2020, max_value=2099, value=datetime.now().year)
    
    st.markdown("---")
    
    # Get transactions for the month
    start_date = datetime(year, month, 1)
    if month == 12:
        end_date = datetime(year + 1, 1, 1) - timedelta(days=1)
    else:
        end_date = datetime(year, month + 1, 1) - timedelta(days=1)
    
    start_date_str = start_date.strftime("%Y-%m-%dT00:00:00")
    end_date_str = end_date.strftime("%Y-%m-%dT23:59:59")
    
    result = api_client.filter_transactions(
        account_id,
        start_date=start_date_str,
        end_date=end_date_str,
        limit=1000  # Get all transactions for the month
    )
    
    if result is None:
        st.error("Failed to load transaction data")
        return
    
    transactions = result.get('transactions', [])
    
    # Display summary statistics
    st.subheader("Summary Statistics")
    display_summary_stats(transactions, account_id)
    
    st.markdown("---")
    
    # Display transaction breakdown
    st.subheader("Transaction Breakdown")
    display_transaction_breakdown(transactions, account_id)


def display_summary_stats(transactions: list, account_id: int):
    """Display summary statistics."""
    deposits = 0.0
    withdrawals = 0.0
    transfers = 0.0
    
    for txn in transactions:
        amount = float(txn['amount'])
        if txn['transaction_type'] == 'Deposit':
            deposits += amount
        elif txn['transaction_type'] == 'Withdrawal':
            withdrawals += amount
        elif txn['transaction_type'] == 'Transfer':
            if txn.get('source_account_id') == account_id:
                transfers += amount
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Deposits", f"${deposits:,.2f}", delta=None)
    
    with col2:
        st.metric("Total Withdrawals", f"-${withdrawals:,.2f}", delta=None)
    
    with col3:
        st.metric("Total Transfers Out", f"-${transfers:,.2f}", delta=None)
    
    with col4:
        net = deposits - withdrawals - transfers
        st.metric("Net", f"${net:,.2f}", delta=None)


def display_transaction_breakdown(transactions: list, account_id: int):
    """Display transaction type breakdown."""
    if not transactions:
        st.info("No transactions in the selected period")
        return
    
    # Count by type
    type_counts = {}
    for txn in transactions:
        tx_type = txn['transaction_type']
        type_counts[tx_type] = type_counts.get(tx_type, 0) + 1
    
    # Display counts
    cols = st.columns(len(type_counts))
    for idx, (tx_type, count) in enumerate(type_counts.items()):
        with cols[idx]:
            st.metric(f"{tx_type}s", count, delta=None)
    
    st.markdown("---")
    
    # Display as table
    st.subheader("Detailed Breakdown")
    
    data = []
    for txn in transactions:
        data.append({
            "Date": txn['transaction_date'][:10],
            "Type": txn['transaction_type'],
            "Description": txn['description'] or '-',
            "Amount": f"${float(txn['amount']):,.2f}",
        })
    
    st.dataframe(
        pd.DataFrame(data),
        use_container_width=True,
        hide_index=True,
    )
