
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.users.schemas import UserCreate, UserResponse, UserUpdate
from app.modules.users.service_impl import UserServiceImpl

from app.modules.auth.permissions import require_roles
from app.modules.users.models import RoleName

router = APIRouter(
    prefix="/users",
    tags=["Users"],
    # dependencies=[Depends(require_roles(RoleName.ADMIN))],
)


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(RoleName.ADMIN))]
)


def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db),
):
    service = UserServiceImpl(db)
    return service.create_user(user_data)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    dependencies=[Depends(require_roles(RoleName.ADMIN, RoleName.MANAGER))]
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    service = UserServiceImpl(db)
    return service.get_user(user_id)


@router.get("", 
            response_model=list[UserResponse], 
            dependencies=[Depends(require_roles(RoleName.ADMIN, RoleName.MANAGER))])
def get_all_users(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = UserServiceImpl(db)
    return service.get_all_users(skip=skip, limit=limit)


@router.put("/{user_id}", 
            response_model=UserResponse,
            dependencies=[Depends(require_roles(RoleName.ADMIN, RoleName.MANAGER))])
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
):
    service = UserServiceImpl(db)
    return service.update_user(user_id, user_data)


@router.patch("/{user_id}/block", 
              response_model=UserResponse,
              dependencies=[Depends(require_roles(RoleName.ADMIN))])
def block_user(user_id: int, db: Session = Depends(get_db)):
    service = UserServiceImpl(db)
    return service.block_user(user_id)

@router.patch("/{user_id}/unblock", 
              response_model=UserResponse,
              dependencies=[Depends(require_roles(RoleName.ADMIN))])
def unblock_user(user_id: int, db: Session = Depends(get_db)):
    service = UserServiceImpl(db)
    return service.unblock_user(user_id)