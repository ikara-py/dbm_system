from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.auth.schemas import LoginRequest, TokenResponse, RefreshRequest, AccessTokenResponse
from app.modules.auth.service_impl import AuthServiceImpl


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