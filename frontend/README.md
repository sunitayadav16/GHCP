# NexBank Frontend MVP

A Streamlit-based web interface for the NexBank banking application MVP.

## Features

- **User Authentication** - Login and registration
- **Dashboard** - View accounts and balances at a glance
- **Transactions** - Create deposits, withdrawals, and transfers with a simple form
- **Transaction History** - View and filter all transactions by type and date
- **Financial Reports** - Monthly breakdown of income, expenses, and transfers
- **Responsive Design** - Works on desktop, tablet, and mobile devices

## Project Structure

```
frontend/
├── app.py                  # Main application entry point
├── pages/
│   ├── dashboard.py       # Dashboard page
│   ├── transactions.py    # Transactions page
│   ├── reports.py         # Reports page
│   └── __init__.py
├── utils/
│   ├── api_client.py      # API communication module
│   ├── helpers.py         # Helper functions
│   ├── constants.py       # Constants and configuration
│   └── __init__.py
├── .streamlit/
│   └── config.toml        # Streamlit configuration
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`

## Requirements

- Python 3.9+
- Streamlit 1.28.0+
- Requests 2.31.0+
- Pandas 2.1.1+
- Backend API running on `http://localhost:8000`

## Pages Overview

### Dashboard
- Welcome message
- Account summary cards showing balance and status
- Quick action buttons (Deposit, Withdraw, Transfer)
- Transaction form for creating new transactions
- Recent transactions preview

### Transactions
- Account selector
- Transaction filters (type, date range)
- Transaction history table with pagination
- Monthly summary with totals by type

### Reports
- Account selector
- Month and year selector
- Summary statistics (deposits, withdrawals, transfers, net)
- Transaction breakdown and detailed transaction list

## API Integration

The frontend communicates with the backend via HTTP REST API:
- Base URL: `http://localhost:8000/api`
- Authentication: JWT tokens stored in session state
- All requests include authorization headers

## Custom Styling

The application uses custom CSS for:
- Brand colors (Blue #0066CC, Teal #00A8A8)
- Button styles and hover effects
- Card styling with shadows
- Success/error/warning message styling
- Responsive layout adjustments

## Environment Variables

Create a `.env` file if needed to configure:
```
BACKEND_URL=http://localhost:8000
API_TIMEOUT=30
```

## Color Scheme

- **Primary Blue:** #0066CC (buttons, headers)
- **Secondary Teal:** #00A8A8 (accents)
- **Success Green:** #28A745 (deposits)
- **Warning Orange:** #FFC107 (pending)
- **Error Red:** #DC3545 (withdrawals)
- **Background:** #FFFFFF / #F8F9FA
- **Text:** #212529

## Running the Application

```bash
# From the project root
cd frontend
streamlit run app.py
```

Or from the frontend directory directly:
```bash
streamlit run app.py
```

## Troubleshooting

**Port 8501 is already in use:**
```bash
streamlit run app.py --server.port 8502
```

**Backend connection error:**
- Ensure backend is running on `http://localhost:8000`
- Check that all required endpoints are available
- Verify network connectivity

**Login fails:**
- Ensure backend is accessible
- Check credentials are correct
- Verify JWT token handling in session state

## Features Implemented

✅ Login/Registration with JWT authentication
✅ Account management and balance display
✅ Transaction form (Deposit, Withdrawal, Transfer)
✅ Transaction history with filtering
✅ Monthly financial reports
✅ Responsive design
✅ Custom styling with Streamlit themes
✅ Error handling and user feedback

## Notes

- Frontend uses Streamlit session state for user authentication
- All API calls pass the JWT token for authorization
- Timestamps are formatted as ISO 8601 for backend compatibility
- Amount validation is performed client-side before submission
- Backend handles all business logic and final validation
