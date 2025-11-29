# Architecture Specification Document
## NexBank - Next Generation Banking Application

**Document Version:** 1.0  
**Date Created:** November 19, 2025  
**Status:** Draft

---

## 1. Technology Stack

### Frontend
- **Framework:** Streamlit (Python-based UI framework)
- **Language:** Python 3.9+
- **HTTP Client:** requests library
- **Data Processing:** pandas, numpy

### Backend
- **Framework:** FastAPI (modern, fast web framework)
- **Language:** Python 3.9+
- **Server:** Uvicorn (ASGI server)
- **API Architecture:** RESTful API

### Database
- **DBMS:** MySQL 8.0+
- **ORM:** SQLAlchemy
- **Migration Tool:** Alembic

### Core Dependencies
- **Authentication:** Python-jose, passlib (for JWT & password hashing)
- **Validation:** Pydantic
- **Database Driver:** PyMySQL or mysql-connector-python
- **Utilities:** python-dotenv (for environment variables)

---

## 2. System Architecture

### 2.1 High-Level Architecture Diagram

```mermaid
graph TB
    Client[Streamlit Frontend<br/>Local Client]
    FastAPI[FastAPI Backend<br/>REST API Server]
    MySQL[(MySQL Database<br/>Local Instance)]
    
    Client -->|HTTP Requests<br/>Port 8501| FastAPI
    FastAPI -->|SQL Queries<br/>Port 3306| MySQL
    
    style Client fill:#4A90E2,color:#fff
    style FastAPI fill:#00C9A7,color:#fff
    style MySQL fill:#FF6B6B,color:#fff
```

---

## 3. Component Architecture

### 3.1 System Components Diagram

```mermaid
graph LR
    subgraph Frontend["📱 Streamlit Frontend"]
        A1["Dashboard Page"]
        A2["Transactions Page"]
        A3["Reports Page"]
        A4["Settings Page"]
    end
    
    subgraph Backend["⚙️ FastAPI Backend"]
        B1["API Routes"]
        B2["Business Logic"]
        B3["Data Validation"]
        B4["Authentication"]
    end
    
    subgraph Database["🗄️ MySQL Database"]
        D1["users table"]
        D2["accounts table"]
        D3["transactions table"]
    end
    
    A1 --> B1
    A2 --> B1
    A3 --> B1
    A4 --> B1
    
    B1 --> B2
    B2 --> B3
    B3 --> B4
    B4 --> D1
    B4 --> D2
    B4 --> D3
    
    style Frontend fill:#E8F4F8
    style Backend fill:#E8F8E8
    style Database fill:#F8E8E8
```

---

## 4. API Architecture

### 4.1 API Endpoints Structure

```mermaid
graph TB
    API["FastAPI Application<br/>Base URL: http://localhost:8000"]
    
    AUTH["🔐 Auth Endpoints<br/>/api/auth"]
    ACCOUNTS["👤 Account Endpoints<br/>/api/accounts"]
    TRANSACTIONS["💳 Transaction Endpoints<br/>/api/transactions"]
    USERS["👥 User Endpoints<br/>/api/users"]
    
    AUTH1["POST /register<br/>POST /login<br/>POST /logout"]
    AUTH2["GET /me<br/>POST /refresh-token"]
    
    ACC1["GET /list<br/>GET /{id}<br/>GET /{id}/balance"]
    
    TXN1["POST /create<br/>GET /history<br/>GET /filter"]
    TXN2["GET /{id}<br/>POST /validate"]
    
    USER1["GET /profile<br/>PUT /update<br/>GET /settings"]
    
    API --> AUTH
    API --> ACCOUNTS
    API --> TRANSACTIONS
    API --> USERS
    
    AUTH --> AUTH1
    AUTH --> AUTH2
    ACCOUNTS --> ACC1
    TRANSACTIONS --> TXN1
    TRANSACTIONS --> TXN2
    USERS --> USER1
    
    style API fill:#00C9A7,color:#fff
    style AUTH fill:#4A90E2,color:#fff
    style ACCOUNTS fill:#4A90E2,color:#fff
    style TRANSACTIONS fill:#4A90E2,color:#fff
    style USERS fill:#4A90E2,color:#fff
```

---

## 5. Data Flow Diagrams

### 5.1 Deposit Transaction Flow

```mermaid
graph LR
    A["User submits<br/>Deposit Form"]
    B["Streamlit Client<br/>Validates Input"]
    C["Send POST Request<br/>/api/transactions/create"]
    D["FastAPI Validates<br/>Amount & Account"]
    E["Business Logic<br/>Processes Deposit"]
    F["Update Database<br/>Account Balance<br/>+ Add Transaction Record"]
    G["Return Success<br/>Response with<br/>Transaction ID"]
    H["Display Confirmation<br/>to User"]
    
    A --> B --> C --> D --> E --> F --> G --> H
    
    style A fill:#E8F4F8
    style B fill:#E8F4F8
    style C fill:#FFD700
    style D fill:#E8F8E8
    style E fill:#E8F8E8
    style F fill:#F8E8E8
    style G fill:#E8F8E8
    style H fill:#E8F4F8
```

### 5.2 Transfer Transaction Flow

```mermaid
graph LR
    A["User Initiates<br/>Transfer"]
    B["Validate Source<br/>Account Balance"]
    C["Check Destination<br/>Account Exists"]
    D["Verify Source ≠<br/>Destination"]
    E["Begin Transaction"]
    F["Debit Source<br/>Account"]
    G["Credit Destination<br/>Account"]
    H["Create Transaction<br/>Record"]
    I["Commit & Return<br/>Success"]
    
    A --> B
    B -->|Insufficient Funds| FAIL1["Return Error"]
    B -->|Success| C
    C -->|Account Not Found| FAIL2["Return Error"]
    C -->|Success| D
    D -->|Same Account| FAIL3["Return Error"]
    D -->|Different| E
    E --> F --> G --> H --> I
    
    style A fill:#E8F4F8
    style B fill:#E8F8E8
    style C fill:#E8F8E8
    style D fill:#E8F8E8
    style E fill:#E8F8E8
    style F fill:#F8E8E8
    style G fill:#F8E8E8
    style H fill:#F8E8E8
    style I fill:#E8F8E8
    style FAIL1 fill:#FFB3BA
    style FAIL2 fill:#FFB3BA
    style FAIL3 fill:#FFB3BA
```

---

## 6. Database Schema

### 6.1 Database Structure Diagram

```mermaid
erDiagram
    USERS ||--o{ ACCOUNTS : "has"
    ACCOUNTS ||--o{ TRANSACTIONS : "source"
    ACCOUNTS ||--o{ TRANSACTIONS : "destination"
    
    USERS {
        int user_id PK
        string email UK
        string password_hash
        string first_name
        string last_name
        datetime created_date
        datetime last_login
        boolean is_active
    }
    
    ACCOUNTS {
        int account_id PK
        int user_id FK
        string account_number UK
        string account_type
        decimal balance
        string status
        datetime created_date
        datetime last_modified_date
    }
    
    TRANSACTIONS {
        int transaction_id PK
        int source_account_id FK
        int destination_account_id FK
        string transaction_type
        decimal amount
        string description
        datetime transaction_date
        datetime created_date
        string status
    }
```

---

## 7. Project Directory Structure

```
NexBank/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                    # FastAPI app initialization
│   │   ├── config.py                  # Configuration settings
│   │   ├── database.py                # Database connection & setup
│   │   ├── security.py                # JWT & password utilities
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── user.py               # User SQLAlchemy model
│   │   │   ├── account.py            # Account SQLAlchemy model
│   │   │   └── transaction.py        # Transaction SQLAlchemy model
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── user.py               # Pydantic schemas for users
│   │   │   ├── account.py            # Pydantic schemas for accounts
│   │   │   └── transaction.py        # Pydantic schemas for transactions
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── routes.py             # Main API routes
│   │   │   ├── auth.py               # Authentication endpoints
│   │   │   ├── accounts.py           # Account endpoints
│   │   │   ├── transactions.py       # Transaction endpoints
│   │   │   └── users.py              # User endpoints
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py       # Authentication logic
│   │   │   ├── account_service.py    # Account business logic
│   │   │   └── transaction_service.py # Transaction business logic
│   │   └── exceptions.py              # Custom exceptions
│   ├── requirements.txt
│   ├── .env.example
│   └── run.py                         # Entry point
│
├── frontend/
│   ├── app.py                        # Main Streamlit app
│   ├── pages/
│   │   ├── 01_Dashboard.py
│   │   ├── 02_Transactions.py
│   │   ├── 03_Reports.py
│   │   └── 04_Settings.py
│   ├── components/
│   │   ├── __init__.py
│   │   ├── account_cards.py
│   │   ├── transaction_form.py
│   │   ├── transaction_table.py
│   │   └── charts.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── api_client.py            # HTTP requests to backend
│   │   ├── helpers.py               # Utility functions
│   │   └── constants.py             # Constants & configuration
│   ├── requirements.txt
│   └── .streamlit/
│       └── config.toml              # Streamlit configuration
│
├── docs/
│   ├── BRD.md                       # Business Requirements
│   └── ARCHITECTURE.md              # This file
│
├── .gitignore
└── README.md
```

---

## 8. Data Layer Architecture

### 8.1 Database Operations Flow

```mermaid
graph TB
    A["FastAPI Route Handler"]
    B["Service Layer<br/>Business Logic"]
    C["SQLAlchemy ORM"]
    D["Database Connection<br/>Session"]
    E["MySQL Database"]
    
    A -->|Calls| B
    B -->|Uses| C
    C -->|Manages| D
    D -->|Executes Queries| E
    E -->|Returns Data| D
    D -->|Returns Objects| C
    C -->|Returns Results| B
    B -->|Returns Response| A
    
    style A fill:#E8F4F8
    style B fill:#E8F8E8
    style C fill:#FFF8E8
    style D fill:#F8E8E8
    style E fill:#FF6B6B,color:#fff
```

---

## 9. Authentication & Security Flow

### 9.1 User Authentication Flow

```mermaid
graph LR
    A["User Login<br/>Streamlit Form"]
    B["POST /api/auth/login<br/>with credentials"]
    C["FastAPI validates<br/>credentials"]
    D["Check user exists<br/>in database"]
    E["Verify password<br/>hash"]
    F["Generate JWT Token"]
    G["Return access_token<br/>& refresh_token"]
    H["Store tokens in<br/>Streamlit session"]
    I["Authenticated User"]
    
    A --> B --> C --> D
    D -->|Not Found| FAIL["Return 401<br/>Unauthorized"]
    D -->|Found| E
    E -->|Invalid| FAIL
    E -->|Valid| F --> G --> H --> I
    
    style A fill:#E8F4F8
    style B fill:#FFD700
    style C fill:#E8F8E8
    style D fill:#E8F8E8
    style E fill:#E8F8E8
    style F fill:#E8F8E8
    style G fill:#E8F8E8
    style H fill:#E8F4F8
    style I fill:#90EE90,color:#000
    style FAIL fill:#FFB3BA
```

---

## 10. Error Handling Architecture

```mermaid
graph TB
    A["API Request Received"]
    B{Validation<br/>Successful?}
    C{Business Logic<br/>Successful?}
    D["200 OK<br/>Success Response"]
    E["400 Bad Request<br/>Validation Error"]
    F["422 Unprocessable Entity<br/>Schema Error"]
    G["409 Conflict<br/>Business Logic Error<br/>e.g., Insufficient Funds"]
    H["500 Internal Server Error<br/>Unexpected Error"]
    
    A --> B
    B -->|No| E
    B -->|Yes| F
    F -->|Schema Valid| C
    F -->|Schema Invalid| F
    C -->|Yes| D
    C -->|No| G
    
    style A fill:#E8F4F8
    style B fill:#FFD700
    style C fill:#FFD700
    style D fill:#90EE90,color:#000
    style E fill:#FFB3BA
    style F fill:#FFB3BA
    style G fill:#FFB3BA
    style H fill:#FFB3BA
```

---

## 11. Deployment Architecture (Local Development)

### 11.1 Local Deployment Setup

```mermaid
graph TB
    DEV["Developer Machine<br/>Windows/Mac/Linux"]
    
    subgraph Components
        MYSQL["MySQL Database<br/>Port: 3306<br/>Local Instance"]
        FASTAPI["FastAPI Backend<br/>Port: 8000<br/>Uvicorn Server"]
        STREAMLIT["Streamlit Frontend<br/>Port: 8501<br/>Dev Server"]
    end
    
    DEV -->|Runs| MYSQL
    DEV -->|Runs| FASTAPI
    DEV -->|Runs| STREAMLIT
    
    FASTAPI -->|Connects to| MYSQL
    STREAMLIT -->|Calls| FASTAPI
    
    style DEV fill:#E8F4F8
    style MYSQL fill:#FF6B6B,color:#fff
    style FASTAPI fill:#00C9A7,color:#fff
    style STREAMLIT fill:#4A90E2,color:#fff
```

---

## 12. Key Design Principles

### 12.1 Architecture Design
- **Separation of Concerns:** Frontend, Backend, and Database are independent
- **Layered Architecture:** Controllers → Services → Models → Database
- **RESTful API:** Stateless, predictable endpoints
- **Minimal Dependencies:** Only essential libraries to keep it lightweight
- **Single Responsibility:** Each component has one clear purpose

### 12.2 Code Organization
- **Frontend:** Streamlit pages and components
- **Backend:** FastAPI routes, services, and models
- **Database:** SQLAlchemy ORM for abstraction

### 12.3 Communication Protocol
- **Frontend ↔ Backend:** HTTP REST API with JSON payloads
- **Backend ↔ Database:** SQL queries via SQLAlchemy ORM

---

## 13. Dependencies Overview

### 13.1 Core Dependencies

**Backend (FastAPI)**
```
fastapi==0.104.1
uvicorn==0.24.0
sqlalchemy==2.0.23
pydantic==2.5.0
python-jose==3.3.0
passlib==1.7.4
PyMySQL==1.1.0
python-dotenv==1.0.0
```

**Frontend (Streamlit)**
```
streamlit==1.28.0
requests==2.31.0
pandas==2.1.1
numpy==1.26.2
```

---

## 14. Performance Considerations

### 14.1 Optimization Strategies
- **Database Indexing:** Indexes on user_id, account_id, transaction_date
- **Query Optimization:** Use WHERE clauses to filter at database level
- **Pagination:** Limit transaction history to 50 records per page
- **Connection Pooling:** Reuse database connections in FastAPI
- **Caching:** Cache user session and account data in Streamlit

### 14.2 Scalability Notes
- Current architecture supports single local deployment
- Can be extended to multiple backend instances with load balancer
- Database can be optimized with read replicas for reporting

---

## 15. Security Considerations

### 15.1 Authentication & Authorization
- JWT tokens for API authentication
- Password hashing using bcrypt
- Token expiration and refresh mechanism
- Protected endpoints with authentication middleware

### 15.2 Data Protection
- Environment variables for sensitive configuration
- Input validation on all API endpoints
- SQL injection prevention via SQLAlchemy ORM
- HTTPS ready (use proxy for production)

### 15.3 Session Management
- Streamlit session state for user authentication
- Token storage in secure session
- Logout clears tokens

---

## 16. Development Workflow

### 16.1 Local Development Setup

```mermaid
graph LR
    A["1. Clone Repository"]
    B["2. Install Dependencies<br/>Backend & Frontend"]
    C["3. Setup MySQL<br/>Create Database"]
    D["4. Configure .env<br/>Database Credentials"]
    E["5. Run Migrations<br/>Create Tables"]
    F["6. Start FastAPI<br/>Backend Server"]
    G["7. Start Streamlit<br/>Frontend"]
    H["8. Access Application<br/>localhost:8501"]
    
    A --> B --> C --> D --> E --> F --> G --> H
    
    style A fill:#FFD700
    style B fill:#FFD700
    style C fill:#FFD700
    style D fill:#FFD700
    style E fill:#FFD700
    style F fill:#00C9A7,color:#fff
    style G fill:#4A90E2,color:#fff
    style H fill:#90EE90,color:#000
```

---

## 17. API Response Format

### 17.1 Standard Response Structure

**Success Response (200 OK)**
```json
{
  "success": true,
  "data": {
    "account_id": 1,
    "balance": 5000.50,
    "account_type": "Savings"
  },
  "message": "Operation successful"
}
```

**Error Response (4xx/5xx)**
```json
{
  "success": false,
  "error": "Insufficient funds",
  "error_code": "INSUFFICIENT_FUNDS",
  "details": "Account balance is less than requested withdrawal amount"
}
```

---

## 18. Future Architecture Enhancements

- Microservices architecture for independent scaling
- Message queue (RabbitMQ) for asynchronous operations
- Caching layer (Redis) for session and data caching
- API Gateway for routing and rate limiting
- Monitoring and logging services
- CI/CD pipeline for automated testing and deployment
- Containerization for consistent deployments

---

**End of Document**
