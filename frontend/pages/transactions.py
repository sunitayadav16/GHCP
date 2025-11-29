"""Transactions page."""
import streamlit as st
from utils import api_client, helpers, constants
from datetime import datetime, timedelta
import pandas as pd

def show():
    """Display transactions page."""
    st.header("📋 Transaction History")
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
    
    # Filters
    st.subheader("Filters")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        tx_type = st.selectbox(
            "Transaction Type",
            constants.TRANSACTION_TYPES,
            key="filter_type"
        )
    
    with col2:
        start_date = st.date_input("From Date", value=datetime.now() - timedelta(days=30))
    
    with col3:
        end_date = st.date_input("To Date", value=datetime.now())
    
    filter_col1, filter_col2 = st.columns(2)
    with filter_col1:
        if st.button("Apply Filters", use_container_width=True):
            st.session_state.apply_filters = True
    with filter_col2:
        if st.button("Clear Filters", use_container_width=True):
            st.session_state.apply_filters = False
    
    st.markdown("---")
    
    # Get transactions
    start_date_str = start_date.strftime("%Y-%m-%dT00:00:00")
    end_date_str = end_date.strftime("%Y-%m-%dT23:59:59")
    tx_type_filter = None if tx_type == "All" else tx_type
    
    result = api_client.filter_transactions(
        account_id,
        transaction_type=tx_type_filter,
        start_date=start_date_str,
        end_date=end_date_str,
        limit=50
    )
    
    if result is None:
        st.error("Failed to load transactions")
        return
    
    transactions = result.get('transactions', [])
    
    if not transactions:
        st.info("No transactions found for the selected filters")
        return
    
    # Display transactions
    st.subheader("Transactions")
    
    # Prepare data for display
    data = []
    for txn in transactions:
        amount = float(txn['amount'])
        if txn['transaction_type'] == 'Withdrawal' or (txn['transaction_type'] == 'Transfer' and txn.get('source_account_id') == account_id):
            display_amount = f"-${amount:,.2f}"
            amount_color = "#DC3545"
        else:
            display_amount = f"+${amount:,.2f}"
            amount_color = "#28A745"
        
        data.append({
            "Date": txn['transaction_date'][:10],
            "Type": txn['transaction_type'],
            "Description": txn['description'] or '-',
            "Amount": display_amount,
            "Balance": f"${float(txn.get('amount', 0)):,.2f}"
        })
    
    st.dataframe(
        pd.DataFrame(data),
        use_container_width=True,
        hide_index=True,
    )
    
    st.markdown("---")
    
    # Monthly summary
    st.subheader("Monthly Summary")
    display_monthly_summary(transactions, account_id)


def display_monthly_summary(transactions: list, account_id: int):
    """Display monthly summary of transactions."""
    # Calculate totals by type
    deposits = sum(float(t['amount']) for t in transactions if t['transaction_type'] == 'Deposit')
    withdrawals = sum(float(t['amount']) for t in transactions if t['transaction_type'] == 'Withdrawal')
    transfers = sum(float(t['amount']) for t in transactions if t['transaction_type'] == 'Transfer')
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Deposits", f"${deposits:,.2f}", delta=None)
    
    with col2:
        st.metric("Total Withdrawals", f"-${withdrawals:,.2f}", delta=None)
    
    with col3:
        st.metric("Total Transfers", f"-${transfers:,.2f}", delta=None)
