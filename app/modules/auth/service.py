from abc import ABC, abstractmethod

from app.modules.auth.schemas import (
    LoginRequest,
    TokenResponse,
    RefreshRequest,
    AccessTokenResponse,
)


class AuthService(ABC):

    @abstractmethod
    def login(self, credentials: LoginRequest) -> TokenResponse:
        pass

    @abstractmethod
    def refresh(self, request: RefreshRequest) -> AccessTokenResponse:
        pass