"""API client for communication with backend."""
import requests
import streamlit as st
from typing import Optional, Dict, Any

# Backend API base URL
API_BASE_URL = "http://localhost:8000/api"


def _get_headers() -> Dict[str, str]:
    """Get headers with auth token."""
    headers = {"Content-Type": "application/json"}
    if st.session_state.get("token"):
        headers["Authorization"] = f"Bearer {st.session_state.token}"
    return headers


def register(email: str, first_name: str, last_name: str, password: str) -> Optional[Dict]:
    """Register a new user."""
    try:
        response = requests.post(
            f"{API_BASE_URL}/auth/register",
            json={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "password": password,
            },
        )
        if response.status_code == 200:
            data = response.json()
            return {
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "access_token": data["access_token"],
                "refresh_token": data["refresh_token"],
            }
        return None
    except Exception as e:
        st.error(f"Registration error: {str(e)}")
        return None


def login(email: str, password: str) -> Optional[Dict]:
    """Login user."""
    try:
        response = requests.post(
            f"{API_BASE_URL}/auth/login",
            json={"email": email, "password": password},
        )
        if response.status_code == 200:
            data = response.json()
            return {
                "email": email,
                "access_token": data["access_token"],
                "refresh_token": data["refresh_token"],
            }
        return None
    except Exception as e:
        st.error(f"Login error: {str(e)}")
        return None


def get_accounts() -> Optional[list]:
    """Get all accounts for the user."""
    try:
        response = requests.get(
            f"{API_BASE_URL}/accounts/list",
            headers=_get_headers(),
            params={"token": st.session_state.token},
        )
        if response.status_code == 200:
            return response.json().get("accounts", [])
        return None
    except Exception as e:
        st.error(f"Error fetching accounts: {str(e)}")
        return None


def create_account(account_type: str, initial_balance: float) -> Optional[Dict]:
    """Create a new account."""
    try:
        response = requests.post(
            f"{API_BASE_URL}/accounts/",
            headers=_get_headers(),
            json={"account_type": account_type, "initial_balance": initial_balance},
            params={"token": st.session_state.token},
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Error creating account: {response.json().get('detail')}")
        return None
    except Exception as e:
        st.error(f"Error creating account: {str(e)}")
        return None


def get_account_balance(account_id: int) -> Optional[float]:
    """Get account balance."""
    try:
        response = requests.get(
            f"{API_BASE_URL}/accounts/{account_id}/balance",
            headers=_get_headers(),
            params={"token": st.session_state.token},
        )
        if response.status_code == 200:
            return float(response.json().get("balance", 0))
        return None
    except Exception as e:
        st.error(f"Error fetching balance: {str(e)}")
        return None


def deposit(account_id: int, amount: float, description: str, transaction_date: str) -> Optional[Dict]:
    """Process deposit."""
    try:
        response = requests.post(
            f"{API_BASE_URL}/transactions/deposit",
            headers=_get_headers(),
            json={
                "account_id": account_id,
                "amount": amount,
                "description": description,
                "transaction_date": transaction_date,
            },
            params={"token": st.session_state.token},
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Error processing deposit: {response.json().get('error', 'Unknown error')}")
        return None
    except Exception as e:
        st.error(f"Error processing deposit: {str(e)}")
        return None


def withdraw(account_id: int, amount: float, description: str, transaction_date: str) -> Optional[Dict]:
    """Process withdrawal."""
    try:
        response = requests.post(
            f"{API_BASE_URL}/transactions/withdraw",
            headers=_get_headers(),
            json={
                "account_id": account_id,
                "amount": amount,
                "description": description,
                "transaction_date": transaction_date,
            },
            params={"token": st.session_state.token},
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Error processing withdrawal: {response.json().get('error', 'Unknown error')}")
        return None
    except Exception as e:
        st.error(f"Error processing withdrawal: {str(e)}")
        return None


def transfer(source_id: int, dest_id: int, amount: float, description: str, transaction_date: str) -> Optional[Dict]:
    """Process transfer."""
    try:
        response = requests.post(
            f"{API_BASE_URL}/transactions/transfer",
            headers=_get_headers(),
            json={
                "source_account_id": source_id,
                "destination_account_id": dest_id,
                "amount": amount,
                "description": description,
                "transaction_date": transaction_date,
            },
            params={"token": st.session_state.token},
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Error processing transfer: {response.json().get('error', 'Unknown error')}")
        return None
    except Exception as e:
        st.error(f"Error processing transfer: {str(e)}")
        return None


def get_transactions(account_id: int, limit: int = 50, offset: int = 0) -> Optional[Dict]:
    """Get transaction history."""
    try:
        response = requests.get(
            f"{API_BASE_URL}/transactions/{account_id}/history",
            headers=_get_headers(),
            params={"token": st.session_state.token, "limit": limit, "offset": offset},
        )
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        st.error(f"Error fetching transactions: {str(e)}")
        return None


def filter_transactions(
    account_id: int,
    transaction_type: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    limit: int = 50,
    offset: int = 0,
) -> Optional[Dict]:
    """Filter transactions."""
    try:
        params = {
            "token": st.session_state.token,
            "limit": limit,
            "offset": offset,
        }
        if transaction_type:
            params["transaction_type"] = transaction_type
        if start_date:
            params["start_date"] = start_date
        if end_date:
            params["end_date"] = end_date
        
        response = requests.get(
            f"{API_BASE_URL}/transactions/{account_id}/filter",
            headers=_get_headers(),
            params=params,
        )
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        st.error(f"Error filtering transactions: {str(e)}")
        return None
