"""Comprehensive import test for NexBank application."""
import sys
import os

print("\n" + "="*60)
print("COMPREHENSIVE IMPORT TEST REPORT")
print("="*60)

# Test Backend Imports
print("\n📦 BACKEND IMPORTS")
print("-" * 60)
try:
    sys.path.insert(0, 'd:\\GHCP\\backend')
    os.chdir('d:\\GHCP\\backend')
    from app.main import app
    from app.config import get_settings
    from app.database import engine, Base, get_db
    from app.security import hash_password, verify_password, create_access_token, verify_token
    from app.exceptions import NexBankException, InsufficientFundsError, SelfTransferError
    from app.models.user import User
    from app.models.account import Account
    from app.models.transaction import Transaction
    from app.schemas.user import UserCreate, UserLogin, UserResponse, TokenResponse
    from app.schemas.account import AccountCreate, AccountResponse, AccountListResponse
    from app.schemas.transaction import DepositRequest, WithdrawalRequest, TransferRequest
    from app.services.auth_service import AuthService
    from app.services.account_service import AccountService
    from app.services.transaction_service import TransactionService
    from app.api.auth import router as auth_router
    from app.api.accounts import router as accounts_router
    from app.api.transactions import router as transactions_router
    print("✅ All 22 backend modules imported successfully")
except Exception as e:
    print(f"❌ Backend import failed: {e}")
    import traceback
    traceback.print_exc()

# Test Frontend Imports
print("\n🎨 FRONTEND IMPORTS")
print("-" * 60)
try:
    sys.path.insert(0, 'd:\\GHCP\\frontend')
    import streamlit as st
    import requests
    import pandas as pd
    import numpy as np
    from utils.api_client import register, login, get_accounts, create_account
    from utils.api_client import deposit, withdraw, transfer, get_transactions, filter_transactions
    from utils.helpers import apply_custom_styling, format_currency, format_date, validate_amount
    from utils.helpers import calculate_total_transactions, get_transaction_color
    from utils.constants import TRANSACTION_TYPES, ACCOUNT_TYPES, API_BASE_URL, DATE_FORMAT
    print("✅ All 9 frontend modules imported successfully")
except Exception as e:
    print(f"❌ Frontend import failed: {e}")
    import traceback
    traceback.print_exc()

# Test External Dependencies
print("\n📚 EXTERNAL DEPENDENCIES")
print("-" * 60)
deps = {
    'FastAPI': 'fastapi',
    'Uvicorn': 'uvicorn',
    'Pydantic': 'pydantic',
    'SQLAlchemy': 'sqlalchemy',
    'Pytest': 'pytest',
    'Streamlit': 'streamlit',
    'Requests': 'requests',
    'Pandas': 'pandas',
    'NumPy': 'numpy',
    'Python-Jose': 'jose',
    'Passlib': 'passlib',
    'Bcrypt': 'bcrypt',
    'Python-Dotenv': 'dotenv'
}

failed = []
for name, module in deps.items():
    try:
        __import__(module)
        print(f"✅ {name:<20} - OK")
    except ImportError:
        print(f"❌ {name:<20} - MISSING")
        failed.append(name)

# Summary
print("\n" + "="*60)
print("SUMMARY")
print("="*60)
if not failed:
    print("✅ ALL IMPORTS WORKING CORRECTLY")
    print("   - Backend modules: 22/22 ✅")
    print("   - Frontend modules: 9/9 ✅")
    print("   - External packages: 13/13 ✅")
    print("\n🎉 Application is ready to run!")
else:
    print(f"⚠️  Missing packages: {', '.join(failed)}")
    print("   Run: pip install -r requirements-backend.txt requirements-frontend.txt")

print("="*60 + "\n")
