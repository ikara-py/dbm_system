from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.auth.schemas import MeResponse, LoginRequest, TokenResponse, RefreshRequest, AccessTokenResponse
from app.modules.auth.service_impl import AuthServiceImpl
from app.modules.auth.dependencies import get_current_user
from app.modules.users.models import User

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post("/login", response_model=TokenResponse)
def login(
    credentials: LoginRequest,
    db: Session = Depends(get_db),
):
    service = AuthServiceImpl(db)
    return service.login(credentials)


@router.post("/refresh", response_model=AccessTokenResponse)
def refresh(
    request: RefreshRequest,
    db: Session = Depends(get_db),
):
    service = AuthServiceImpl(db)
    return service.refresh(request)

@router.get("/me", response_model=MeResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user),
):
    return {
        "id": current_user.id,
        "first_name": current_user.first_name,
        "last_name": current_user.last_name,
        "email": current_user.email,
        "status": current_user.status,
        "role": current_user.role.name,
        "accounts": current_user.accounts,
    }