"""Constants for the frontend."""

# Transaction types
TRANSACTION_TYPES = ["All", "Deposit", "Withdrawal", "Transfer"]

# Account types
ACCOUNT_TYPES = ["Savings", "Checking", "Money Market"]

# Date format
DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

# Pagination
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 100

# API endpoints
API_BASE_URL = "http://localhost:8000"

# Timeouts
API_TIMEOUT = 30

# Messages
MSG_DEPOSIT_SUCCESS = "✅ Deposit successful!"
MSG_WITHDRAWAL_SUCCESS = "✅ Withdrawal successful!"
MSG_TRANSFER_SUCCESS = "✅ Transfer successful!"
MSG_ERROR_INSUFFICIENT_FUNDS = "❌ Insufficient funds for this transaction"
MSG_ERROR_ACCOUNT_NOT_FOUND = "❌ Account not found"
MSG_ERROR_INVALID_AMOUNT = "❌ Invalid amount. Please enter a value between $0.01 and $1,000,000.00"
