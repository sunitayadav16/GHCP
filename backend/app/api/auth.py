"""Authentication API routes."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserCreate, UserLogin, TokenResponse, UserResponse
from app.services.auth_service import AuthService
from app.security import verify_token
from app.exceptions import NexBankException

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=TokenResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    try:
        result = AuthService.register(db, user_data)
        return TokenResponse(
            access_token=result["access_token"],
            refresh_token=result["refresh_token"],
            expires_in=result["expires_in"],
        )
    except NexBankException as e:
        raise HTTPException(status_code=400, detail=e.message)


@router.post("/login", response_model=TokenResponse)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """Login user and return tokens."""
    try:
        result = AuthService.login(db, credentials)
        return TokenResponse(
            access_token=result["access_token"],
            refresh_token=result["refresh_token"],
            expires_in=result["expires_in"],
        )
    except NexBankException as e:
        raise HTTPException(status_code=401, detail=e.message)


@router.get("/me", response_model=UserResponse)
def get_current_user(
    token: str, db: Session = Depends(get_db)
):
    """Get current user information."""
    try:
        payload = verify_token(token)
        user_id = int(payload.get("sub"))
        user = AuthService.get_user(db, user_id)
        return user
    except NexBankException as e:
        raise HTTPException(status_code=401, detail=e.message)
