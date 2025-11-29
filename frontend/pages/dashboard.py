"""Dashboard page."""
import streamlit as st
from utils import api_client, helpers, constants
from datetime import datetime

def show():
    """Display dashboard page."""
    st.header("📊 Dashboard")
    st.markdown("---")
    
    # Get accounts
    accounts = api_client.get_accounts()
    if accounts is None:
        st.error("Failed to load accounts")
        return
    
    if not accounts:
        st.info("No accounts found. Create an account to get started.")
        if st.button("Create Account"):
            st.session_state.show_create_account = True
        return
    
    # Display account summary cards
    st.subheader("Your Accounts")
    cols = st.columns(min(3, len(accounts)))
    for idx, account in enumerate(accounts):
        with cols[idx % len(cols)]:
            display_account_card(account)
    
    st.markdown("---")
    
    # Quick actions
    st.subheader("Quick Actions")
    action_col1, action_col2, action_col3 = st.columns(3)
    with action_col1:
        if st.button("🟢 Deposit", use_container_width=True):
            st.session_state.transaction_type = "Deposit"
    with action_col2:
        if st.button("🔴 Withdraw", use_container_width=True):
            st.session_state.transaction_type = "Withdrawal"
    with action_col3:
        if st.button("🔵 Transfer", use_container_width=True):
            st.session_state.transaction_type = "Transfer"
    
    st.markdown("---")
    
    # Transaction form
    st.subheader("New Transaction")
    display_transaction_form(accounts)
    
    st.markdown("---")
    
    # Recent transactions
    if accounts:
        st.subheader("Recent Transactions")
        display_recent_transactions(accounts[0]['account_id'])


def display_account_card(account: dict):
    """Display account summary card."""
    with st.container():
        st.markdown(f"""
        <div style='background: white; border: 1px solid #CED4DA; border-radius: 8px; padding: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);'>
            <h3 style='margin: 0 0 8px 0;'>{account.get('account_type')}</h3>
            <p style='margin: 0 0 16px 0; color: #495057;'>Account: {account.get('account_number', 'N/A')[-4:]}</p>
            <p style='font-size: 24px; font-weight: bold; color: #0066CC; margin: 0;'>${float(account.get('balance', 0)):,.2f}</p>
            <p style='margin: 8px 0 0 0; color: #495057; font-size: 12px;'>Status: {account.get('status')}</p>
        </div>
        """, unsafe_allow_html=True)


def display_transaction_form(accounts: list):
    """Display transaction form."""
    with st.form("transaction_form", clear_on_submit=True):
        # Transaction type
        tx_type = st.selectbox(
            "Transaction Type",
            ["Deposit", "Withdrawal", "Transfer"],
            key="form_tx_type"
        )
        
        # Account selection
        account_options = [helpers.format_account_display(a) for a in accounts]
        
        if tx_type == "Transfer":
            col1, col2 = st.columns(2)
            with col1:
                source_display = st.selectbox("From Account", account_options, key="form_source")
                source_account = [a for a in accounts if helpers.format_account_display(a) == source_display][0]
            with col2:
                dest_display = st.selectbox("To Account", account_options, key="form_dest")
                dest_account = [a for a in accounts if helpers.format_account_display(a) == dest_display][0]
        else:
            account_display = st.selectbox("Account", account_options, key="form_account")
            account = [a for a in accounts if helpers.format_account_display(a) == account_display][0]
        
        # Amount
        amount = st.number_input(
            "Amount ($)",
            min_value=0.01,
            max_value=1000000.00,
            step=0.01,
            key="form_amount"
        )
        
        # Date
        tx_date = st.date_input("Date", key="form_date")
        
        # Description
        description = st.text_area(
            "Description (optional)",
            max_chars=255,
            key="form_description"
        )
        
        submitted = st.form_submit_button("Submit", use_container_width=True)
        
        if submitted:
            if amount <= 0:
                st.error("Amount must be greater than 0")
                return
            
            tx_date_str = tx_date.strftime("%Y-%m-%dT00:00:00")
            
            if tx_type == "Deposit":
                result = api_client.deposit(
                    account['account_id'],
                    amount,
                    description,
                    tx_date_str
                )
                if result:
                    st.success(constants.MSG_DEPOSIT_SUCCESS)
                    st.rerun()
            
            elif tx_type == "Withdrawal":
                result = api_client.withdraw(
                    account['account_id'],
                    amount,
                    description,
                    tx_date_str
                )
                if result:
                    st.success(constants.MSG_WITHDRAWAL_SUCCESS)
                    st.rerun()
            
            elif tx_type == "Transfer":
                if source_account['account_id'] == dest_account['account_id']:
                    st.error("Source and destination accounts cannot be the same")
                    return
                result = api_client.transfer(
                    source_account['account_id'],
                    dest_account['account_id'],
                    amount,
                    description,
                    tx_date_str
                )
                if result:
                    st.success(constants.MSG_TRANSFER_SUCCESS)
                    st.rerun()


def display_recent_transactions(account_id: int):
    """Display recent transactions."""
    result = api_client.get_transactions(account_id, limit=5)
    
    if result is None or not result.get('transactions'):
        st.info("No transactions yet")
        return
    
    transactions = result['transactions']
    
    # Display as table
    data = []
    for txn in transactions:
        data.append({
            "Date": txn['transaction_date'][:10],
            "Type": txn['transaction_type'],
            "Description": txn['description'] or '-',
            "Amount": f"${float(txn['amount']):,.2f}",
            "Balance": f"${float(txn.get('source_account_id', 0)):,.2f}"
        })
    
    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True,
    )
    
    if st.button("View All Transactions"):
        st.session_state.page = "Transactions"
        st.rerun()
