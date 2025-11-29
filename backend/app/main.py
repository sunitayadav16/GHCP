"""FastAPI application initialization and configuration."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.config import get_settings
from app.database import create_all_tables
from app.api import auth, accounts, transactions
from app.exceptions import NexBankException

settings = get_settings()

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="NexBank - Banking Application API",
    docs_url="/docs",
    openapi_url="/openapi.json",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers
@app.exception_handler(NexBankException)
async def nexbank_exception_handler(request, exc: NexBankException):
    """Handle NexBank exceptions."""
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "error": exc.message,
            "error_code": exc.error_code,
        },
    )


# Include routers
app.include_router(auth.router)
app.include_router(accounts.router)
app.include_router(transactions.router)


# Health check endpoint
@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "app": settings.APP_NAME}


# Root endpoint
@app.get("/")
def root():
    """Root endpoint."""
    return {
        "message": "Welcome to NexBank API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
    }


# Create tables on startup
@app.on_event("startup")
def startup_event():
    """Run on application startup."""
    create_all_tables()
    print(f"✅ {settings.APP_NAME} v{settings.APP_VERSION} started")
    print("📚 Documentation available at: http://localhost:8000/docs")


@app.on_event("shutdown")
def shutdown_event():
    """Run on application shutdown."""
    print(f"👋 {settings.APP_NAME} stopped")
