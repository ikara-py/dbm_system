from sqlalchemy.orm import Session
import jwt
from app.modules.auth.service import AuthService
from app.modules.auth.schemas import LoginRequest, TokenResponse, RefreshRequest, AccessTokenResponse
from app.modules.users.repository import UserRepository
from app.modules.users.models import UserStatus
from app.core.security import (
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
)
from app.core.exceptions import (
    InvalidCredentialsException,
    AuthenticationException,
    AuthorizationException,
)


class AuthServiceImpl(AuthService):

    def __init__(self, db: Session):
        self.db = db
        self.user_repository = UserRepository(db)

    def login(self, credentials: LoginRequest) -> TokenResponse:
        user = self.user_repository.get_by_email(credentials.email)

        if not user or not user.password_hash:
            raise InvalidCredentialsException("Invalid email or password")

        if not verify_password(credentials.password, user.password_hash):
            raise InvalidCredentialsException("Invalid email or password")

        if user.status == UserStatus.BLOCKED:
            raise AuthorizationException("Your account is blocked")

        access_token = create_access_token(user.id)
        refresh_token = create_refresh_token(user.id)

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

    def refresh(self, request: RefreshRequest) -> AccessTokenResponse:
        try:
            payload = decode_token(request.refresh_token)

            if payload.get("type") != "refresh":
                raise AuthenticationException("Invalid token type")

            user_id = int(payload["sub"])

        except AuthenticationException:
            raise
        except (jwt.InvalidTokenError, KeyError, ValueError, TypeError):
            raise AuthenticationException("Invalid or expired refresh token")
        user = self.user_repository.get_by_id(user_id)

        if not user:
            raise AuthenticationException("User does not exist")

        if user.status == UserStatus.BLOCKED:
            raise AuthorizationException("Your account is blocked")

        return AccessTokenResponse(
            access_token=create_access_token(user.id)
        )