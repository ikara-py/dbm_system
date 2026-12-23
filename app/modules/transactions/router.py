from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.auth.permissions import require_roles
from app.modules.users.models import User, RoleName
from app.modules.transactions.schemas import DepositCreate, DepositResponse
from app.modules.transactions.service_impl import TransactionServiceImpl


router = APIRouter(prefix="/transactions", 
                   tags=["Transactions"])


@router.post(
    "/deposits",
    response_model=DepositResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_deposit(
    deposit_data: DepositCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(RoleName.CLIENT)),
):
    service = TransactionServiceImpl(db)
    return service.create_deposit(deposit_data, current_user.id)