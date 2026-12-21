
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.accounts.schemas import (
    AccountCreate,
    AccountResponse,
    AccountStatusUpdate,
)
from app.modules.accounts.service_impl import AccountServiceImpl


router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"],
)


@router.post(
    "",
    response_model=AccountResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_account(
    account_data: AccountCreate,
    db: Session = Depends(get_db),
):
    service = AccountServiceImpl(db)
    return service.create_account(account_data)


@router.get("/{account_id}", response_model=AccountResponse)
def get_account(
    account_id: int,
    db: Session = Depends(get_db),
):
    service = AccountServiceImpl(db)
    return service.get_account(account_id)


@router.get("", response_model=list[AccountResponse])
def get_all_accounts(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = AccountServiceImpl(db)
    return service.get_all_accounts(skip, limit)


@router.get(
    "/clients/{user_id}",
    response_model=list[AccountResponse],
)
def get_user_accounts(
    user_id: int,
    db: Session = Depends(get_db),
):
    service = AccountServiceImpl(db)
    return service.get_user_accounts(user_id)


@router.patch(
    "/{account_id}/status",
    response_model=AccountResponse,
)
def update_account_status(
    account_id: int,
    status_data: AccountStatusUpdate,
    db: Session = Depends(get_db),
):
    service = AccountServiceImpl(db)
    return service.update_account_status(account_id, status_data)
