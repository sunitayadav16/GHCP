"""Exceptions for the application."""


class NexBankException(Exception):
    """Base exception for NexBank application."""

    def __init__(self, message: str, error_code: str = "INTERNAL_ERROR"):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class ValidationError(NexBankException):
    """Raised when validation fails."""

    def __init__(self, message: str, error_code: str = "VALIDATION_ERROR"):
        super().__init__(message, error_code)


class InsufficientFundsError(NexBankException):
    """Raised when account has insufficient funds."""

    def __init__(self, message: str = "Insufficient funds for this transaction"):
        super().__init__(message, "INSUFFICIENT_FUNDS")


class AccountNotFoundError(NexBankException):
    """Raised when account is not found."""

    def __init__(self, message: str = "Account not found"):
        super().__init__(message, "ACCOUNT_NOT_FOUND")


class UserNotFoundError(NexBankException):
    """Raised when user is not found."""

    def __init__(self, message: str = "User not found"):
        super().__init__(message, "USER_NOT_FOUND")


class InvalidCredentialsError(NexBankException):
    """Raised when credentials are invalid."""

    def __init__(self, message: str = "Invalid email or password"):
        super().__init__(message, "INVALID_CREDENTIALS")


class DuplicateEmailError(NexBankException):
    """Raised when email already exists."""

    def __init__(self, message: str = "Email already registered"):
        super().__init__(message, "DUPLICATE_EMAIL")


class SelfTransferError(NexBankException):
    """Raised when trying to transfer to the same account."""

    def __init__(
        self, message: str = "Cannot transfer to the same account"
    ):
        super().__init__(message, "SELF_TRANSFER_ERROR")
