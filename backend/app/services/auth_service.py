"""Authentication service."""
from sqlalchemy.orm import Session
from app.models import User
from app.schemas.user import UserCreate, UserLogin
from app.security import hash_password, verify_password, create_tokens
from app.exceptions import InvalidCredentialsError, DuplicateEmailError, UserNotFoundError


class AuthService:
    """Service for authentication operations."""

    @staticmethod
    def register(db: Session, user_data: UserCreate) -> dict:
        """Register a new user."""
        # Check if email already exists
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise DuplicateEmailError()

        # Create new user
        new_user = User(
            email=user_data.email,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            password_hash=hash_password(user_data.password),
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        # Create tokens
        tokens = create_tokens(new_user.user_id)

        return {
            "user_id": new_user.user_id,
            "email": new_user.email,
            "first_name": new_user.first_name,
            "last_name": new_user.last_name,
            **tokens,
        }

    @staticmethod
    def login(db: Session, credentials: UserLogin) -> dict:
        """Login user and return tokens."""
        # Find user by email
        user = db.query(User).filter(User.email == credentials.email).first()
        if not user:
            raise InvalidCredentialsError()

        # Verify password
        if not verify_password(credentials.password, user.password_hash):
            raise InvalidCredentialsError()

        # Create tokens
        tokens = create_tokens(user.user_id)

        return {
            "user_id": user.user_id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            **tokens,
        }

    @staticmethod
    def get_user(db: Session, user_id: int) -> User:
        """Get user by ID."""
        user = db.query(User).filter(User.user_id == user_id).first()
        if not user:
            raise UserNotFoundError()
        return user
