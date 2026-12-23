from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.assignments.schemas import AssignmentCreate, AssignmentResponse
from app.modules.assignments.service_impl import AssignmentServiceImpl

from app.modules.auth.permissions import require_roles
from app.modules.users.models import RoleName

router = APIRouter(
    prefix="/assignments",
    tags=["Assignments"],
    dependencies=[Depends(require_roles(RoleName.ADMIN))],
)

@router.post("", response_model=AssignmentResponse, status_code=status.HTTP_201_CREATED)
def assign_client(
    assignment_data: AssignmentCreate,
    db: Session = Depends(get_db),
):
    service = AssignmentServiceImpl(db)
    return service.assign_client(assignment_data)


@router.post("/reassign", response_model=AssignmentResponse)
def reassign_client(
    assignment_data: AssignmentCreate,
    db: Session = Depends(get_db),
):
    service = AssignmentServiceImpl(db)
    return service.reassign_client(assignment_data)


@router.get("/clients/{client_id}/current", response_model=AssignmentResponse)
def get_client_assignment(
    client_id: int,
    db: Session = Depends(get_db),
):
    service = AssignmentServiceImpl(db)
    return service.get_client_assignment(client_id)


@router.get("/clients/{client_id}/history", response_model=list[AssignmentResponse])
def get_client_assignment_history(
    client_id: int,
    db: Session = Depends(get_db),
):
    service = AssignmentServiceImpl(db)
    return service.get_client_assignment_history(client_id)