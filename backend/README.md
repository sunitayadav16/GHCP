# NexBank Backend MVP

A FastAPI-based REST API for the NexBank banking application MVP.

## Features

- User registration and authentication with JWT tokens
- Account management (create, view balances)
- Financial transactions:
  - Deposits
  - Withdrawals (with overdraft prevention)
  - Transfers between accounts
- Transaction history with filtering by type and date range
- Input validation with Pydantic
- SQLAlchemy ORM for database operations

## Project Structure

```
backend/
├── app/
│   ├── api/              # API routes (auth, accounts, transactions)
│   ├── models/           # SQLAlchemy database models
│   ├── schemas/          # Pydantic request/response schemas
│   ├── services/         # Business logic layer
│   ├── config.py         # Configuration settings
│   ├── database.py       # Database setup
│   ├── exceptions.py     # Custom exceptions
│   ├── main.py           # FastAPI app
│   ├── security.py       # JWT and password utilities
│   └── __init__.py
├── tests/                # Test files
├── run.py               # Entry point
├── .env                 # Environment variables
└── requirements.txt     # Python dependencies
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements-backend.txt
```

2. Set up environment variables (edit `.env`):
```bash
DATABASE_URL=sqlite:///./nexbank.db
SECRET_KEY=your-secret-key
```

3. Run the application:
```bash
python run.py
```

The API will be available at `http://localhost:8000`

## API Documentation

- Interactive docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get tokens
- `GET /api/auth/me` - Get current user info

### Accounts
- `POST /api/accounts/` - Create a new account
- `GET /api/accounts/list` - List user accounts
- `GET /api/accounts/{id}` - Get account details
- `GET /api/accounts/{id}/balance` - Get account balance

### Transactions
- `POST /api/transactions/deposit` - Deposit funds
- `POST /api/transactions/withdraw` - Withdraw funds
- `POST /api/transactions/transfer` - Transfer between accounts
- `GET /api/transactions/{account_id}/history` - Get transaction history
- `GET /api/transactions/{account_id}/filter` - Filter transactions by type/date

## Database

The MVP uses SQLite for local development. The database is created automatically on first run.

Models:
- **User** - User accounts and credentials
- **Account** - Bank accounts belonging to users
- **Transaction** - All transaction records

## Security

- Password hashing with bcrypt
- JWT token-based authentication
- Input validation with Pydantic
- SQL injection prevention via SQLAlchemy ORM
