from sqlalchemy.orm import Session
from app.core.exceptions import ResourceNotFoundException, DuplicateResourceException, BusinessRuleViolationException
from app.modules.users.models import Assignment, RoleName, UserStatus
from app.modules.assignments.repository import AssignmentRepository
from app.modules.assignments.schemas import AssignmentCreate, AssignmentResponse
from app.modules.assignments.service import AssignmentService


class AssignmentServiceImpl(AssignmentService):

    def __init__(self, db: Session):
        self.db = db
        self.repository = AssignmentRepository(db)

    def validate_users(self, client_id: int, manager_id: int):
        client = self.repository.get_user_by_id(client_id)
        manager = self.repository.get_user_by_id(manager_id)

        if not client:
            raise ResourceNotFoundException("Client not found")

        if not manager:
            raise ResourceNotFoundException("Manager not found")

        if client.role.name != RoleName.CLIENT:
            raise BusinessRuleViolationException("The selected user is not a client")

        if manager.role.name != RoleName.MANAGER:
            raise BusinessRuleViolationException("The selected user is not a manager")

        if client.status != UserStatus.ACTIVE:
            raise BusinessRuleViolationException("The client is blocked")

        if manager.status != UserStatus.ACTIVE:
            raise BusinessRuleViolationException("The manager is blocked")

        return client, manager

    def assign_client(self, assignment_data: AssignmentCreate) -> AssignmentResponse:
        try:
            self.validate_users(
                assignment_data.client_id,
                assignment_data.manager_id,
            )

            current = self.repository.get_current_by_client_id(
                assignment_data.client_id
            )

            if current:
                raise DuplicateResourceException(
                    "Client already has an assigned manager"
                )

            assignment = Assignment(**assignment_data.model_dump())
            assignment = self.repository.create(assignment)

            self.db.commit()
            return AssignmentResponse.model_validate(assignment)

        except Exception:
            self.db.rollback()
            raise

    def reassign_client(self, assignment_data: AssignmentCreate) -> AssignmentResponse:
        try:
            self.validate_users(
                assignment_data.client_id,
                assignment_data.manager_id,
            )

            current = self.repository.get_current_by_client_id(
                assignment_data.client_id
            )

            if not current:
                raise ResourceNotFoundException(
                    "Client has no current manager assignment"
                )

            if current.manager_id == assignment_data.manager_id:
                raise DuplicateResourceException(
                    "Client is already assigned to this manager"
                )

            self.repository.end_assignment(current)

            assignment = Assignment(**assignment_data.model_dump())
            assignment = self.repository.create(assignment)

            self.db.commit()
            return AssignmentResponse.model_validate(assignment)

        except Exception:
            self.db.rollback()
            raise

    def get_client_assignment(self, client_id: int) -> AssignmentResponse:
        current = self.repository.get_current_by_client_id(client_id)

        if not current:
            raise ResourceNotFoundException(
                "Client has no current manager assignment"
            )

        return AssignmentResponse.model_validate(current)

    def get_client_assignment_history(self, client_id: int) -> list[AssignmentResponse]:
        if not self.repository.get_user_by_id(client_id):
            raise ResourceNotFoundException("Client not found")

        assignments = self.repository.get_history_by_client_id(client_id)

        return [
            AssignmentResponse.model_validate(assignment)
            for assignment in assignments
        ]