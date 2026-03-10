from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import create_access_token, verify_password
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginResponse


@dataclass
class InvalidCredentialsError(Exception):
    message: str = "invalid username or password"

    def __str__(self) -> str:
        return self.message


class AuthService:
    def __init__(self, user_repository: UserRepository | None = None) -> None:
        self.user_repository = user_repository or UserRepository()

    def login(self, db: Session, username: str, password: str) -> LoginResponse:
        user = self.user_repository.get_by_username(db, username)
        if not user or not user.is_active:
            raise InvalidCredentialsError()

        if not verify_password(password, user.password_hash):
            raise InvalidCredentialsError()

        return LoginResponse(
            access_token=create_access_token(user.id, user.username),
            expires_in=settings.access_token_expire_minutes * 60,
        )
