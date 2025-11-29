# NexBank MVP - Quick Start Guide

## Overview

NexBank is a complete banking application with:
- **Backend:** FastAPI REST API with full transaction management
- **Frontend:** Streamlit web interface for user interaction
- **Database:** SQLite for development (MySQL compatible)

## Prerequisites

- Python 3.10+
- pip (Python package manager)

## Installation & Setup

### Step 1: Install Backend Dependencies

```bash
cd d:\GHCP
pip install -r requirements-backend.txt
```

### Step 2: Install Frontend Dependencies

```bash
cd d:\GHCP
pip install -r requirements-frontend.txt
```

### Step 3: Verify Installation

```bash
python --version  # Should be 3.10+
pip list | grep fastapi  # Should show fastapi
pip list | grep streamlit  # Should show streamlit
```

## Running the Application

### Terminal 1: Start the Backend

```bash
cd d:\GHCP\backend
python run.py
```

**Expected output:**
```
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
✅ NexBank API v1.0.0 started
📚 Documentation available at: http://localhost:8000/docs
```

Backend API is now running on: **http://localhost:8000**

### Terminal 2: Start the Frontend

```bash
cd d:\GHCP\frontend
streamlit run app.py
```

**Expected output:**
```
You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Frontend is now running on: **http://localhost:8501**

## First Time Usage

### 1. Register a New Account

1. Open http://localhost:8501 in your browser
2. Click the "Register" tab
3. Enter:
   - Email: `user@example.com`
   - First Name: `John`
   - Last Name: `Doe`
   - Password: `password123` (minimum 8 characters)
4. Click "Register"

### 2. Auto-Create an Account

The system will automatically log you in and redirect to the dashboard.

### 3. Create Your First Account

On the Dashboard:
1. The system should have created a sample account
2. You'll see your account balance displayed

### 4. Create Your First Transaction

1. In the "New Transaction" form:
   - Type: Select "Deposit"
   - Account: Select your account
   - Amount: Enter `100.00`
   - Date: Select today
   - Description: Enter "Initial deposit"
2. Click "Submit"
3. You should see ✅ "Deposit successful!"

### 5. View Transactions

1. Navigate to "Transactions" page (sidebar)
2. Select your account
3. View your transaction in the table

### 6. View Reports

1. Navigate to "Reports" page
2. Select your account
3. Select the current month/year
4. View your financial summary

## Project Structure

```
d:\GHCP\
├── backend/                    # FastAPI backend
│   ├── app/                   # Application code
│   │   ├── api/              # REST endpoints
│   │   ├── models/           # Database models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic
│   │   ├── config.py         # Configuration
│   │   ├── database.py       # Database setup
│   │   ├── main.py           # FastAPI app
│   │   └── security.py       # JWT & auth
│   ├── tests/                 # Unit tests
│   ├── run.py                 # Entry point
│   └── requirements-backend.txt
│
├── frontend/                   # Streamlit frontend
│   ├── app.py                 # Main app
│   ├── pages/                 # Page modules
│   ├── utils/                 # Utilities
│   ├── .streamlit/            # Streamlit config
│   └── requirements.txt
│
├── docs/                       # Documentation
│   ├── BRD.md                # Business requirements
│   ├── ARCHITECTURE.md        # Architecture design
│   └── UI_DESIGN.md           # UI specifications
│
├── requirements-backend.txt    # Backend deps
├── requirements-tests.txt      # Test deps
└── .github/
    └── copilot-instructions.md  # AI instructions
```

## Testing the API (Optional)

Access the interactive API documentation:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Common Operations

### Create Another Account

In Dashboard → "Quick Actions" section (if implemented)

### Withdraw Money

1. Dashboard → Transaction Form
2. Type: "Withdrawal"
3. Enter amount and submit

### Transfer Between Accounts

1. Dashboard → Transaction Form
2. Type: "Transfer"
3. Select source and destination accounts
4. Enter amount and submit

### View Filtered Transactions

1. Go to "Transactions" page
2. Set filters (type, date range)
3. Click "Apply Filters"

## Troubleshooting

### Backend Won't Start

**Error:** `Port 8000 already in use`
```bash
# Use a different port
# Edit backend/app/main.py and change port to 8001
```

**Error:** `Module not found`
```bash
# Reinstall dependencies
pip install -r requirements-backend.txt --force-reinstall
```

### Frontend Won't Connect

**Error:** `Failed to load accounts`
- Ensure backend is running on http://localhost:8000
- Check network connectivity
- Verify no firewall blocking port 8000

**Error:** `Connection refused`
- Start the backend first
- Wait 5 seconds for backend to fully start
- Refresh the frontend page

### Login Issues

**Error:** `Invalid email or password`
- Double-check credentials
- Email is case-insensitive
- Password is case-sensitive
- Ensure backend is running

## Key Features

✅ **User Authentication** - Secure JWT-based login
✅ **Account Management** - Create and manage multiple accounts
✅ **Deposits** - Add funds to accounts
✅ **Withdrawals** - Remove funds with overdraft protection
✅ **Transfers** - Move money between your accounts
✅ **Transaction History** - View all transactions with filtering
✅ **Financial Reports** - Monthly summaries and analytics
✅ **Input Validation** - Client and server-side validation
✅ **Error Handling** - User-friendly error messages
✅ **Responsive Design** - Works on desktop, tablet, mobile

## API Reference

### Base URL
```
http://localhost:8000/api
```

### Example: Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}'
```

### Example: Get Accounts
```bash
curl -X GET "http://localhost:8000/api/accounts/list" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## Performance Tips

1. **Optimize Database:** Backend uses SQLite for development
   - Consider MySQL for production
   
2. **Frontend Caching:** Streamlit caches results between reruns
   - Reduces API calls
   
3. **Pagination:** Transaction history uses pagination (50 per page)
   - Improves performance with large datasets

## Next Steps

### Development
- [ ] Run backend tests: `pytest backend/tests/ -v`
- [ ] Test API endpoints with Swagger UI
- [ ] Create integration tests
- [ ] Add more transaction types

### Deployment
- [ ] Switch to MySQL database
- [ ] Set up environment variables (.env)
- [ ] Configure CORS for production
- [ ] Add HTTPS support
- [ ] Deploy to cloud platform (AWS, Azure, GCP)

### Enhancement
- [ ] Add charts to reports
- [ ] Implement 2FA authentication
- [ ] Add bill payment feature
- [ ] Create mobile app version
- [ ] Add budget tracking

## Documentation

- **Backend:** `backend/README.md`
- **Frontend:** `frontend/README.md`
- **Architecture:** `docs/ARCHITECTURE.md`
- **UI Design:** `docs/UI_DESIGN.md`
- **Business Requirements:** `docs/BRD.md`

## Support

For issues or questions:
1. Check the relevant README files
2. Review API documentation: http://localhost:8000/docs
3. Check browser console for errors
4. Verify both backend and frontend are running

## License

This project is for educational purposes.

---

**Happy Banking! 🏦**
