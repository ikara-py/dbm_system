
import jwt

from fastapi import Depends
# from fastapi.security import OAuth2PasswordBearer
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import decode_token
from app.core.exceptions import AuthenticationException, AuthorizationException
from app.modules.users.models import User, UserStatus
from app.modules.users.repository import UserRepository


bearer_scheme = HTTPBearer()
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    token = credentials.credentials
    try:
        payload = decode_token(token)

        if payload.get("type") != "access":
            raise AuthenticationException("Invalid token type")

        user_id = int(payload["sub"])

        if user_id <= 0:
            raise AuthenticationException("Invalid token")

    except AuthenticationException:
        raise
    except (jwt.InvalidTokenError, KeyError, ValueError, TypeError):
        raise AuthenticationException("Invalid or expired access token")

    user_repository = UserRepository(db)
    user = user_repository.get_by_id(user_id)

    if not user:
        raise AuthenticationException("User does not exist")

    if user.status == UserStatus.BLOCKED:
        raise AuthorizationException("Your account is blocked")

    return user
